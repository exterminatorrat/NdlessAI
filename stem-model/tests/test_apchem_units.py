import random

import pytest

import apchem_audit
import courses
from distractors import add_distractor
from relations import RELATIONS
from surface import TEMPLATES, _ARG_NAMES, count, render
from surface import spec

AP_UNITS = [
    "avg_atomic_mass", "effective_nuclear_charge", "formal_charge",
    "bond_order", "unit_cell_density", "graham_effusion", "van_der_waals",
    "heating_curve_energy", "titration_volume", "electrons_transferred",
    "hess_law", "bond_enthalpy", "reaction_enthalpy_formation",
    "reaction_quotient", "kp_from_pressures", "weak_acid_ph",
    "weak_base_ph", "pka_pkb", "entropy_reaction", "gibbs_from_k",
    "k_from_gibbs", "nernst", "gibbs_cell", "electrolysis_time",
]


@pytest.mark.parametrize("name,args,expected", [
    ("avg_atomic_mass", (63, 80, 66, 20), "63.6 amu"),
    ("effective_nuclear_charge", (20, 8), "12"),
    ("formal_charge", (5, 6, 1), "-2"),
    ("bond_order", (6, 0), "3"),
    ("unit_cell_density", (2, 56, 600), "0.861 g/cm^3"),
    ("graham_effusion", (2, 16), "2.828"),
    ("van_der_waals", (2, 2, 300, 0.034, 0.0428), "25.68 atm"),
    ("heating_curve_energy", (100, 4.18, 10, 334), "3.758e+04 J"),
    ("titration_volume", (0.1, 10, 1, 3), "3 mL"),
    ("electrons_transferred", (0, 4, 1), "4"),
    ("hess_law", (400, 1, -100, 1), "300 kJ/mol"),
    ("bond_enthalpy", (1200, 800), "400 kJ/mol"),
    ("reaction_enthalpy_formation", (600, 0), "600 kJ/mol"),
    ("reaction_quotient", (0.5, 0.1, 2, 3), "250"),
    ("kp_from_pressures", (3, 0.5, 2), "0.125"),
    ("weak_acid_ph", (0.5, 0.002), "1.5"),
    ("weak_base_ph", (0.5, 0.002), "12.5"),
    ("pka_pkb", (4.76,), "9.24"),
    ("entropy_reaction", (500, 250), "250 J/(mol K)"),
    ("gibbs_from_k", (400, 0.1), "7.657 kJ/mol"),
    ("k_from_gibbs", (-20, 500), "122.9"),
    ("nernst", (1, 3, 1), "1 V"),
    ("gibbs_cell", (3, 2), "-578.9 kJ/mol"),
    ("electrolysis_time", (2, 197, 1, 2), "489.8 s"),
])
def test_cross_unit_known_answers(name, args, expected):
    assert RELATIONS[name].solve(*args) == expected


def test_acid_base_and_gibbs_relations_are_inverses():
    assert float(RELATIONS["weak_acid_ph"].solve(0.5, 0.002)) == pytest.approx(1.5)
    assert float(RELATIONS["weak_base_ph"].solve(0.5, 0.002)) == pytest.approx(12.5)
    assert float(RELATIONS["pka_pkb"].solve(4.76)) == pytest.approx(9.24)
    k = float(RELATIONS["k_from_gibbs"].solve(-20, 500))
    dg = float(RELATIONS["gibbs_from_k"].solve(500, k).split()[0])
    assert dg == pytest.approx(-20, abs=0.1)
    g = float(RELATIONS["gibbs_cell"].solve(2, 1.1).split()[0])
    assert g == pytest.approx(-2 * 96485 * 1.1 / 1000, abs=0.1)


@pytest.mark.parametrize("name,args", [
    ("unit_cell_density", (2, 56, 0)),
    ("graham_effusion", (0, 16)),
    ("van_der_waals", (2, 0.05, 300, 0.034, 0.0428)),
    ("titration_volume", (0.1, 10, 0, 1)),
    ("reaction_quotient", (0.5, 0, 2, 3)),
    ("kp_from_pressures", (1, 0.5, 2)),
    ("weak_acid_ph", (0, 0.001)),
    ("weak_base_ph", (0.5, 0)),
    ("gibbs_from_k", (400, 0)),
    ("k_from_gibbs", (-20, 0)),
    ("nernst", (1, 0, 10)),
    ("electrolysis_time", (2, 197, 1, 0)),
])
def test_cross_unit_rejects_invalid_domains(name, args):
    with pytest.raises(ValueError):
        RELATIONS[name].solve(*args)


def test_every_cross_unit_relation_has_surface_spec_and_distractor():
    rng = random.Random(23)
    for name in AP_UNITS:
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


def test_audit_cue_map_covers_cross_unit_relations():
    for name, _pattern, _needed in apchem_audit.RELATION_RULES:
        assert name in RELATIONS, f"audit cue names missing relation {name}"
    gaps = {name for name, _p, _s in apchem_audit.GAP_RULES}
    for name in AP_UNITS:
        assert any(rule_name == name for rule_name, _p, _n in apchem_audit.RELATION_RULES), name
        assert name not in gaps, name


@pytest.mark.parametrize("question,expected", [
    ("An element has two isotopes: one with mass 63 amu and percent abundance 80, and another with mass 66 amu and percent abundance 20. Find its average atomic mass in amu.", "avg_atomic_mass"),
    ("Find the effective nuclear charge for an atom with Z = 20 and shielding constant 8.", "effective_nuclear_charge"),
    ("A Lewis structure gives an atom 5 valence electrons, 6 nonbonding electrons, and 1 bonds. Calculate the formal charge on that atom.", "formal_charge"),
    ("Find the bond order when bonding electrons number 6 and antibonding electrons number 0.", "bond_order"),
    ("A cubic unit cell contains 2 atoms, the element has molar mass 56 g/mol, and the cell edge is 600 pm. Calculate the density in g/cm^3.", "unit_cell_density"),
    ("Two gases have molar masses 2 g/mol and 16 g/mol. Find the ratio of the effusion rate of the first gas to that of the second gas.", "graham_effusion"),
    ("A gas sample of 2 mol occupies 2 L at 300 K. Its van der Waals constants are a = 0.034 L^2 atm/mol^2 and b = 0.0428 L/mol. Find the pressure in atm.", "van_der_waals"),
    ("A 100 g sample with specific heat 4.18 J/(g C) is warmed by 10 C and then changes phase with latent heat 334 J/g. Find the total energy required in J.", "heating_curve_energy"),
    ("A 10 mL sample of acid at 0.1 M is titrated with 1 M base. The reaction requires 3 mol of base per mol of acid. Find the volume of base needed in mL.", "titration_volume"),
    ("In a redox reaction an element changes oxidation state from 0 to 4 in a species containing 1 atoms of that element. How many electrons are transferred in total?", "electrons_transferred"),
    ("A reaction is the sum of two steps. Step 1 has enthalpy change 400 kJ/mol and is multiplied by 1; step 2 has enthalpy change -100 kJ/mol and is multiplied by 1. Find the overall enthalpy change in kJ/mol.", "hess_law"),
    ("Bond breaking in a reaction requires 1200 kJ/mol and bond formation releases 800 kJ/mol. Find the enthalpy change in kJ/mol.", "bond_enthalpy"),
    ("The sum of the standard enthalpies of formation of the products is 600 kJ/mol and the sum for the reactants is 0 kJ/mol. Find the reaction enthalpy in kJ/mol.", "reaction_enthalpy_formation"),
    ("For a reaction the product concentration is 0.5 M and the reactant concentration is 0.1 M. The product coefficient is 2 and the reactant coefficient is 3. Calculate the reaction quotient Q.", "reaction_quotient"),
    ("A vessel starts with a reactant pressure of 3 atm. At equilibrium the product pressure is 0.5 atm and the reaction makes 2 mol of product per mol of reactant. Find Kp.", "kp_from_pressures"),
    ("A weak acid solution has concentration 0.5 M and acid dissociation constant Ka = 0.002. Use the small-x approximation to find its pH.", "weak_acid_ph"),
    ("A weak base solution has concentration 0.5 M and base dissociation constant Kb = 0.002. Use the small-x approximation to find its pH.", "weak_base_ph"),
    ("The conjugate acid of a base has pKa = 4.76. Find the pKb of the base at 25 C.", "pka_pkb"),
    ("The sum of the standard molar entropies of the products is 500 J/(mol K) and the sum for the reactants is 250 J/(mol K). Find the standard entropy change of the reaction.", "entropy_reaction"),
    ("An equilibrium has equilibrium constant 0.1 at 400 K. Find the standard Gibbs free energy change in kJ/mol.", "gibbs_from_k"),
    ("A reaction has standard Gibbs free energy change -20 kJ/mol at 500 K. Find its equilibrium constant.", "k_from_gibbs"),
    ("A cell has standard potential 1 V, transfers 3 electrons, and has reaction quotient Q = 1. Find the cell potential at 298 K.", "nernst"),
    ("A voltaic cell transfers 3 electrons and has cell potential 2 V. Find the standard Gibbs free energy change in kJ/mol.", "gibbs_cell"),
    ("Electrolysis deposits 2 g of a metal with molar mass 197 g/mol and 1 electrons per ion at a current of 2 A. How many seconds does this take?", "electrolysis_time"),
])
def test_audit_classifies_cross_unit_questions(question, expected):
    got, needed = apchem_audit.first_relation(question)
    assert got == expected, (expected, got, needed)
    assert needed == len(RELATIONS[expected].params)


def test_ap_chem_course_map_claims_every_new_relation():
    entry = courses.COURSES["ap-chem"]
    claimed = {topic.serves[1] for unit in entry.units for topic in unit.topics
               if topic.serves[0] == "relation"}
    for name in AP_UNITS:
        assert name in claimed, name
