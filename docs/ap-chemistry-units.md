# AP Chemistry unit capability map

`stem-model/courses.py` holds the live map for the `ap-chem` course. Its
relation claims are the numeric capabilities the catalogue now answers; its gap
claims are the remaining raw capability gaps. `course_audit.py --course ap-chem`
checks that every relation claim exists.

## Unit coverage

| Unit | Implemented numeric relations | Remaining raw capability gaps |
| --- | --- | --- |
| 1 Atomic structure and properties | moles, molar mass, mass percent, mass from percent composition, average atomic mass from isotopes, effective nuclear charge | empirical and molecular formula from composition, electron configuration and unpaired electrons, quantum numbers, ionization energy, oxidation numbers |
| 2 Molecular and ionic structure | VSEPR bond angle, formal charge, bond order, unit cell density | electronegativity difference, lattice energy, hybridization and electron-domain geometry |
| 3 Intermolecular forces and properties | gas laws, partial pressure, gas mixtures, gas density, RMS speed, heating-curve energy, Graham effusion, van der Waals pressure, solutions, Beer-Lambert, photon energy | colligative properties beyond the existing list, qualitative IMF ranking |
| 4 Chemical reactions | stoichiometry, limiting reactant, percent yield, gas stoichiometry, titration volume, electrons transferred in redox | balancing equation coefficients as a call, neutralization volume, oxidation number from a formula |
| 5 Kinetics | average and stoichiometric rates, rate factor, rate law, rate constant, orders from trials/factors/half-lives, elementary rate, integrated zero/first/second order concentration/time/half-life, Arrhenius two-point and one-point, activation fraction, Ea from slope, profile enthalpy | mechanism rate law from elementary steps, collision frequency/orientation, catalyst effect |
| 6 Thermodynamics | calorimetry, specific heat, latent heat, mixtures, first law, heating-curve energy, Hess's law, bond enthalpy, reaction enthalpy from formation enthalpies | enthalpy of formation from reactions |
| 7 Equilibrium | Kc from concentrations, Kc ICE, Kp from pressures, Ksp, ion from Ksp, reaction quotient | common-ion solubility, precipitation threshold, K manipulation |
| 8 Acids and bases | pH, pOH, Kw, percent dissociation, buffer pH, weak acid and weak base pH, pKa/pKb, titration volume | Ka from pH, buffer capacity, titration half-equivalence pH |
| 9 Thermodynamics applications | entropy change, reaction entropy, Gibbs energy, Gibbs from K, K from Gibbs, cell potential, Nernst potential, Gibbs from cell potential, Faraday deposition, electrolysis time | qualitative thermodynamic/kinetic control |

## Unit 5 verification

Unit 5 has 26 new relations plus the existing `avg_rate` and `rate_factor`.
Verification runs through:

- `tests/test_kinetics.py` — known answers, inverse checks, invalid domains,
  template/spec/distractor coverage, audit classification of 24 AP-style
  questions.
- `tests/test_apchem_units.py` — the same checks for the cross-unit capability
  batch.
- `runtime/test_kinetics.c` — 62 explicit C solver cases, including domain
  refusals and wrong-arity checks.
- `gen_solver_parity.py --n 120` — 27,360 exact Python/C comparisons over all
  228 relations, 0 mismatches.
- `fixtures/paraphrase_chem-kinetics.jsonl` and
  `fixtures/paraphrase_chem-apunits.jsonl` — hand-written AP-style problem
  slices, validated by `evaluate_paraphrase.py --check-corpus`.
- ARM926EJ-S cross-compilation with `-Werror`; `solvers_chem.o` has no
  soft-float references.

The model tokenizer was regenerated for the 228-relation catalogue
(`runtime/bpe.h`, `runtime/fixtures/bpe_cases.txt`). Model weights must be
retrained against the new tokenizer before natural-language evaluation can
run; the solver and wording gates do not need weights.
