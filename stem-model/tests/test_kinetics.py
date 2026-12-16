import math
import random

import pytest

import apchem_audit
import courses
from distractors import add_distractor
from relations import RELATIONS
from surface import TEMPLATES, _ARG_NAMES, count, render
from surface import spec

KINETICS = [
    "stoich_rate", "avg_rate_coeff", "order_from_rates", "order_from_factor",
    "rate_law_rate", "rate_constant", "elementary_rate", "first_order_conc",
    "first_order_time", "first_order_k", "first_order_half",
    "second_order_conc", "second_order_half", "second_order_k",
    "second_order_time",
    "zero_order_conc", "zero_order_half", "zero_order_k",
    "zero_order_time",
    "order_from_half_life", "arrhenius_ea", "arrhenius_k2", "arrhenius_k",
    "arrhenius_fraction", "ea_from_slope", "profile_enthalpy",
]


@pytest.mark.parametrize("name,args,expected", [
    ("stoich_rate", (0.04, 2, 1), "0.02 M/s"),
    ("stoich_rate", (0.01, 1, 3), "0.03 M/s"),
    ("avg_rate_coeff", (0.4, 20, 2), "0.01 M/s"),
    ("order_from_rates", (0.1, 0.02, 0.2, 0.08), "2"),
    ("order_from_rates", (0.1, 0.02, 0.2, 0.04), "1"),
    ("order_from_rates", (0.1, 0.02, 0.4, 0.02), "0"),
    ("order_from_factor", (2, 4), "2"),
    ("order_from_factor", (3, 3), "1"),
    ("order_from_factor", (4, 1), "0"),
    ("rate_law_rate", (0.1, 0.2, 1, 0.5, 2), "0.005 M/s"),
    ("rate_constant", (0.005, 0.2, 1, 0.5, 2), "0.1 L^2/(mol^2 s)"),
    ("rate_constant", (0.02, 0.1, 1, 0.2, 0), "0.2 1/s"),
    ("elementary_rate", (0.2, 0.25, 2), "0.0125 M/s"),
    ("first_order_conc", (0.1, 0.05, 20), "0.03679 M"),
    ("first_order_time", (0.1, 0.025, 0.05), "27.73 s"),
    ("first_order_k", (1, 0.5, 10), "0.06931 1/s"),
    ("first_order_half", (0.05,), "13.86 s"),
    ("second_order_conc", (1, 0.5, 20), "0.09091 M"),
    ("second_order_half", (0.2, 0.1), "50 s"),
    ("second_order_k", (0.2, 0.1, 10), "0.5 L/(mol s)"),
    ("second_order_time", (0.5, 0.2, 0.5), "6 s"),
    ("second_order_time", (1, 0.25, 0.1), "30 s"),
    ("zero_order_conc", (0.5, 0.01, 20), "0.3 M"),
    ("zero_order_half", (0.5, 0.01), "25 s"),
    ("zero_order_k", (0.5, 0.1, 20), "0.02 M/s"),
    ("zero_order_time", (0.5, 0.1, 0.01), "40 s"),
    ("zero_order_time", (1, 0.2, 0.05), "16 s"),
    ("order_from_half_life", (100, 0.1, 200, 0.2), "0"),
    ("order_from_half_life", (100, 0.1, 100, 0.2), "1"),
    ("order_from_half_life", (100, 0.1, 50, 0.2), "2"),
    ("arrhenius_ea", (0.01, 0.04, 300, 310), "107.2 kJ/mol"),
    ("arrhenius_k2", (0.01, 50, 300, 310), "0.01909 1/s"),
    ("arrhenius_k", (10000, 25, 500), "24.44 1/s"),
    ("arrhenius_fraction", (25, 500), "0.002444"),
    ("ea_from_slope", (-10000,), "83.14 kJ/mol"),
    ("profile_enthalpy", (50, 30), "20 kJ/mol"),
    ("profile_enthalpy", (30, 50), "-20 kJ/mol"),
])
def test_kinetics_known_answers(name, args, expected):
    assert RELATIONS[name].solve(*args) == expected


def test_first_order_law_is_self_consistent():
    k, t0, half = 0.05, 0.4, None
    half = float(RELATIONS["first_order_half"].solve(k).split()[0])
    final = RELATIONS["first_order_conc"].solve(t0, k, half)
    assert final == "0.2 M"
    assert abs(math.log(2) / k - half) < 0.005
    assert RELATIONS["first_order_time"].solve(t0, 0.2, k) == "13.86 s"
    assert RELATIONS["first_order_k"].solve(t0, 0.2, 13.86) == "0.05001 1/s"


def test_second_and_zero_order_half_lives_scale_with_concentration():
    assert RELATIONS["second_order_half"].solve(0.2, 0.1) == "50 s"
    assert RELATIONS["second_order_half"].solve(0.4, 0.1) == "25 s"
    assert RELATIONS["zero_order_half"].solve(0.2, 0.1) == "1 s"
    assert RELATIONS["zero_order_half"].solve(0.4, 0.1) == "2 s"
    assert RELATIONS["zero_order_conc"].solve(0.5, 0.05, 6) == "0.2 M"


def test_rate_law_and_rate_constant_invert_each_other():
    kwargs = (0.2, 0.5, 2, 0.1, 1)
    rate = RELATIONS["rate_law_rate"].solve(*kwargs)
    value = float(rate.split()[0])
    k = RELATIONS["rate_constant"].solve(*(value,) + kwargs[1:])
    assert k == "0.2 L/(mol s)" or k == "0.2 L^2/(mol^2 s)"


def test_arrhenius_relations_agree_on_a_temperature_change():
    k1, ea, t1, t2 = 0.02, 50, 300, 310
    k2 = float(RELATIONS["arrhenius_k2"].solve(k1, ea, t1, t2).split()[0])
    ea_back = float(RELATIONS["arrhenius_ea"].solve(k1, k2, t1, t2).split()[0])
    assert abs(ea_back - ea) < 0.2
    frac = float(RELATIONS["arrhenius_fraction"].solve(ea, t2).split()[0])
    assert abs(math.exp(-ea * 1000 / (8.314 * t2)) - frac) < 1e-4


@pytest.mark.parametrize("name,args", [
    ("stoich_rate", (0.1, 2, 0)),
    ("avg_rate_coeff", (0.1, 0, 2)),
    ("order_from_rates", (0.1, 0.02, 0.1, 0.08)),
    ("order_from_factor", (1, 2)),
    ("order_from_factor", (2, 0)),
    ("rate_law_rate", (0.1, 0.2, 1.5, 0.5, 2)),
    ("rate_law_rate", (0.1, 0, 1, 0.5, 2)),
    ("rate_constant", (0.1, 0.2, 2, 0.5, 2)),
    ("elementary_rate", (0.1, 0.2, -1)),
    ("first_order_conc", (0.1, -0.05, 20)),
    ("first_order_time", (0.1, 0.025, 0)),
    ("first_order_half", (0,)),
    ("second_order_conc", (0, 0.05, 20)),
    ("second_order_half", (0.2, 0)),
    ("second_order_k", (0.2, 0.1, 0)),
    ("second_order_time", (0.5, 0.2, 0)),
    ("zero_order_k", (0.2, 0.1, 0)),
    ("zero_order_time", (0.5, 0.1, 0)),
    ("order_from_half_life", (100, 0.1, 100, 0.1)),
    ("arrhenius_ea", (0.01, 0.04, 300, 300)),
    ("arrhenius_ea", (-0.01, 0.04, 300, 310)),
    ("arrhenius_k2", (0.01, 50, 300, 0)),
    ("arrhenius_k", (10000, 25, 0)),
])
def test_kinetics_rejects_invalid_domains(name, args):
    with pytest.raises(ValueError):
        RELATIONS[name].solve(*args)


def test_every_kinetics_relation_has_surface_spec_and_distractor():
    rng = random.Random(17)
    for name in KINETICS:
        rel = RELATIONS[name]
        assert name in TEMPLATES and count(name) >= 8
        assert name in spec.SPECS
        assert list(spec.SPECS[name].slots) == list(rel.params)
        assert _ARG_NAMES[name] == rel.params
        for index in range(count(name)):
            params, _ = rel.gen(rng)
            text = render(name, params, index)
            for value in params:
                assert str(value) in text, (name, index, value, text)
        params, question = rel.gen(rng)
        q2, distractor = add_distractor(name, params, question, rng)
        assert str(distractor) in q2
        assert str(distractor) not in {str(p) for p in params}


def test_audit_cue_names_exist_and_stale_kinetics_gaps_are_gone():
    for name, _pattern, _needed in apchem_audit.RELATION_RULES:
        assert name in RELATIONS, f"audit cue names missing relation {name}"
    gaps = {name for name, _pattern, _shape in apchem_audit.GAP_RULES}
    for stale in ("integrated_rate_first_order", "integrated_rate_second_order",
                  "rate_law_from_data", "arrhenius_activation_energy"):
        assert stale not in gaps
        assert stale not in RELATIONS
    assert "mechanism_rate_law" in gaps
    assert "collision_model" in gaps


@pytest.mark.parametrize("question,expected", [
    ("In a reaction, species A has stoichiometric coefficient 2 and disappears at 0.04 M/s. Species B has coefficient 1. Find the rate at which B forms.", "stoich_rate"),
    ("A reactant whose stoichiometric coefficient in the balanced equation is 2 falls in concentration by 0.4 M over 20 s. What is the average rate of the reaction?", "avg_rate_coeff"),
    ("In trial 1 the concentration of reactant A is 0.1 M and the initial rate is 0.02 M/s. In trial 2 the concentration of A is 0.2 M and the initial rate is 0.08 M/s. Find the reaction order with respect to A.", "order_from_rates"),
    ("When the concentration of a reactant is multiplied by 2, the rate of the reaction is multiplied by 4. What is the reaction order with respect to that reactant?", "order_from_factor"),
    ("A reaction has the rate law rate = k[A]^1[B]^2 with k = 0.1. Find the reaction rate when [A] = 0.2 M and [B] = 0.5 M.", "rate_law_rate"),
    ("The initial rate of a reaction is 0.005 M/s when [A] = 0.2 M and [B] = 0.5 M. The reaction is order 1 in A and order 2 in B. Find the rate constant.", "rate_constant"),
    ("An elementary step has rate constant 0.2 and is order 2 in reactant A. Find its rate when [A] = 0.25 M.", "elementary_rate"),
    ("A first-order reaction starts at [A]0 = 0.1 M with rate constant k = 0.05 per second. What is the concentration of A after 20 s?", "first_order_conc"),
    ("A first-order reaction has an initial concentration of 0.1 M and a rate constant of 0.05 per second. How long does it take for the concentration to fall to 0.025 M?", "first_order_time"),
    ("In a first-order reaction the concentration falls from 1 M to 0.5 M over 10 s. Find the rate constant.", "first_order_k"),
    ("A reaction is first order with rate constant k = 0.05 per second. Find its half-life.", "first_order_half"),
    ("A second-order reaction begins with [A]0 = 1 M and has rate constant 0.5 L/(mol s). Find [A] after 20 s.", "second_order_conc"),
    ("A second-order reaction has initial concentration 0.2 M and rate constant 0.1 L/(mol s). Find its half-life.", "second_order_half"),
    ("In a second-order reaction the concentration falls from 0.2 M to 0.1 M over 10 s. Find the rate constant.", "second_order_k"),
    ("A zero-order reaction starts with [A]0 = 0.5 M and has rate constant 0.01 M/s. What is [A] after 20 s?", "zero_order_conc"),
    ("A zero-order reaction has initial concentration 0.5 M and rate constant 0.01 M/s. Find its half-life.", "zero_order_half"),
    ("In a zero-order reaction the concentration falls from 0.5 M to 0.1 M over 20 s. Find the rate constant.", "zero_order_k"),
    ("In a second-order reaction the concentration falls from 0.5 M to 0.2 M with rate constant 0.5 L/(mol s). How long does this take?", "second_order_time"),
    ("A zero-order reaction falls in concentration from 0.5 M to 0.1 M with rate constant 0.01 M/s. How long does this take?", "zero_order_time"),
    ("Two trials of a reaction start at different concentrations. When the initial concentration is 0.1 M the half-life is 100 s; when it is 0.2 M the half-life is 200 s. Find the reaction order.", "order_from_half_life"),
    ("The rate constant of a reaction is 0.01 per second at 300 K and 0.04 per second at 310 K. Find the activation energy in kJ/mol.", "arrhenius_ea"),
    ("A reaction has rate constant 0.01 per second at 300 K and an activation energy of 50 kJ/mol. Find the rate constant at 310 K.", "arrhenius_k2"),
    ("A reaction has Arrhenius pre-exponential factor 10000 per second and activation energy 25 kJ/mol. Find the rate constant at 500 K.", "arrhenius_k"),
    ("For a reaction with activation energy 25 kJ/mol at 500 K, what fraction of collisions has enough energy to react?", "arrhenius_fraction"),
    ("An Arrhenius plot of ln k against 1/T has a slope of -10000 K. Find the activation energy in kJ/mol.", "ea_from_slope"),
    ("A reaction energy profile has a forward activation energy of 50 kJ/mol and a reverse activation energy of 30 kJ/mol. Find the enthalpy change of the reaction in kJ/mol.", "profile_enthalpy"),
])
def test_audit_classifies_unit_5_questions(question, expected):
    got, needed = apchem_audit.first_relation(question)
    assert got == expected, (expected, got, needed)
    assert needed == len(RELATIONS[expected].params)


def test_ap_chem_course_unit_5_lists_every_kinetics_relation():
    entry = courses.COURSES["ap-chem"]
    unit = next(u for u in entry.units if u.number == "5")
    claimed = {topic.serves[1] for topic in unit.topics
               if topic.serves[0] == "relation"}
    for name in KINETICS + ["avg_rate", "rate_factor"]:
        assert name in claimed
    gaps = {topic.topic for topic in unit.topics if topic.serves[0] == "gap"}
    assert any("mechanism" in gap for gap in gaps)
    assert any("collision" in gap for gap in gaps)
    assert any("catalyst" in gap for gap in gaps)
