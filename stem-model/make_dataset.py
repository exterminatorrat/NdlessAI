import argparse
import glob
import json
import os
import random
import sys
import time

from distractors import add_distractor
from gen_traces import render_call, run_call
from relations import RELATIONS
from surface import held_out_indices, render as render_phrasing, train_indices
from surface.vary import grounded_params, held_out_variant, train_variant
from tokenizer import Tokenizer, train as train_tokenizer

CHAIN_FIXTURE = os.path.join("fixtures", "chain_cases.jsonl")

def build(relations, n, seed, distractor_rate, max_phrasings=None,
          variant=None):
    return _build(relations, n, seed, distractor_rate, held_out=False,
                  max_phrasings=max_phrasings, variant=variant)


def build_held_out(relations, n, seed, distractor_rate):
    return _build(relations, n, seed, distractor_rate, held_out=True)


def _build(relations, n, seed, distractor_rate, held_out, max_phrasings=None,
           variant=None, pool_held_out=None):
    start = time.time()
    rng = random.Random(seed)
    rows = []
    for i in range(n):
        if i and i % 25000 == 0:
            rate = (time.time() - start) / i
            left = (n - i) * rate
            print(f"  {i}/{n} rows, {rate * 1000:.2f} ms/row, "
                  f"~{left / 60:.1f} min left", flush=True)
        name = relations[i % len(relations)]
        rel = RELATIONS[name]
        params, question = rel.gen(rng)
        pool = held_out_indices(name) if held_out else train_indices(name)
        if not held_out and max_phrasings:
            pool = pool[:max_phrasings]
        if pool_held_out is not None:
            pool = held_out_indices(name) if pool_held_out else train_indices(name)
        question = render_phrasing(name, params, rng.choice(pool))
        if variant is not None:
            grounded = grounded_params(question, params)
            varied = (train_variant(question, rng) if variant == "train"
                      else held_out_variant(question, rng))
            if not grounded or grounded_params(varied, params):
                question = varied
        call = render_call(name, params)
        answer = run_call(call)
        got = call.split()[2:]
        if got != [str(p) for p in params]:
            raise RuntimeError(f"{name} {params} rendered as {call}")
        distractor = None
        if rng.random() < distractor_rate:
            question, distractor = add_distractor(name, params, question, rng)
            if str(distractor) in {str(p) for p in params}:
                raise RuntimeError(f"{name} distractor collides: {distractor}")
        rows.append({
            "relation": name,
            "subject": rel.subject,
            "question": question,
            "call": call,
            "answer": answer,
            "distractor": distractor,
        })
    return rows


def require_chains(rows, pattern, fixture=CHAIN_FIXTURE):
    """Fail when a chain fixture is on disk but the glob never reached it.

    A glob that misses a file produces a corpus that trains on everything except
    what the run is for, and every number afterwards looks plausible. The file
    being present and the rows being absent is the shape of that mistake, so it
    is a build error rather than a warning.
    """

    if os.path.exists(fixture) and not any(row["relation"] == "chain" for row in rows):
        raise SystemExit(
            f"{fixture} exists but no chain row reached the corpus: "
            f"--paraphrases {pattern!r} does not match it.")


def paraphrase_rows(paths):
    """Rows from the hand-written paraphrase corpus that are marked for training.

    The corpus splits deterministically per relation, so the eval rows never
    reach here: a phrasing the model trains on can never be the phrasing it is
    measured on. A single-call row is re-derived rather than trusted, so a corpus
    row whose args do not render back to themselves fails here instead of
    teaching the model a wrong call. A chain row carries its own call — the
    steps and their result placeholders are the authored thing — so it is taken
    verbatim and its answer likewise.
    """
    rows = []
    for path in paths:
        with open(path) as fh:
            for lineno, line in enumerate(fh, 1):
                if not line.strip():
                    continue
                row = json.loads(line)
                if row.get("split") != "train":
                    continue
                if "call" in row:
                    call = row["call"]
                    name = row.get("relation", "chain")
                    answer = row["answer"]
                    subject = row.get("subject", "")
                else:
                    name = row["relation"]
                    params = list(row["args"])
                    call = render_call(name, params)
                    got = call.split()[2:]
                    if got != [str(p) for p in params]:
                        raise RuntimeError(
                            f"{path}:{lineno}: {name} {params} rendered as {call}")
                    answer = run_call(call)
                    subject = RELATIONS[name].subject
                rows.append({
                    "relation": name,
                    "subject": subject,
                    "question": row["question"],
                    "call": call,
                    "answer": answer,
                    "distractor": None,
                })
    return rows


def injected_rows(rows, target):
    """Repeat the hand-written corpus until it fills its share of train.

    The hand-written half is a share of the training set, so a corpus that grows
    must not inject fewer rows: fill the cap by repeating the corpus and spread
    the remainder evenly across it, rather than dividing the cap by the corpus
    size and dropping the part that does not fit.
    """

    if not rows or target <= 0:
        return []
    whole, rest = divmod(target, len(rows))
    picked = list(rows) * whole
    if rest:
        step = len(rows) / rest
        picked.extend(rows[int(i * step)] for i in range(rest))
    return picked


def mix_rows(rows, train, paraphrase_share, chain_share):
    """Paraphrases and chains fill their own shares of the training set."""
    chains = [row for row in rows if row.get("relation") == "chain"]
    paraphrases = [row for row in rows if row.get("relation") != "chain"]
    mixed = injected_rows(paraphrases, int(train * paraphrase_share))
    mixed += injected_rows(chains, int(train * chain_share))
    return mixed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data")
    ap.add_argument("--train", type=int, default=200000)
    ap.add_argument("--val", type=int, default=4000)
    ap.add_argument("--held-out", type=int, default=2000,
                    help="rows using phrasings reserved from training")
    ap.add_argument("--wording-eval", type=int, default=2000,
                    help="rows on trained phrasings but wording reserved from "
                         "training ('per cent', 'Work out', US spelling)")
    ap.add_argument("--vocab", type=int, default=512)
    ap.add_argument("--tokenizer-rows", type=int, default=20000,
                    help="rows used to learn the BPE merges; more is slower "
                         "and changes the vocabulary almost not at all")
    ap.add_argument("--distractors", type=float, default=0.5)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--paraphrases", default="",
                    help="glob of hand-written corpus files to train on; "
                         "empty means none, which is the pre-corpus behaviour")
    ap.add_argument("--paraphrase-share", type=float, default=0.25,
                    help="fraction of the training set made of hand-written "
                         "paraphrases, by repeating the training split")
    ap.add_argument("--chain-share", type=float, default=0.0,
                    help="fraction of the generated row count injected as "
                         "chain rows, by repeating the chain fixture")
    ap.add_argument("--max-train-phrasings", type=int, default=0,
                    help="cap phrasings per relation; for A/B tests only")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    names = sorted(RELATIONS)

    print(f"generating {args.train} train rows", flush=True)
    train_rows = build(names, args.train, args.seed, args.distractors,
                       args.max_train_phrasings or None)
    if args.paraphrases:
        extra = paraphrase_rows(sorted(glob.glob(args.paraphrases)))
        require_chains(extra, args.paraphrases)
        chains = sum(1 for row in extra if row["relation"] == "chain")
        if chains:
            print(f"hand-written rows: {len(extra)} over {len(extra) - chains} "
                  f"phrasings plus {chains} chain rows", flush=True)
        injected = mix_rows(extra, args.train, args.paraphrase_share,
                            args.chain_share)
        if injected:
            injected_chains = sum(1 for r in injected
                                  if r.get("relation") == "chain")
            injected_paraphrases = len(injected) - injected_chains
            print(f"adding {len(injected)} hand-written rows "
                  f"({injected_paraphrases} paraphrases + "
                  f"{injected_chains} chains, "
                  f"{100.0 * len(injected) / (len(train_rows) + len(injected)):.0f}%"
                  f" of train)",
                  flush=True)
            train_rows = train_rows + injected
        random.Random(args.seed).shuffle(train_rows)

    print(f"generating {args.val} val rows", flush=True)
    val_rows = build(names, args.val, args.seed + 90001, args.distractors,
                     variant="train")
    print(f"generating {args.held_out} held-out phrasing rows", flush=True)
    held_rows = build_held_out(names, args.held_out, args.seed + 31337, args.distractors)
    wording_rows = []
    if args.wording_eval:
        print(f"generating {args.wording_eval} wording-family rows", flush=True)
        wording_rows = _build(names, args.wording_eval, args.seed + 777,
                              args.distractors, held_out=True,
                              variant="held_out", pool_held_out=False)

    sample = train_rows[:args.tokenizer_rows]
    print(f"training tokenizer on {len(sample)} rows", flush=True)
    tok = train_tokenizer([f"{r['question']} <sep> {r['call']}" for r in sample],
                          args.vocab)

    print(f"writing {args.out}/train.jsonl and val.jsonl", flush=True)
    for fname, rows in (("train.jsonl", train_rows), ("val.jsonl", val_rows),
                        ("held_out.jsonl", held_rows),
                        ("wording_eval.jsonl", wording_rows)):
        with open(os.path.join(args.out, fname), "w") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")

    with open(os.path.join(args.out, "tokenizer.json"), "w") as f:
        json.dump(tok.to_json(), f)

    print("measuring token statistics", flush=True)
    lens = [len(tok.encode(f"{r['question']} <sep> {r['call']}")) for r in train_rows]
    calls = [len(tok.encode(r["call"])) for r in train_rows]
    meta = {
        "train": len(train_rows),
        "val": len(val_rows),
        "vocab": tok.size,
        "relations": names,
        "mean_tokens": sum(lens) / len(lens),
        "max_tokens": max(lens),
        "mean_call_tokens": sum(calls) / len(calls),
        "max_call_tokens": max(calls),
        "with_distractor": sum(1 for r in train_rows if r["distractor"] is not None),
        "seed": args.seed,
        "distractor_rate": args.distractors,
        "tokenizer_rows": len(sample),
        "chain_rows": sum(1 for r in train_rows if r.get("relation") == "chain"),
        "chain_share": args.chain_share,
        "held_out": len(held_rows),
        "wording_eval": len(wording_rows),
        "train_phrasings": {n: len(train_indices(n)) for n in names},
        "held_out_phrasings": {n: len(held_out_indices(n)) for n in names},
    }
    with open(os.path.join(args.out, "meta.json"), "w") as f:
        json.dump(meta, f, indent=2)

    print(f"{meta['train']} train / {meta['val']} val rows -> {args.out}/")
    print(f"vocab {meta['vocab']}, {meta['with_distractor']} rows with a distractor")
    print(f"tokens: mean {meta['mean_tokens']:.1f}, max {meta['max_tokens']}; "
          f"call mean {meta['mean_call_tokens']:.1f}")


if __name__ == "__main__":
    main()
