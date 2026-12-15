"""Many phrasings per relation, so the model learns the wording is noise.

relations.py emits exactly one sentence per relation, which a model can memorise
word for word. Training on a single phrasing produces a model that scores 100%
on new numbers with old words and collapses on anything a person would actually
type. This module supplies the surface variety.

The templates intentionally differ in word order, verb, and notation, while
every template for a relation keeps the same numbers in the same roles, so the
correct call is unchanged.
"""

from relations import amp, lin2, poly

from . import (  # noqa: F401
    algebra,
    calculus,
    chemistry,
    em,
    fluids,
    logs,
    modern,
    optics,
    physics,
    precalc,
    thermo,
    trig,
    units,
    waves,
)

TEMPLATES = {
    **precalc.TEMPLATES,
    **calculus.TEMPLATES,
    **algebra.TEMPLATES,
    **logs.TEMPLATES,
    **trig.TEMPLATES,
    **optics.TEMPLATES,
    **physics.TEMPLATES,
    **chemistry.TEMPLATES,
    **thermo.TEMPLATES,
    **em.TEMPLATES,
    **fluids.TEMPLATES,
    **modern.TEMPLATES,
    **units.TEMPLATES,
    **waves.TEMPLATES,
}

_ARG_NAMES = {
    "sin_eval": ("a",),
    "cos_eval": ("a",),
    "tan_eval": ("a",),
    "pythagoras": ("a", "b"),
    "law_sines": ("a", "A", "B"),
    "law_cosines": ("a", "b", "C"),
    "arc_length": ("r", "theta"),
    "log_eval": ("base", "x"),
    "ln_eval": ("x",),
    "log10_eval": ("x",),
    "compound_interest": ("P", "r", "n", "t"),
    "continuous_growth": ("P", "r", "t"),
    "half_life": ("initial", "hl", "t"),
    "doubling_time": ("r",),
    "arith_seq": ("a1", "d", "n"),
    "geom_seq": ("a1", "r", "n"),
    "abs_value_eq": ("a", "b", "c"),
    "linear_ineq": ("a", "b", "c"),
    "complete_square": ("a", "b", "c"),
    "factor_quadratic": ("a", "b", "c"),
    "kinetic_energy": ("m", "v"),
    "potential_energy": ("m", "h", "g"),
    "work": ("F", "d", "theta"),
    "power": ("W", "t"),
    "momentum": ("m", "v"),
    "newton2": ("m", "a"),
    "circular_accel": ("v", "r"),
    "wave_speed": ("f", "lam"),
    "specific_heat": ("m", "c", "dT"),
    "ohm_v": ("I", "R"),
    "ohm_power": ("I", "V"),
    "free_fall": ("h", "g"),
    "molarity": ("n", "V"),
    "ph": ("H",),
    "poh": ("OH",),
    "ph_from_poh": ("poh",),
    "percent_yield": ("actual", "theoretical"),
    "boyles": ("P1", "V1", "V2"),
    "charles": ("V1", "T1", "T2"),
    "combined_gas": ("P1", "V1", "T1", "P2", "T2"),
    "density": ("m", "V"),
    "stoichiometry": ("moles_given", "ratio"),
    "km_to_m": ("km",),
    "m_to_cm": ("m",),
    "celsius_to_fahrenheit": ("c",),
    "fahrenheit_to_celsius": ("f",),
    "kg_to_lb": ("kg",),
    "liters_to_ml": ("L",),
    "percent_error": ("measured", "accepted"),
    "percent_change": ("original", "new"),
    "percent_of": ("percent", "whole"),
    "ratio_share": ("total", "a", "b"),
    "average_speed": ("distance", "time"),
    "simple_interest": ("principal", "rate", "years"),
    "rectangle_area": ("width", "height"),
    "triangle_area": ("base", "height"),
    "volume_prism": ("length", "width", "height"),
    "combined_rate": ("a", "b"),
    "probability_single": ("favourable", "total"),
    "average_rate_of_change": ("a", "fa", "b", "fb"),
    "vector_add": ("ax", "ay", "bx", "by"),
    "vector_dot": ("ax", "ay", "bx", "by"),
    "vector_scale": ("ax", "ay", "k"),
    "collision_velocity": ("m1", "u1", "m2", "u2"),
    "series_resistance": ("r1", "r2", "r3"),
    "limiting_moles": ("mass_a", "mm_a", "mass_b", "mm_b"),
    "partial_pressure": ("n_i", "n_total", "P_total"),
    "cell_potential": ("e_cathode", "e_anode"),
    "ksp_from_solubility": ("s", "cation_count", "anion_count"),
    "beer_lambert": ("A", "epsilon", "l"),
    "atoms_from_mass": ("mass", "molar_mass"),
    "wavelength_from_frequency": ("frequency_thz",),
    "percent_dissociation": ("c0", "Ka"),
    "mixing_concentration": ("v1", "c1", "v2", "c2"),
    "hydrate_water": ("mass_hydrate", "mass_anhydrous", "mm_anhydrous", "mm_water"),
    "faraday_deposit": ("faradays", "electrons_per_ion", "molar_mass"),
    "rate_factor": ("f1", "o1", "f2", "o2"),
    "mass_from_molarity": ("c", "V", "molar_mass"),
    "gas_mixture_pressure": ("P_i", "V_i", "V_f"),
    "mixture_final_temperature": ("m1", "T1", "m2", "T2"),
    "stoich_volume_gas": ("V_given", "ratio"),
    "mass_from_percent_composition": ("percent", "total_mass"),
    "ph_of_water": ("pkw",),
    "vsepr_bond_angle": ("electron_domains", "lone_pairs"),
    "scientific_notation": ("mantissa", "exponent"),
    "average": ("a", "b", "c", "d"),
    "sinusoid": ("A", "B", "C"),
    "cubic_solve": ("a", "b", "c", "d"),
    "right_triangle": ("opp", "adj"),
    "quad_solve": ("a", "b", "c"),
    "deriv_poly3": ("a", "b", "c", "d", "x"),
    "integr_poly3": ("a", "b", "c", "d", "lo", "hi"),
    "linear2": ("a1", "b1", "c1", "a2", "b2", "c2"),
    "exp_solve": ("base", "k"),
    "kinematic_v": ("v0", "a", "t"),
    "proj_range": ("v0", "theta", "g"),
    "ohm_i": ("V", "R"),
    "excess_moles": ("v1", "c1", "v2", "c2"),
    "excess_concentration": ("v1", "c1", "v2", "c2"),
    "ion_from_ksp": ("ksp", "other", "count"),
    "ions_from_mixture": ("n1", "ions1", "n2", "ions2"),
    "kc_from_ice": ("initial", "product", "coefficient"),
    "min_of": ("a", "b"),
    "moles": ("mass", "mm"),
    "moles_from_molarity": ("c", "V"),
    "dilution": ("c1", "v1", "v2"),
    "dilution_v1": ("m1", "m2", "v2"),
    "molality": ("n", "kg"),
    "h_from_ph": ("ph",),
    "buffer_ph": ("pka", "base", "acid"),
    "calorimetry_mass": ("q", "c", "dT"),
    "calorimetry_c": ("q", "m", "dT"),
    "latent_heat": ("m", "L"),
    "first_law": ("q", "w"),
    "gibbs": ("dH", "T", "dS"),
    "carnot": ("t_hot", "t_cold"),
    "mass_percent": ("solute", "solution"),
    "stoich_mass": ("mass", "mm_given", "mm_product", "ratio"),
    "mole_fraction": ("na", "nb"),
    "kc_from_conc": ("product", "reactant", "coefficient"),
    "avg_rate": ("change", "time"),
    "heat_reaction": ("moles", "enthalpy"),
    "gas_work_isobaric": ("P", "dV"),
    "gas_heat_cp": ("n", "cp", "dT"),
    "entropy_change": ("q", "T"),
    "conduction_rate": ("k", "A", "dT", "d"),
    "radiation_power": ("T", "area"),
    "heat_pump_cop": ("t_cold", "t_hot"),
    "coulomb_force": ("q1", "q2", "r"),
    "electric_field_point": ("q", "r"),
    "capacitor_charge": ("C", "V"),
    "capacitor_energy": ("Q", "V"),
    "parallel_resistance": ("r1", "r2"),
    "motional_emf": ("B", "L", "v"),
    "gas_p": ("n", "T", "V"),
    "sig_figs": ("value", "n"),
    "friction_force": ("mu", "N"),
    "work_energy": ("m", "v0", "v"),
    "power_force": ("F", "v"),
    "energy_friction": ("m", "v0", "f", "d"),
    "impulse": ("F", "t"),
    "spring_energy": ("k", "x"),
    "pendulum_period": ("L", "g"),
    "torque": ("F", "r", "theta"),
    "snell_angle": ("n1", "th1", "n2"),
    "critical_angle": ("n1", "n2"),
    "lens_image_distance": ("f", "do"),
    "lens_magnification": ("di", "do"),
    "mirror_image_distance": ("f", "do"),
    "index_from_speed": ("v",),
    "sound_level": ("I",),
    "sound_intensity": ("L",),
    "doppler_freq": ("f", "v", "vs"),
    "beat_freq": ("f1", "f2"),
    "standing_wave_freq": ("n", "v", "L"),
    "string_freq": ("T", "mu", "L"),
    "double_slit_fringe": ("m", "lam", "L", "d"),
    "gauge_pressure": ("rho", "h", "g"),
    "buoyant_force": ("rho", "V", "g"),
    "continuity_velocity": ("A1", "v1", "A2"),
    "bernoulli_pressure": ("P1", "v1", "v2", "h1", "h2", "rho"),
    "volume_flow_rate": ("A", "v"),
    "pascal_press": ("F1", "A1", "A2"),
    "submerged_fraction": ("rho_obj", "rho_fluid"),
    "rms_speed": ("T", "M"),
    "gas_density": ("P", "M", "T"),
    "adiabatic_work": ("P1", "V1", "P2", "V2", "gamma"),
    "carnot_efficiency": ("Tc", "Th"),
    "internal_energy_gas": ("T",),
    "photon_energy_ev": ("lam",),
    "photoelectric_kev": ("lam", "phi"),
    "threshold_wavelength": ("phi",),
    "de_broglie_electron": ("V",),
    "bohr_energy_ev": ("n",),
    "bohr_transition_nm": ("n1", "n2"),
    "mass_energy_mev": ("m",),
    "half_life_fraction": ("t", "t_half"),
    "activity_bq": ("N", "t_half"),
    "stoich_rate": ("rate", "coeff_given", "coeff_target"),
    "avg_rate_coeff": ("change", "time", "coeff"),
    "order_from_rates": ("c1", "r1", "c2", "r2"),
    "order_from_factor": ("f_conc", "f_rate"),
    "rate_law_rate": ("k", "cA", "oA", "cB", "oB"),
    "rate_constant": ("rate", "cA", "oA", "cB", "oB"),
    "elementary_rate": ("k", "conc", "coeff"),
    "first_order_conc": ("c0", "k", "t"),
    "first_order_time": ("c0", "ct", "k"),
    "first_order_k": ("c0", "ct", "t"),
    "first_order_half": ("k",),
    "second_order_conc": ("c0", "k", "t"),
    "second_order_half": ("c0", "k"),
    "second_order_k": ("c0", "ct", "t"),
    "zero_order_conc": ("c0", "k", "t"),
    "zero_order_half": ("c0", "k"),
    "zero_order_k": ("c0", "ct", "t"),
    "order_from_half_life": ("t1", "c1", "t2", "c2"),
    "arrhenius_ea": ("k1", "k2", "T1", "T2"),
    "arrhenius_k2": ("k1", "ea", "T1", "T2"),
    "arrhenius_k": ("A", "ea", "T"),
    "arrhenius_fraction": ("ea", "T"),
    "ea_from_slope": ("slope",),
    "profile_enthalpy": ("ea_fwd", "ea_rev"),
    "second_order_time": ("c0", "ct", "k"),
    "zero_order_time": ("c0", "ct", "k"),
    "avg_atomic_mass": ("mass1", "abundance1", "mass2", "abundance2"),
    "effective_nuclear_charge": ("Z", "shielding"),
    "formal_charge": ("valence", "nonbonding", "bonds"),
    "bond_order": ("bonding", "antibonding"),
    "unit_cell_density": ("Z", "molar_mass", "edge_pm"),
    "graham_effusion": ("m1", "m2"),
    "van_der_waals": ("n", "V", "T", "a", "b"),
    "heating_curve_energy": ("m", "c", "dT", "L"),
    "titration_volume": ("c_acid", "v_acid", "c_base", "ratio"),
    "electrons_transferred": ("initial_ox", "final_ox", "atoms"),
    "hess_law": ("dh1", "factor1", "dh2", "factor2"),
    "bond_enthalpy": ("bonds_broken", "bonds_formed"),
    "reaction_enthalpy_formation": ("products_sum", "reactants_sum"),
    "reaction_quotient": ("products", "reactants", "coeff_p", "coeff_r"),
    "kp_from_pressures": ("initial", "product", "coefficient"),
    "weak_acid_ph": ("c0", "ka"),
    "weak_base_ph": ("c0", "kb"),
    "pka_pkb": ("pka",),
    "entropy_reaction": ("products_sum", "reactants_sum"),
    "gibbs_from_k": ("T", "K"),
    "k_from_gibbs": ("dg", "T"),
    "nernst": ("e0", "n", "Q"),
    "gibbs_cell": ("n", "E"),
    "electrolysis_time": ("mass", "molar_mass", "electrons", "current"),
}

_POLY_COEFFS = {
    "quad_solve": 3,
    "deriv_poly3": 4,
    "integr_poly3": 4,
    "abs_value_eq": 2,
    "linear_ineq": 2,
    "complete_square": 3,
    "factor_quadratic": 3,
    "cubic_solve": 4,
}

_POLY_SLICE = {"sinusoid": (1, 3)}

_SYSTEMS = {"linear2"}

_COEF = {"sinusoid"}


def is_held_out(name, index):
    """Every fifth phrasing is reserved, spread across the list.

    Taking the last phrasing instead would make the held-out set
    systematically the oddest one and understate what the model learned.
    """

    return index % 5 == 4


def train_indices(name):
    return [i for i in range(len(TEMPLATES[name])) if not is_held_out(name, i)]


def held_out_indices(name):
    return [i for i in range(len(TEMPLATES[name])) if is_held_out(name, i)]


def render(name, params, index):
    """Render `params` (in relation argument order) with phrasing `index`."""

    fields = dict(zip(_ARG_NAMES[name], params))
    if name in _POLY_COEFFS:
        fields["p"] = poly(list(params[:_POLY_COEFFS[name]]))
    if name in _POLY_SLICE:
        lo, hi = _POLY_SLICE[name]
        fields["p"] = poly(list(params[lo:hi]))
    if name in _SYSTEMS:
        fields["e1"] = lin2(*params[:3])
        fields["e2"] = lin2(*params[3:6])
    if name in _COEF:
        fields["a"] = amp(params[0])
    if name == "sig_figs":
        fields["figs"] = "figure" if params[1] == 1 else "figures"
    bank = TEMPLATES[name]
    return bank[index % len(bank)].format(**fields)


def count(name):
    return len(TEMPLATES[name])
