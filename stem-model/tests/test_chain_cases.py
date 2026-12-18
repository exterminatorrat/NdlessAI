"""The chain corpus: every row is a plan the runtime would accept and answer.

The corpus had no chain target at all, so `allow_chain` could be turned on at
retrain time and teach the model nothing. `gen_chain_cases.py` builds the missing
rows from the composition graph; these tests are what stops the fixture drifting
into rows no chain could ever be.

Three things are asserted per row: the plan verifies against the reference
solvers (the answer the row states is the answer the calls produce), each step
is one call the plan grammar accepts, and the question does not state the
intermediate — a row whose sentence contains the number the second step carries
is a single call wearing a chain's clothes.
"""

import json
import os
import re

import pytest

import gen_chain_cases as cases
from relations import RELATIONS

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURE = os.path.join(HERE, "fixtures", "chain_cases.jsonl")

# plan.c's own limits, restated here so a generated row cannot exceed them.
PLAN_TEXT_MAX = 256
PLAN_MAX_STEPS = 5


def rows():
    with open(FIXTURE, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def test_the_corpus_carries_every_depth_the_window_holds():
    """The corpus used to ship the two-call slice because the 192-token window
    dropped anything longer. At 384 every depth the generator builds fits, so a
    corpus that is two calls deep would be leaving depth on the table."""
    depths = {row["steps"] for row in rows()}
    assert depths <= {2, 3, 4}, depths
    assert {3, 4} <= depths, depths


def test_every_row_fits_the_packing_window():
    """`pack()` skips a long row instead of truncating it, so a row that does not
    fit is a row the model never sees — and the only trace is a warning line."""
    specials, ranks = cases.token_table()
    lengths = sorted(cases.row_tokens(row, specials, ranks) for row in rows())
    for row in rows():
        assert cases.row_tokens(row, specials, ranks) <= cases.PACK_LIMIT, row["call"]
    p95 = lengths[int(round(0.95 * (len(lengths) - 1)))]
    assert p95 <= cases.PACK_LIMIT, p95


def test_every_row_is_a_plan_the_runtime_would_accept():
    for row in rows():
        steps = [part.strip() for part in row["call"].split(";")]
        assert len(steps) == row["steps"]
        assert 2 <= len(steps) <= PLAN_MAX_STEPS
        assert len(row["call"]) < PLAN_TEXT_MAX, row["call"]
        for index, step in enumerate(steps):
            words = step.split()
            assert words[0] == "CALL"
            assert words[1] in RELATIONS, words[1]
            assert len(words) - 2 == len(RELATIONS[words[1]].params)
            for word in words[2:]:
                if not word.startswith("<"):
                    continue
                assert word.endswith(">")
                # A reference may only name a step that already ran.
                assert 1 <= int(word[1:-1]) <= index, (word, index)
        references = [w for step in steps for w in step.split() if w.startswith("<")]
        assert references, "a chain with no reference teaches nothing about chaining"


def test_every_row_answers_what_its_plan_answers():
    for row in rows():
        ok, why = cases.verify(row)
        assert ok, f"{row['call']}: {why}"


def test_every_question_hides_the_intermediate():
    for row in rows():
        assert "that result" in row["question"], row["question"]
        # The number the second step carries must not be in the sentence, or the
        # row could be answered with a single call.
        steps = [part.strip() for part in row["call"].split(";")]
        for index, step in enumerate(steps[1:], start=1):
            for word in step.split()[2:]:
                if not word.startswith("<"):
                    continue
                pattern = re.compile(r"(?<![\w.^])" + re.escape(word) + r"(?![\w])")
                assert not pattern.search(row["question"]), (row["call"], row["question"])


def test_every_chain_stays_inside_one_subject():
    for row in rows():
        subjects = {RELATIONS[step.split()[1]].subject
                    for step in row["call"].split(";")}
        assert len(subjects) == 1, row["call"]
        assert subjects.pop() == row["subject"]


def test_the_split_is_deterministic_and_named():
    for row in rows():
        assert row["split"] in ("train", "eval")
        assert row["answer"].strip()


def test_the_corpus_is_diverse_rather_than_one_plan_repeated():
    """Six hundred rows repeated to fill a share is six hundred plans learned
    thirty times over. The graph admits far more, and the corpus is supposed to
    spend them."""
    seen = {(row["question"], row["call"]) for row in rows()}
    assert len(rows()) >= 3000, len(rows())
    assert len(seen) / len(rows()) >= 0.9, len(seen) / len(rows())


def test_the_fixture_is_what_the_generator_would_write():
    """Compared on a prefix: `build` appends until it has the count it was
    asked for, so the first N rows of a longer build are the same rows. The
    whole fixture takes minutes to regenerate and every row is property-checked
    by the tests above, so the reproducibility check does not need all of it."""
    prefix = open(FIXTURE, encoding="utf-8").read().splitlines()[:250]
    built, _dropped = cases.build(len(prefix), "chain", max_steps=4)
    assert prefix == cases.render(built).splitlines(), \
        "stale: run gen_chain_cases.py --write --n <rows> --max-steps 4"
