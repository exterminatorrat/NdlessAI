TEMPLATES = {
    "molarity": [
        "{n} mol of solute is dissolved in {V} L of solution. Find the molarity.",
        "Find the molarity when {n} mol is dissolved in {V} L.",
        "What is the molarity of a solution containing {n} mol in {V} L?",
        "Compute the molarity for {n} mol of solute in {V} L of solution.",
        "A solution holds {n} mol of solute in {V} L. Determine its molarity.",
        "Calculate the molarity when {n} mol is present in {V} L.",
        "How many moles per litre are there if {n} mol is in {V} L?",
        "Find M for n = {n} mol and V = {V} L.",
        "A {V} L solution contains {n} mol of solute. What is its molarity?",
        "Determine the concentration in mol/L for {n} mol in {V} L.",
        "What is the molarity of a solution with {n} mol in {V} L?",
        "A solution of {n} mol in {V} L has what molarity?",
        "Find the molar concentration when {n} mol is dissolved in {V} L.",
    ],
    "ph": [
        "A solution has a hydrogen ion concentration of {H} mol/L. Find its pH.",
        "Find the pH of a solution with hydrogen ion concentration {H} mol/L.",
        "What is the pH when the hydrogen ion concentration is {H} mol/L?",
        "Compute the pH for a hydrogen ion concentration of {H} mol/L.",
        "A solution has [H+] = {H} mol/L. Determine its pH.",
        "Calculate the pH of a solution whose hydrogen ion concentration is {H} mol/L.",
        "What pH corresponds to a hydrogen ion concentration of {H} mol/L?",
        "Find pH for [H+] = {H} mol/L.",
        "Given a hydrogen ion concentration of {H} mol/L, what is the pH?",
        "Determine the pH of a solution with [H+] equal to {H} mol/L.",
    ],
    "poh": [
        "A solution has a hydroxide ion concentration of {OH} mol/L. Find its pOH.",
        "Find the pOH of a solution with hydroxide ion concentration {OH} mol/L.",
        "What is the pOH when the hydroxide ion concentration is {OH} mol/L?",
        "Compute the pOH for a hydroxide ion concentration of {OH} mol/L.",
        "A solution has [OH-] = {OH} mol/L. Determine its pOH.",
        "Calculate the pOH of a solution whose hydroxide ion concentration is {OH} mol/L.",
        "What pOH corresponds to a hydroxide ion concentration of {OH} mol/L?",
        "Find pOH for [OH-] = {OH} mol/L.",
        "Given a hydroxide ion concentration of {OH} mol/L, what is the pOH?",
        "Determine the pOH of a solution with [OH-] equal to {OH} mol/L.",
    ],
    "ph_from_poh": [
        "A solution has a pOH of {poh}. Find its pH.",
        "Find the pH of a solution with pOH {poh}.",
        "What is the pH when the pOH is {poh}?",
        "Compute the pH for a pOH of {poh}.",
        "A solution has pOH = {poh}. Determine its pH.",
        "Calculate the pH of a solution whose pOH is {poh}.",
        "What pH corresponds to a pOH of {poh}?",
        "Find pH for pOH = {poh}.",
        "Given a pOH of {poh}, what is the pH?",
        "Determine the pH of a solution with pOH equal to {poh}.",
    ],
    "percent_yield": [
        "A reaction should produce {theoretical} g but yields {actual} g. Find the percent yield.",
        "Find the percent yield when {actual} g is obtained from a theoretical {theoretical} g.",
        "What is the percent yield if {actual} g results from an expected {theoretical} g?",
        "Compute the percent yield for {actual} g actual and {theoretical} g theoretical.",
        "A reaction gives {actual} g against a theoretical yield of {theoretical} g. Determine the percent yield.",
        "Calculate the percent yield when {actual} g is collected from {theoretical} g expected.",
        "How efficient is a reaction that makes {actual} g instead of {theoretical} g?",
        "Find the yield percentage for actual {actual} g and theoretical {theoretical} g.",
        "An experiment produces {actual} g where {theoretical} g was predicted. What is the percent yield?",
        "Determine the percent yield of {actual} g obtained versus {theoretical} g theoretical.",
    ],
    "boyles": [
        "A gas at {P1} atm occupies {V1} L. It is compressed to {V2} L at constant temperature. Find the new pressure.",
        "Find the new pressure when a gas at {P1} atm and {V1} L is compressed to {V2} L.",
        "What pressure results when {V1} L of gas at {P1} atm is reduced to {V2} L?",
        "Compute the final pressure for {P1} atm at {V1} L compressed to {V2} L.",
        "A gas at {P1} atm in {V1} L changes to {V2} L at constant temperature. Determine the pressure.",
        "Calculate the new pressure when the volume of a gas at {P1} atm goes from {V1} L to {V2} L.",
        "What is the pressure after {V1} L at {P1} atm is compressed to {V2} L?",
        "Find P2 for P1 = {P1} atm, V1 = {V1} L, V2 = {V2} L.",
        "A sample at {P1} atm occupies {V1} L and is squeezed to {V2} L. What is its new pressure?",
        "Determine the pressure of a gas compressed from {V1} L to {V2} L, starting at {P1} atm.",
        "A gas compressed from {V1} L to {V2} L began at {P1} atm. What is the new pressure?",
        "Starting from {V1} L at {P1} atm, a gas is squeezed to {V2} L. Find the pressure.",
    ],
    "charles": [
        "A gas occupies {V1} L at {T1} K. It is heated to {T2} K at constant pressure. Find the new volume.",
        "Find the new volume when a gas at {V1} L and {T1} K is heated to {T2} K.",
        "What volume results when {V1} L of gas at {T1} K is warmed to {T2} K?",
        "Compute the final volume for {V1} L at {T1} K heated to {T2} K.",
        "A gas at {V1} L and {T1} K changes to {T2} K at constant pressure. Determine the volume.",
        "Calculate the new volume when a gas at {T1} K and {V1} L is raised to {T2} K.",
        "What is the volume after {V1} L at {T1} K is heated to {T2} K?",
        "Find V2 for V1 = {V1} L, T1 = {T1} K, T2 = {T2} K.",
        "A sample of {V1} L at {T1} K is warmed to {T2} K. What is its new volume?",
        "Determine the volume of a gas heated from {T1} K to {T2} K, starting at {V1} L.",
        "A gas heated from {T1} K to {T2} K began at {V1} L. What volume does it reach?",
        "Starting at {V1} L, a gas is warmed from {T1} K to {T2} K. Find the new volume.",
    ],
    "combined_gas": [
        "A gas at {P1} atm occupies {V1} L at {T1} K. It changes to {P2} atm at {T2} K. Find the new volume.",
        "Find the new volume when a gas at {P1} atm, {V1} L and {T1} K becomes {P2} atm at {T2} K.",
        "What volume results when {P1} atm and {V1} L at {T1} K change to {P2} atm and {T2} K?",
        "Compute the final volume for {P1} atm, {V1} L, {T1} K going to {P2} atm, {T2} K.",
        "A gas at {P1} atm in {V1} L at {T1} K is changed to {P2} atm and {T2} K. Determine the volume.",
        "Calculate the new volume when {V1} L at {P1} atm and {T1} K becomes {P2} atm at {T2} K.",
        "What is the volume after a gas at {P1} atm, {V1} L, {T1} K reaches {P2} atm and {T2} K?",
        "Find V2 for P1 = {P1} atm, V1 = {V1} L, T1 = {T1} K, P2 = {P2} atm, T2 = {T2} K.",
        "A sample of {V1} L at {P1} atm and {T1} K moves to {P2} atm and {T2} K. What is its new volume?",
        "Determine the volume of a gas changing from {P1} atm, {V1} L, {T1} K to {P2} atm, {T2} K.",
    ],
    "density": [
        "A sample has a mass of {m} g and a volume of {V} mL. Find its density.",
        "Find the density of a sample with mass {m} g and volume {V} mL.",
        "What is the density when {m} g occupies {V} mL?",
        "Compute the density for a mass of {m} g and a volume of {V} mL.",
        "A substance of {m} g fills {V} mL. Determine its density.",
        "Calculate the density of {m} g of material with volume {V} mL.",
        "How dense is a sample of {m} g that takes up {V} mL?",
        "Find d for m = {m} g and V = {V} mL.",
        "A {m} g sample occupies {V} mL. What is its density?",
        "Determine the density of a material with mass {m} g and volume {V} mL.",
    ],
    "stoichiometry": [
        "{moles_given} mol of reactant reacts with a product ratio of {ratio} to 1. Find the moles of product formed.",
        "Find the moles of product when {moles_given} mol reacts at a {ratio} to 1 ratio.",
        "What amount of product forms from {moles_given} mol with a {ratio} to 1 ratio?",
        "Compute the product moles for {moles_given} mol and a ratio of {ratio} to 1.",
        "A reaction consumes {moles_given} mol and produces at {ratio} to 1. Determine the product moles.",
        "Calculate the moles of product from {moles_given} mol at a {ratio} to 1 ratio.",
        "How many moles of product come from {moles_given} mol with ratio {ratio} to 1?",
        "Find n_product for {moles_given} mol and ratio {ratio}.",
        "Given {moles_given} mol of reactant and a {ratio} to 1 ratio, what is the product yield in moles?",
        "Determine the product moles from {moles_given} mol reacting at {ratio} to 1.",
    ],
    "moles": [
        "How many moles are in {mass} g of a substance with molar mass {mm} g/mol?",
        "Convert {mass} g of a substance with molar mass {mm} g/mol into moles.",
        "How many mol are in {mass} grams when one mole weighs {mm} g?",
        "A sample of {mass} g has molar mass {mm} g/mol. How many moles is that?",
        "Find the number of moles in {mass} g given a molar mass of {mm} g/mol.",
        "What is the amount of substance in mol for {mass} g at {mm} g/mol?",
        "Given {mass} g and a molar mass of {mm} g/mol, compute n.",
        "You have {mass} g of a compound whose molar mass is {mm} g/mol. Find the moles.",
        "Determine the mole count of {mass} g of a chemical with {mm} g/mol.",
        "A mass of {mass} g corresponds to how many moles at {mm} g/mol?",
    ],
    "dilution": [
        "What is the molarity after diluting {v1} mL of {c1} M solution to a final volume of {v2} mL?",
        "Dilute {v1} mL of {c1} M solution up to {v2} mL. What is the new concentration?",
        "You take {v1} mL of a {c1} M solution and add water to {v2} mL. Find the molarity.",
        "What concentration results from bringing {v1} mL of {c1} M up to {v2} mL?",
        "{v1} mL of {c1} M is diluted to {v2} mL. What molarity do you get?",
        "A {c1} M solution of volume {v1} mL is made up to {v2} mL. Find the new molarity.",
        "Find the final concentration when {v1} mL of {c1} M solution is diluted to {v2} mL.",
        "Starting with {v1} mL at {c1} M and diluting to {v2} mL, what is the resulting M?",
        "Calculate the molarity after adding solvent to {v1} mL of {c1} M until the volume is {v2} mL.",
        "What is the diluted concentration of a {c1} M solution taken from {v1} mL to {v2} mL?",
    ],
    "gas_p": [
        "Find the pressure of {n} mol of ideal gas at {T} K in {V} L. Use R = 0.08206 L atm / (mol K).",
        "What pressure do {n} mol of gas exert at {T} K in {V} L? Use R = 0.08206.",
        "Calculate the pressure of {n} mol of ideal gas occupying {V} L at {T} K, R = 0.08206.",
        "With {n} mol at {T} K in {V} L, what is the pressure? Take R = 0.08206.",
        "Use the ideal gas law to get the pressure for {n} mol, {T} K, {V} L, R = 0.08206.",
        "An ideal gas of {n} mol sits at {T} K in a {V} L container. Find the pressure with R = 0.08206.",
        "Determine the pressure exerted by {n} mol of gas at temperature {T} K and volume {V} L, R = 0.08206.",
        "What is the pressure when a container of volume {V} L holds {n} mol at {T} K? Use R = 0.08206.",
        "Compute p for n = {n} mol, T = {T} K, V = {V} L with R = 0.08206.",
        "Given {n} mol, {T} K and {V} L of ideal gas, what pressure results? R = 0.08206.",
    ],
    "dilution_v1": [
        "What volume of {m1} M stock solution is needed to prepare {v2} mL of {m2} M solution?",
        "Find the volume of {m1} M solution required to make {v2} mL at {m2} M.",
        "How much {m1} M stock must be diluted to {v2} mL to give {m2} M?",
        "Compute the stock volume for {m1} M diluted to {v2} mL at {m2} M.",
        "A {m2} M solution of {v2} mL is prepared from {m1} M stock. Determine the stock volume.",
        "Calculate how many mL of {m1} M solution make {v2} mL of {m2} M solution.",
        "What volume at {m1} M is needed to produce {v2} mL of {m2} M solution?",
        "Find V1 for M1 = {m1} M, M2 = {m2} M and V2 = {v2} mL.",
        "Diluting some {m1} M stock to {v2} mL gives {m2} M. What stock volume was used?",
        "Determine the volume of {m1} M stock that yields {v2} mL of {m2} M.",
    ],
    "molality": [
        "{n} mol of solute is dissolved in {kg} kg of solvent. Find the molality.",
        "Find the molality when {n} mol is dissolved in {kg} kg of solvent.",
        "What is the molality of a solution of {n} mol in {kg} kg of solvent?",
        "Compute the molality for {n} mol of solute per {kg} kg of solvent.",
        "A solution contains {n} mol of solute in {kg} kg of solvent. Determine its molality.",
        "Calculate the molality when {n} mol is present in {kg} kg of solvent.",
        "How many moles per kilogram are there if {n} mol is in {kg} kg of solvent?",
        "Find m for n = {n} mol and solvent mass {kg} kg.",
        "A sample of {kg} kg of solvent holds {n} mol of solute. What is its molality?",
        "Determine the molality for {n} mol in {kg} kg of solvent.",
    ],
    "h_from_ph": [
        "A solution has a pH of {ph}. Find its hydrogen ion concentration.",
        "Find the hydrogen ion concentration of a solution with pH {ph}.",
        "What is [H+] when the pH is {ph}?",
        "Compute the hydrogen ion concentration for a pH of {ph}.",
        "A solution has pH = {ph}. Determine its hydrogen ion concentration.",
        "Calculate [H+] for a solution whose pH is {ph}.",
        "What hydrogen ion concentration corresponds to a pH of {ph}?",
        "Find [H+] in mol/L for pH = {ph}.",
        "Given a pH of {ph}, what is the hydrogen ion concentration?",
        "Determine the hydrogen ion concentration of a solution with pH equal to {ph}.",
    ],
    "buffer_ph": [
        "A buffer contains {base} M conjugate base and {acid} M weak acid with pKa {pka}. Find the pH.",
        "Find the pH of a buffer with {base} M base, {acid} M acid and pKa {pka}.",
        "What is the pH of a buffer whose conjugate base is {base} M, acid {acid} M and pKa {pka}?",
        "Compute the buffer pH for {base} M base, {acid} M acid and pKa {pka}.",
        "A buffer has pKa {pka} with {base} M base and {acid} M acid. Determine its pH.",
        "Calculate the pH of a buffer made from {base} M base and {acid} M acid with pKa {pka}.",
        "What pH does a buffer of {base} M base and {acid} M acid reach at pKa {pka}?",
        "Find pH for pKa = {pka}, base = {base} M and acid = {acid} M.",
        "With {base} M conjugate base and {acid} M weak acid at pKa {pka}, what is the pH?",
        "Determine the pH of a buffer containing {base} M base and {acid} M acid when pKa = {pka}.",
    ],
    "calorimetry_mass": [
        "{q} J of heat raises the temperature of a sample of specific heat {c} J/(g C) by {dT} degrees. Find its mass.",
        "Find the mass of a sample that absorbs {q} J when heated by {dT} degrees with c = {c} J/(g C).",
        "What mass warms by {dT} degrees on absorbing {q} J, given a specific heat of {c} J/(g C)?",
        "Compute the mass for {q} J, {c} J/(g C) and a {dT} degree rise.",
        "A sample of specific heat {c} J/(g C) takes in {q} J and rises {dT} degrees. Determine its mass.",
        "Calculate the mass when {q} J raises a substance of c = {c} J/(g C) through {dT} degrees.",
        "How many grams does a sample have if {q} J gives a {dT} degree rise at {c} J/(g C)?",
        "Find m for q = {q} J, c = {c} J/(g C) and dT = {dT} degrees.",
        "Absorbing {q} J warms a sample of {c} J/(g C) by {dT} degrees. What is its mass?",
        "Determine the mass of a material of specific heat {c} J/(g C) that heats {dT} degrees on {q} J.",
    ],
    "calorimetry_c": [
        "{m} g of material absorbs {q} J as it warms by {dT} degrees. Find its specific heat.",
        "Find the specific heat of {m} g that absorbs {q} J over a {dT} degree rise.",
        "What is the specific heat when {m} g takes in {q} J and warms {dT} degrees?",
        "Compute c for a mass of {m} g absorbing {q} J through {dT} degrees.",
        "A sample of {m} g gains {q} J and warms by {dT} degrees. Determine its specific heat.",
        "Calculate the specific heat of {m} g of material that absorbs {q} J in rising {dT} degrees.",
        "How much heat per gram per degree does a sample of {m} g have if {q} J gives a {dT} degree rise?",
        "Find c for q = {q} J, m = {m} g and dT = {dT} degrees.",
        "A {m} g sample absorbs {q} J and rises {dT} degrees. What is its specific heat?",
        "Determine the specific heat of a material whose {m} g warms {dT} degrees on {q} J.",
    ],
    "latent_heat": [
        "{m} g of a substance with latent heat {L} J/g changes phase completely. Find the energy required.",
        "Find the energy needed for {m} g to change phase when the latent heat is {L} J/g.",
        "What energy does a phase change of {m} g absorb at {L} J/g?",
        "Compute the heat for {m} g with a latent heat of {L} J/g.",
        "A sample of {m} g has latent heat {L} J/g. Determine the energy of its phase change.",
        "Calculate the energy needed to convert {m} g of a substance with L = {L} J/g.",
        "How much heat does it take to change the phase of {m} g at {L} J/g?",
        "Find q for m = {m} g and L = {L} J/g.",
        "{m} g changes phase with a latent heat of {L} J/g. What energy is absorbed?",
        "Determine the latent heat energy for {m} g of material with {L} J/g.",
    ],
    "first_law": [
        "The heat added to a system is {q} J and the work done on it is {w} J. Find the change in internal energy.",
        "Find the internal energy change when {q} J of heat is added and {w} J of work is done on the system.",
        "What is the change in internal energy for q = {q} J and w = {w} J?",
        "Compute dU when a system takes in {q} J of heat and has {w} J of work done on it.",
        "A system absorbs {q} J of heat while {w} J of work is done on it. Determine the change in internal energy.",
        "Calculate the internal energy change for {q} J of heat added and {w} J of work done on the system.",
        "By how much does internal energy change if {q} J of heat enters and {w} J of work is done on the system?",
        "Apply the first law with heat {q} J and work on system {w} J. Find the internal energy change.",
        "A system gains {q} J of heat and {w} J of work is performed on it. What is its internal energy change?",
        "Determine dU for heat {q} J added and work {w} J done on the system.",
    ],
    "gibbs": [
        "A reaction has an enthalpy change of {dH} kJ and an entropy change of {dS} J/K at {T} K. Find the change in Gibbs free energy.",
        "Find the Gibbs free energy change for dH = {dH} kJ, dS = {dS} J/K and T = {T} K.",
        "What is the change in Gibbs free energy when {dH} kJ of enthalpy and {dS} J/K of entropy change at {T} K?",
        "Compute the Gibbs free energy change given {dH} kJ, {dS} J/K and {T} K.",
        "At {T} K a reaction has an enthalpy change of {dH} kJ and an entropy change of {dS} J/K. Determine its Gibbs free energy change.",
        "Calculate the Gibbs free energy change for an enthalpy change of {dH} kJ and an entropy change of {dS} J/K at {T} K.",
        "With dH = {dH} kJ, T = {T} K and dS = {dS} J/K, what is the Gibbs free energy change?",
        "Find dG from dH = {dH} kJ, T = {T} K and dS = {dS} J/K.",
        "An enthalpy change of {dH} kJ and entropy change of {dS} J/K occur at {T} K. What is the Gibbs free energy change?",
        "Determine the Gibbs free energy change at {T} K for an enthalpy change of {dH} kJ and an entropy change of {dS} J/K.",
    ],
    "carnot": [
        "A Carnot engine operates between {t_hot} K and {t_cold} K. Find its efficiency.",
        "Find the efficiency of a Carnot engine working between {t_hot} K and {t_cold} K.",
        "What efficiency does a Carnot engine have between hot reservoir {t_hot} K and cold reservoir {t_cold} K?",
        "Compute the Carnot efficiency for source {t_hot} K and sink {t_cold} K.",
        "A Carnot engine takes heat at {t_hot} K and rejects it at {t_cold} K. Determine its efficiency.",
        "Calculate the efficiency of a Carnot cycle operating between {t_hot} K and {t_cold} K.",
        "What is the maximum efficiency of a heat engine running between {t_hot} K and {t_cold} K?",
        "Find the Carnot efficiency for T_hot = {t_hot} K and T_cold = {t_cold} K.",
        "A reversible engine runs between {t_hot} K and {t_cold} K. What is its efficiency?",
        "Determine the efficiency of an engine whose reservoirs are at {t_hot} K and {t_cold} K.",
    ],
}

TEMPLATES["mass_percent"] = [
    "A solution is made from {solute} g of solute and {solution} g of solution. Find the mass percent of the solute.",
    "Find the mass percent when {solute} g of solute is dissolved in {solution} g of solution.",
    "What is the mass percent of a solution of {solute} g of solute in {solution} g of solution?",
    "Compute the mass percent for {solute} g of solute in {solution} g of solution.",
    "A solution contains {solute} g of solute in {solution} g of solution. Determine its mass percent.",
    "Calculate the mass percent of solute when {solute} g is in {solution} g of solution.",
    "Find the mass percent for a {solution} g solution holding {solute} g of solute.",
    "Given {solute} g of solute and {solution} g of solution, what is the mass percent?",
]

TEMPLATES["stoich_mass"] = [
    "{mass} g of a reactant with molar mass {mm_given} g/mol reacts, giving a product at a product-to-reactant ratio of {ratio}. The product's molar mass is {mm_product} g/mol. Find the mass of product.",
    "Find the mass of product when {mass} g of reactant (molar mass {mm_given} g/mol) reacts at a ratio of {ratio} to one, the product's molar mass being {mm_product} g/mol.",
    "What mass of product forms from {mass} g of a reactant of molar mass {mm_given} g/mol, at a product-to-reactant ratio of {ratio}, with product molar mass {mm_product} g/mol?",
    "Calculate the product mass for {mass} g of reactant with molar mass {mm_given} g/mol, a ratio of {ratio} to one, and product molar mass {mm_product} g/mol.",
    "A reaction uses {mass} g of a substance of molar mass {mm_given} g/mol at a ratio of {ratio} product units per reactant unit. The product has molar mass {mm_product} g/mol. Find the product mass.",
    "Determine the mass of product from {mass} g of reactant (molar mass {mm_given} g/mol) where the product-to-reactant ratio is {ratio} and the product's molar mass is {mm_product} g/mol.",
    "Find the mass of product formed when {mass} g of reactant of molar mass {mm_given} g/mol reacts at a ratio of {ratio} to one, with a product of molar mass {mm_product} g/mol.",
    "For {mass} g of reactant with molar mass {mm_given} g/mol, a product-to-reactant ratio of {ratio}, and product molar mass {mm_product} g/mol, find the product mass.",
]

TEMPLATES["excess_concentration"] = [
    "A {v1} mL volume of {c1} M solution is mixed with {v2} mL of {c2} M solution and the two react one to one. Find the concentration of the reagent left over.",
    "Find the concentration of the excess reagent after {v1} mL of {c1} M solution reacts one to one with {v2} mL of {c2} M solution.",
    "Two solutions react one to one: {v1} mL at {c1} M and {v2} mL at {c2} M. Determine the leftover reagent's concentration in the mixture.",
    "What is the concentration of the unreacted reagent when {v2} mL of {c2} M solution is added to {v1} mL of {c1} M solution in a one-to-one reaction?",
    "Calculate the concentration left over when a {v1} mL volume of {c1} M solution meets {v2} mL of {c2} M solution, one to one.",
    "Determine the concentration of reagent remaining after {v1} mL of {c1} M solution and {v2} mL of {c2} M solution react one to one.",
    "A mixture brings together {v1} mL of {c1} M solution and {v2} mL of {c2} M solution that react one to one. Find the leftover concentration.",
    "Find the concentration of the reagent in excess after {v1} mL of {c1} M solution reacts completely with {v2} mL of {c2} M solution.",
]

TEMPLATES["excess_moles"] = [
    "A {v1} mL sample of {c1} M solution is mixed with {v2} mL of {c2} M solution and the two react one to one. Find the moles of reagent left over.",
    "Find the moles of excess reagent when {v2} mL of {c2} M solution is added to {v1} mL of {c1} M solution that reacts with it one to one.",
    "Two solutions react one to one: {v1} mL at {c1} M and {v2} mL at {c2} M. Determine the amount left over in moles.",
    "How many moles of the reagent are left over after {v1} mL of {c1} M solution meets {v2} mL of {c2} M solution, one to one?",
    "Calculate the moles of unreacted reagent when a {v1} mL volume of {c1} M solution is combined with {v2} mL of {c2} M solution.",
    "Determine the excess in moles when {v1} mL of {c1} M solution and {v2} mL of {c2} M solution react one to one.",
    "A mixture brings together {v1} mL of {c1} M solution and {v2} mL of {c2} M solution. What amount of reagent remains, in moles?",
    "Find the moles left over after {v2} mL of {c2} M solution reacts one to one with {v1} mL of {c1} M solution.",
]

TEMPLATES["ions_from_mixture"] = [
    "A solution holds {n1} mol of a salt that gives {ions1} of the ion per formula unit, and {n2} mol of another that gives {ions2}. Find the total moles of that ion.",
    "Find the total moles of an ion when {n1} mol of a salt contributing {ions1} per unit is mixed with {n2} mol of one contributing {ions2}.",
    "A mixture contains {n1} mol of a first salt ({ions1} ions per unit) and {n2} mol of a second ({ions2} per unit). Determine the moles of the shared ion.",
    "How many moles of the ion are present if {n1} mol of a salt with {ions1} per unit and {n2} mol of a salt with {ions2} per unit are dissolved together?",
    "Calculate the total moles of an ion from {n1} mol of a salt giving {ions1} per unit and {n2} mol of a salt giving {ions2} per unit.",
    "Two salts are dissolved: {n1} mol at {ions1} ions per unit and {n2} mol at {ions2}. Find the total moles of the ion.",
    "Determine the moles of an ion contributed by {n1} mol of a salt with {ions1} per unit and {n2} mol of one with {ions2}.",
    "Given {n1} mol at {ions1} ions per formula unit and {n2} mol at {ions2}, what is the total amount of the ion?",
]

TEMPLATES["ion_from_ksp"] = [
    "A saturated solution holds {other} mol/L of one ion, and the compound gives {count} of the other ion per formula unit. Ksp is {ksp}. Find the concentration of the other ion.",
    "One ion sits at {other} mol/L and the salt releases {count} of the other ion per formula unit. With Ksp {ksp}, find that ion's concentration.",
    "Find the concentration of the second ion when the first is {other} mol/L, the formula unit carries {count} of the second, and Ksp is {ksp}.",
    "A precipitate sits in equilibrium with {other} mol/L of one ion and {count} of the other per formula unit. Determine the other ion's concentration, given Ksp {ksp}.",
    "What is the other ion's concentration if one ion is {other} mol/L, the salt has {count} of the other per unit, and Ksp is {ksp}?",
    "Calculate the second ion's concentration when the first is {other} mol/L, the salt gives {count} per formula unit, and Ksp is {ksp}.",
    "With one ion at {other} mol/L, {count} of the other per formula unit and Ksp {ksp}, find the second ion's concentration.",
    "Determine the concentration of the ion appearing {count} times per unit when the other is {other} mol/L and Ksp is {ksp}.",
]

TEMPLATES["kc_from_ice"] = [
    "A rigid vessel is charged so that the initial concentration of the reactant is {initial} mol/L. At equilibrium the product is {product} mol/L, and the reaction makes {coefficient} mol of product per mol of reactant. Find Kc.",
    "The reactant starts at {initial} mol/L. At equilibrium {product} mol/L of product is present, with {coefficient} product units per reactant unit. Determine Kc.",
    "Find Kc when a reactant begins at {initial} mol/L and equilibrium leaves {product} mol/L of product, the reaction ratio being {coefficient} to one.",
    "An equilibrium mixture comes from a reactant at {initial} mol/L and holds {product} mol/L of product; {coefficient} mol of product forms per mol of reactant. Compute Kc.",
    "Starting from {initial} mol/L of reactant, equilibrium gives {product} mol/L of product at a ratio of {coefficient}. What is Kc?",
    "Calculate Kc for a reaction whose reactant starts at {initial} mol/L and whose equilibrium product concentration is {product} mol/L at a ratio of {coefficient}.",
    "The initial concentration is {initial} mol/L and the equilibrium product concentration is {product} mol/L at a {coefficient}:1 ratio. Find Kc.",
    "Determine Kc from an initial reactant concentration of {initial} mol/L and an equilibrium product concentration of {product} mol/L, with {coefficient} product units per reactant unit.",
]

TEMPLATES["moles_from_molarity"] = [
    "A volume of {V} L of a solution of concentration {c} mol/L is measured out. Find the number of moles of solute in it.",
    "How many moles of solute are in {V} L of a {c} mol/L solution?",
    "Find the moles of solute contained in {V} L of a solution whose concentration is {c} mol/L.",
    "{V} L of a {c} mol/L solution is available. Determine the amount of solute in moles.",
    "What number of moles of solute does {V} L of {c} mol/L solution contain?",
    "Calculate the moles of solute in {V} L of a {c} mol/L solution.",
    "A {c} mol/L solution is measured out to {V} L. How many moles of solute are there?",
    "Given {V} L of a solution at {c} mol/L, find the moles of solute dissolved.",
    "Determine the number of moles of solute in {V} L of a {c} mol/L solution.",
]

TEMPLATES["mole_fraction"] = [
    "A mixture holds {na} mol of gas A and {nb} mol of gas B. Find the mole fraction of A.",
    "Find the mole fraction of A when {na} mol of A is mixed with {nb} mol of B.",
    "What is the mole fraction of A in a mixture of {na} mol A and {nb} mol B?",
    "Compute the mole fraction of A for {na} mol of A and {nb} mol of B.",
    "A gas mixture contains {na} mol of A and {nb} mol of B. Determine the mole fraction of A.",
    "Calculate the mole fraction of A when the mixture has {na} mol of A and {nb} mol of B.",
    "Find the mole fraction of A in a gas mixture of {na} mol A and {nb} mol B.",
    "Given {na} mol of A and {nb} mol of B, what is the mole fraction of A?",
]

TEMPLATES["kc_from_conc"] = [
    "At equilibrium a reaction mixture has {product} M of product and {reactant} M of reactant. The product has coefficient {coefficient} and the reactant coefficient 1. Find Kc.",
    "Find Kc when equilibrium concentrations are {product} M for the product and {reactant} M for the reactant, with product coefficient {coefficient}.",
    "What is Kc for a mixture at equilibrium with {product} M product and {reactant} M reactant, the product coefficient being {coefficient}?",
    "Compute Kc at equilibrium where the product is {product} M with coefficient {coefficient} and the reactant is {reactant} M.",
    "A reaction reaches equilibrium at {product} M product (coefficient {coefficient}) and {reactant} M reactant. Determine Kc.",
    "Calculate Kc when the product concentration is {product} M with coefficient {coefficient} and the reactant concentration is {reactant} M.",
    "Find the equilibrium constant Kc for {product} M of product (coefficient {coefficient}) and {reactant} M of reactant.",
    "Given {product} M product with coefficient {coefficient} and {reactant} M reactant at equilibrium, what is Kc?",
]

TEMPLATES["avg_rate"] = [
    "The concentration of a reactant falls by {change} M over {time} s. Find the average rate of the reaction.",
    "Find the average rate when a reactant concentration drops by {change} M in {time} s.",
    "What is the average rate of reaction if the concentration decreases by {change} M over {time} s?",
    "Compute the average rate for a change of {change} M over {time} s.",
    "A reactant decreases by {change} M in {time} s. Determine the average rate of the reaction.",
    "Calculate the average reaction rate when the concentration falls {change} M in {time} s.",
    "Find the average rate of reaction, given a {change} M decrease over {time} s.",
    "Given a concentration change of {change} M over {time} s, what is the average rate of reaction?",
]

TEMPLATES["heat_reaction"] = [
    "A reaction releases {enthalpy} kJ per mole. Find the heat released when {moles} mol reacts.",
    "Find the heat released when {moles} mol of a reaction that gives {enthalpy} kJ per mole occurs.",
    "What heat is released when {moles} mol reacts if the enthalpy is {enthalpy} kJ/mol?",
    "Compute the heat released by {moles} mol of a reaction with enthalpy {enthalpy} kJ/mol.",
    "A reaction has an enthalpy of {enthalpy} kJ/mol. Determine the heat released by {moles} mol.",
    "Calculate the heat released when {moles} mol reacts, given {enthalpy} kJ/mol.",
    "Find the total heat released from {moles} mol at {enthalpy} kJ per mole.",
    "Given {moles} mol and an enthalpy of {enthalpy} kJ/mol, what is the heat released?",
]

TEMPLATES["limiting_moles"] = [
    "{mass_a} g of a reagent with molar mass {mm_a} g/mol reacts with {mass_b} g of one with molar mass {mm_b} g/mol. Find the smaller number of moles.",
    "Two reactants are supplied as {mass_a} g at {mm_a} g/mol and {mass_b} g at {mm_b} g/mol. Which amount of substance is smaller, in moles?",
    "Find the limiting number of moles when {mass_a} g of molar mass {mm_a} meets {mass_b} g of molar mass {mm_b}.",
    "A reaction is given {mass_a} g of a compound of molar mass {mm_a} and {mass_b} g of one of molar mass {mm_b}. What is the smaller mole count?",
    "Calculate the moles of the limiting reagent for {mass_a} g at {mm_a} g/mol against {mass_b} g at {mm_b} g/mol.",
    "Which reagent limits the reaction: {mass_a} g at {mm_a} g/mol or {mass_b} g at {mm_b} g/mol? Give the smaller number of moles.",
    "For {mass_a} g of molar mass {mm_a} and {mass_b} g of molar mass {mm_b}, find the smaller quantity in moles.",
    "Determine the limiting amount in moles for the pair {mass_a} g ({mm_a} g/mol) and {mass_b} g ({mm_b} g/mol).",
    "Two reagents are weighed out at {mass_a} g and {mass_b} g, with molar masses {mm_a} and {mm_b}. Give the smaller mole value.",
    "Find how many moles the limiting reagent supplies: {mass_a} g of {mm_a} g/mol against {mass_b} g of {mm_b} g/mol.",
]

TEMPLATES["partial_pressure"] = [
    "A gas mixture holds {n_i} mol of one component out of {n_total} mol in total. The total pressure is {P_total} atm. Find the partial pressure of that component.",
    "Find the partial pressure of {n_i} mol of a gas in a mixture of {n_total} mol whose total pressure is {P_total} atm.",
    "What is the partial pressure of a component present at {n_i} mol in a mixture of {n_total} mol at {P_total} atm in total?",
    "{n_i} mol of gas A is mixed with other gases to give {n_total} mol in total at a pressure of {P_total} atm. Find the partial pressure of A.",
    "Compute the partial pressure of a gas that contributes {n_i} mol to {n_total} mol of mixture held at {P_total} atm.",
    "A sealed vessel holds {n_i} mol of oxygen among {n_total} mol of gas at a total pressure of {P_total} atm. Determine the partial pressure of the oxygen.",
    "Determine the partial pressure of a gas of {n_i} mol in a {n_total} mol mixture at {P_total} atm.",
    "Find the pressure that {n_i} mol exerts in a mixture of {n_total} mol at a total pressure of {P_total} atm.",
    "Given {n_i} mol of one gas, {n_total} mol of mixture and {P_total} atm of total pressure, find the partial pressure of that gas.",
    "Exhaled gas holds {n_i} mol of water vapour in {n_total} mol of gas at {P_total} atm. What is the partial pressure of the vapour?",
    "What partial pressure does a component at {n_i} mol have in a mixture totalling {n_total} mol at {P_total} atm?",
]

TEMPLATES["cell_potential"] = [
    "A voltaic cell has a cathode with standard reduction potential {e_cathode} V and an anode with standard reduction potential {e_anode} V. Find the standard cell potential.",
    "Find the standard cell potential of a cell whose cathode half-reaction has E = {e_cathode} V and whose anode half-reaction has E = {e_anode} V.",
    "What is the cell potential when the cathode's standard reduction potential is {e_cathode} V and the anode's is {e_anode} V?",
    "Compute the standard cell potential for a cathode at {e_cathode} V paired with an anode at {e_anode} V.",
    "A cell is built from a cathode half-cell at {e_cathode} V and an anode half-cell at {e_anode} V. Determine its standard potential.",
    "Calculate the cell potential for the pair {e_cathode} V at the cathode and {e_anode} V at the anode.",
    "A galvanic cell couples a cathode at {e_cathode} V to an anode at {e_anode} V. What voltage does it deliver under standard conditions?",
    "Given a cathode standard potential of {e_cathode} V and an anode standard potential of {e_anode} V, find the standard cell emf.",
    "Determine the standard cell potential from a cathode at {e_cathode} V and an anode at {e_anode} V.",
    "A table lists {e_cathode} V for the cathode half-reaction and {e_anode} V for the anode half-reaction. What is the standard cell potential?",
    "What standard emf results when the cathode half-cell is at {e_cathode} V and the anode half-cell is at {e_anode} V?",
]

TEMPLATES["ksp_from_solubility"] = [
    "A sparingly soluble salt dissolves to give {s} mol per litre of dissolved formula units. Each formula unit supplies {cation_count} cations and {anion_count} anions. Find the solubility product constant.",
    "Find Ksp for a salt whose molar solubility is {s} mol/L and which yields {cation_count} cations and {anion_count} anions per formula unit.",
    "What is Ksp when {s} mol/L of a salt dissolves, giving {cation_count} cations and {anion_count} anions per formula unit?",
    "Compute Ksp for a salt of solubility {s} mol/L that dissociates into {cation_count} cations and {anion_count} anions.",
    "A saturated solution holds {s} mol/L of dissolved salt; each formula unit gives {cation_count} cations and {anion_count} anions. Determine its Ksp.",
    "Calculate the solubility product for {s} mol/L of a salt producing {cation_count} cations and {anion_count} anions per formula unit.",
    "Find Ksp for a salt whose molar solubility is {s} mol/L and whose formula contains {cation_count} cations and {anion_count} anions.",
    "Given a molar solubility of {s} mol/L with {cation_count} cations and {anion_count} anions per formula unit, what is Ksp?",
    "Determine the solubility product constant of a salt dissolving at {s} mol/L into {cation_count} cations and {anion_count} anions.",
    "A saturated solution of a salt has a molar solubility of {s} mol/L, releasing {cation_count} cations and {anion_count} anions per formula unit. What is its Ksp?",
    "What solubility product does a salt have if {s} mol/L dissolves and each unit releases {cation_count} cations and {anion_count} anions?",
]

TEMPLATES["beer_lambert"] = [
    "A solution has an absorbance of {A} with a molar absorptivity of {epsilon} L/(mol cm) through a path length of {l} cm. Find its concentration.",
    "Find the concentration of a solution of absorbance {A}, molar absorptivity {epsilon} L/(mol cm) and path length {l} cm.",
    "What concentration gives an absorbance of {A} when the molar absorptivity is {epsilon} L/(mol cm) and the cell is {l} cm long?",
    "Compute the concentration for absorbance {A}, molar absorptivity {epsilon} L/(mol cm), and a path of {l} cm.",
    "A spectrophotometer reads {A} for a solution of molar absorptivity {epsilon} L/(mol cm), in a cuvette {l} cm thick. Determine its concentration.",
    "Calculate the concentration from an absorbance of {A}, a molar absorptivity of {epsilon} L/(mol cm), and {l} cm of solution in the light path.",
    "Find the molarity of a solution of absorbance {A} and molar absorptivity {epsilon} L/(mol cm) measured through {l} cm.",
    "Given absorbance {A}, molar absorptivity {epsilon} L/(mol cm) and path length {l} cm, what is the concentration?",
    "Determine the concentration of a sample reading {A} at a molar absorptivity of {epsilon} L/(mol cm) in a {l} cm cell.",
    "A Beer's law experiment gives {A} for a dye of molar absorptivity {epsilon} L/(mol cm) in a cell {l} cm wide. What is the dye concentration?",
    "What concentration corresponds to an absorbance of {A} for a species of molar absorptivity {epsilon} L/(mol cm) in a {l} cm path?",
]

TEMPLATES["atoms_from_mass"] = [
    "A sample of mass {mass} g has a molar mass of {molar_mass} g/mol. Find the number of atoms in it.",
    "Find the number of atoms in {mass} g of a substance whose molar mass is {molar_mass} g/mol.",
    "How many atoms are present in {mass} g of a substance of molar mass {molar_mass} g/mol?",
    "Compute the atom count for {mass} g of a substance with molar mass {molar_mass} g/mol.",
    "A {mass} g sample of a metal has molar mass {molar_mass} g/mol. Determine how many atoms it contains.",
    "Calculate the number of atoms in a sample of {mass} g whose molar mass is {molar_mass} g/mol.",
    "Find how many atoms {mass} g of a substance represents, given a molar mass of {molar_mass} g/mol.",
    "Given {mass} g of a substance of molar mass {molar_mass} g/mol, what number of atoms is that?",
    "Determine the atom count in {mass} g of a compound of molar mass {molar_mass} g/mol.",
    "How many atoms does {mass} g of a substance of molar mass {molar_mass} g/mol hold?",
    "What number of atoms is there in {mass} g of material of molar mass {molar_mass} g/mol?",
]

TEMPLATES["wavelength_from_frequency"] = [
    "Radiation has a frequency of {frequency_thz} THz. Find its wavelength in metres.",
    "Find the wavelength in metres of radiation whose frequency is {frequency_thz} THz.",
    "What wavelength does radiation at {frequency_thz} THz have, in metres?",
    "Compute the wavelength in metres for a frequency of {frequency_thz} THz.",
    "A wave oscillates at {frequency_thz} THz. Determine its wavelength in metres.",
    "Calculate the wavelength of a photon of frequency {frequency_thz} THz, in metres.",
    "Find the wavelength in metres corresponding to {frequency_thz} THz.",
    "Given a frequency of {frequency_thz} THz, what is the wavelength in metres?",
    "Determine the wavelength in metres of electromagnetic radiation at {frequency_thz} THz.",
    "An ultraviolet lamp runs at {frequency_thz} THz. What is its wavelength in metres?",
    "What is the wavelength, in metres, of light of frequency {frequency_thz} THz?",
]

TEMPLATES["percent_dissociation"] = [
    "A weak acid of concentration {c0} mol/L has Ka = {Ka}. Find its percent dissociation.",
    "Find the percent dissociation of a {c0} mol/L weak acid whose Ka is {Ka}.",
    "What is the percent dissociation when a weak acid is {c0} mol/L and Ka is {Ka}?",
    "Compute the percent dissociation for a {c0} mol/L solution of an acid with Ka = {Ka}.",
    "A {c0} mol/L solution of a weak acid has Ka = {Ka}. Use the small-x approximation and give the percent dissociation.",
    "Calculate the percentage of a {c0} mol/L weak acid that dissociates, given Ka = {Ka}.",
    "Find the percent ionization of a weak acid at {c0} mol/L with Ka = {Ka}.",
    "Given a weak acid concentration of {c0} mol/L and Ka = {Ka}, what percent dissociates?",
    "Determine the percent dissociation of a {c0} mol/L acid of Ka {Ka}, assuming x is small against the initial concentration.",
    "A weak acid solution of {c0} mol/L reports Ka = {Ka}. What fraction of it dissociates, as a percentage?",
    "What percent dissociation does a {c0} mol/L weak acid of Ka = {Ka} show?",
]

TEMPLATES["mixing_concentration"] = [
    "A volume of {v1} mL of a {c1} mol/L solution is added to {v2} mL of a {c2} mol/L solution of the same solute. Find the concentration of the mixture.",
    "Find the concentration after {v1} mL of a {c1} mol/L solution is mixed with {v2} mL of a {c2} mol/L solution.",
    "What is the concentration of a solution made from {v1} mL at {c1} mol/L and {v2} mL at {c2} mol/L of the same solute?",
    "Compute the final concentration when {v1} mL of {c1} mol/L is added to {v2} mL of {c2} mol/L.",
    "{v1} mL of {c1} mol/L is poured into {v2} mL of {c2} mol/L of the same solute. Determine the resulting concentration.",
    "Calculate the concentration of the mixture formed from {v1} mL at {c1} mol/L and {v2} mL at {c2} mol/L.",
    "Find the molarity after {v1} mL of a {c1} M solution and {v2} mL of a {c2} M solution are combined.",
    "Given {v1} mL of {c1} mol/L and {v2} mL of {c2} mol/L of the same substance, what is the mixture's concentration?",
    "Determine the concentration of the solution obtained by mixing {v1} mL of {c1} mol/L with {v2} mL of {c2} mol/L.",
    "Two portions of the same solution, {v1} mL at {c1} mol/L and {v2} mL at {c2} mol/L, are combined. What concentration results?",
    "What concentration does a mixture of {v1} mL of {c1} mol/L and {v2} mL of {c2} mol/L have?",
]

TEMPLATES["hydrate_water"] = [
    "A hydrated salt of mass {mass_hydrate} g is heated until the water is driven off, leaving {mass_anhydrous} g of anhydrous salt of molar mass {mm_anhydrous} g/mol. Water has molar mass {mm_water} g/mol. Find the number of moles of water per mole of anhydrous salt.",
    "Find x in salt.xH2O when {mass_hydrate} g of the hydrate leaves {mass_anhydrous} g of anhydrous salt of molar mass {mm_anhydrous} g/mol, water being {mm_water} g/mol.",
    "What is the water of crystallisation per formula unit if {mass_hydrate} g of a hydrate gives {mass_anhydrous} g of the anhydrous salt of molar mass {mm_anhydrous} g/mol, with water at {mm_water} g/mol?",
    "Compute the moles of water per mole of salt for a hydrate where {mass_hydrate} g loses water to leave {mass_anhydrous} g of anhydrous material of molar mass {mm_anhydrous} g/mol, water at {mm_water} g/mol.",
    "Heating {mass_hydrate} g of a hydrate drives off its water and leaves {mass_anhydrous} g of the anhydrous salt, molar mass {mm_anhydrous} g/mol. Determining the moles of water per mole requires water's molar mass of {mm_water} g/mol.",
    "Calculate the ratio of water to salt for a hydrate of initial mass {mass_hydrate} g that leaves {mass_anhydrous} g of anhydrous salt of molar mass {mm_anhydrous} g/mol, water at {mm_water} g/mol.",
    "Find how many waters of hydration each formula unit carries when {mass_hydrate} g of hydrate yields {mass_anhydrous} g of the anhydrous salt of molar mass {mm_anhydrous} g/mol, taking water as {mm_water} g/mol.",
    "Given {mass_hydrate} g of a hydrate, {mass_anhydrous} g of anhydrous salt, a salt molar mass of {mm_anhydrous} g/mol and water at {mm_water} g/mol, what is the water-to-salt ratio?",
    "Determine the moles of water bound per mole of salt if {mass_hydrate} g of a hydrate leaves {mass_anhydrous} g of anhydrous salt of molar mass {mm_anhydrous} g/mol, with {mm_water} g/mol for water.",
    "A sample of {mass_hydrate} g of a hydrate loses its water in an oven and weighs {mass_anhydrous} g afterwards; the anhydrous salt has molar mass {mm_anhydrous} g/mol and water {mm_water} g/mol. What is x in the hydrate formula?",
    "What number of water molecules per formula unit does a hydrate have if {mass_hydrate} g of it drives off water to {mass_anhydrous} g of anhydrous salt of molar mass {mm_anhydrous} g/mol, water being {mm_water} g/mol?",
]

TEMPLATES["faraday_deposit"] = [
    "Electrolysis passes {faradays} faraday of charge through a solution in which each metal ion takes {electrons_per_ion} electrons to plate out. The metal has molar mass {molar_mass} g/mol. Find the mass deposited.",
    "Find the mass of metal plated out when {faradays} faraday of charge reduces ions that need {electrons_per_ion} electrons each, the metal's molar mass being {molar_mass} g/mol.",
    "What mass of metal deposits when {faradays} faraday of electricity passes through a solution of ions requiring {electrons_per_ion} electrons each, for a metal of molar mass {molar_mass} g/mol?",
    "Compute the deposit mass for {faradays} faraday through a bath where the ion takes {electrons_per_ion} electrons and the metal has molar mass {molar_mass} g/mol.",
    "A plating bath receives {faradays} faraday of charge; the metal ion needs {electrons_per_ion} electrons and the metal's molar mass is {molar_mass} g/mol. Determine the mass deposited.",
    "Calculate how many grams plate out when {faradays} faraday of charge is passed and the ion requires {electrons_per_ion} electrons, the metal being {molar_mass} g/mol.",
    "Find the mass of metal deposited by {faradays} faraday on a cathode where the ion takes {electrons_per_ion} electrons and the metal has molar mass {molar_mass} g/mol.",
    "Given {faradays} faraday of charge, an ion taking {electrons_per_ion} electrons and a metal of molar mass {molar_mass} g/mol, what mass is deposited?",
    "Determine the mass electroplated when {faradays} faraday passes through a solution whose ions need {electrons_per_ion} electrons each, the metal at {molar_mass} g/mol.",
    "An electrolysis cell passes {faradays} faraday of charge to deposit a metal of molar mass {molar_mass} g/mol whose ion takes {electrons_per_ion} electrons. What mass is collected?",
    "What mass of metal does {faradays} faraday of charge deposit from a solution of ions taking {electrons_per_ion} electrons, if the metal is {molar_mass} g/mol?",
]

TEMPLATES["rate_factor"] = [
    "The first reactant's concentration is multiplied by {f1} and its order is {o1}; the second reactant's concentration is multiplied by {f2} and its order is {o2}. By what factor does the rate change?",
    "Find the factor by which the rate changes when the first concentration is multiplied by {f1} with order {o1} and the second by {f2} with order {o2}.",
    "What happens to the rate if the first reactant's concentration is scaled by {f1}, order {o1}, and the second scaled by {f2}, order {o2}?",
    "Compute the rate factor for a change of {f1} in the first concentration (order {o1}) and {f2} in the second (order {o2}).",
    "A rate law is first order {o1} in one reactant and order {o2} in the other. The concentrations are multiplied by {f1} and by {f2} respectively: what is the new rate factor?",
    "Calculate how much faster the reaction runs when the first concentration is multiplied by {f1} (order {o1}) and the second by {f2} (order {o2}).",
    "Find the multiplier on the rate when the first concentration changes by a factor of {f1} with order {o1} and the second by {f2} with order {o2}.",
    "Given a factor of {f1} applied to a reactant of order {o1} and {f2} applied to one of order {o2}, what is the overall rate factor?",
    "Determine the factor by which the rate is multiplied when the first concentration is scaled by {f1}, its order being {o1}, and the second by {f2}, its order being {o2}.",
    "Two concentrations change: the first is multiplied by {f1} (order {o1}) and the second by {f2} (order {o2}). What is the resulting rate ratio?",
    "What factor multiplies the rate when one concentration is scaled by {f1} with order {o1} and another by {f2} with order {o2}?",
]

TEMPLATES["mass_from_molarity"] = [
    "A volume of {V} L of a {c} mol/L solution contains a solute of molar mass {molar_mass} g/mol. Find the mass of solute dissolved.",
    "Find the mass of solute in {V} L of a {c} mol/L solution whose molar mass is {molar_mass} g/mol.",
    "What mass of solute is present in {V} L of a {c} mol/L solution of molar mass {molar_mass} g/mol?",
    "Compute the mass of solute for {V} L at {c} mol/L with molar mass {molar_mass} g/mol.",
    "A {V} L portion of a {c} mol/L solution holds a solute of molar mass {molar_mass} g/mol. Determine its mass.",
    "Calculate the grams of solute in {V} L of a {c} mol/L solution of a substance of molar mass {molar_mass} g/mol.",
    "Find how many grams of solute {V} L of a {c} mol/L solution contains, the solute being {molar_mass} g/mol.",
    "Given {V} L of a {c} mol/L solution and a solute molar mass of {molar_mass} g/mol, what mass is dissolved?",
    "Determine the mass of solute dissolved in {V} L of a {c} mol/L solution of molar mass {molar_mass} g/mol.",
    "An aliquot of {V} L is taken from a {c} mol/L solution of a solute of molar mass {molar_mass} g/mol. What mass does it carry?",
    "What mass of solute does {V} L of a {c} mol/L solution hold when the solute's molar mass is {molar_mass} g/mol?",
]

TEMPLATES["gas_mixture_pressure"] = [
    "One component of a gas mixture exerts {P_i} atm while it occupies {V_i} L. The mixture is transferred to a {V_f} L vessel at constant temperature. Find that component's new partial pressure.",
    "Find the new partial pressure of a component that exerts {P_i} atm in {V_i} L when the gas is moved to {V_f} L at constant temperature.",
    "What partial pressure does a component of {P_i} atm in {V_i} L exert once the mixture occupies {V_f} L?",
    "Compute the new partial pressure for a component at {P_i} atm occupying {V_i} L that is expanded to {V_f} L.",
    "A gas component at {P_i} atm in a {V_i} L vessel is transferred to {V_f} L at the same temperature. Determine its partial pressure.",
    "Calculate the partial pressure after a component exerting {P_i} atm in {V_i} L is moved into {V_f} L.",
    "Find the partial pressure of a component whose {P_i} atm fills {V_i} L when the volume becomes {V_f} L.",
    "Given {P_i} atm in {V_i} L and a new volume of {V_f} L at constant temperature, what is the partial pressure?",
    "Determine the new partial pressure of a mixture component reading {P_i} atm in {V_i} L that is compressed or expanded to {V_f} L.",
    "A sample of gas exerts {P_i} atm in {V_i} L and is then held in {V_f} L at the same temperature. What partial pressure does it show?",
    "What pressure does a component at {P_i} atm in {V_i} L come to when its volume is {V_f} L?",
]

TEMPLATES["mixture_final_temperature"] = [
    "A mass of {m1} g of water at {T1} K is mixed with {m2} g of water at {T2} K in an insulated container. Find the final temperature.",
    "Find the final temperature when {m1} g of water at {T1} K meets {m2} g at {T2} K.",
    "What final temperature results from mixing {m1} g of water at {T1} K with {m2} g at {T2} K?",
    "Compute the final temperature for {m1} g at {T1} K combined with {m2} g at {T2} K.",
    "{m1} g of water at {T1} K is poured into {m2} g at {T2} K in a calorimeter. Determine the equilibrium temperature.",
    "Calculate the temperature reached when {m1} g of water at {T1} K and {m2} g at {T2} K are mixed.",
    "Find the equilibrium temperature of {m1} g of water at {T1} K added to {m2} g at {T2} K.",
    "Given {m1} g at {T1} K and {m2} g at {T2} K of the same liquid, what final temperature is reached?",
    "Determine the final temperature after {m1} g of water at {T1} K is mixed with {m2} g at {T2} K, with no heat lost.",
    "Two water samples, {m1} g at {T1} K and {m2} g at {T2} K, are combined in an insulated cup. What temperature do they settle at?",
    "What temperature does a mixture of {m1} g of water at {T1} K and {m2} g at {T2} K reach?",
]

TEMPLATES["stoich_volume_gas"] = [
    "{V_given} L of a gaseous reactant is consumed at constant temperature and pressure. Each mole of it produces {ratio} mol of gaseous product. Find the volume of product formed.",
    "Find the product volume when {V_given} L of gas reacts, giving {ratio} mol of gas per mole consumed, at constant temperature and pressure.",
    "What volume of gaseous product forms from {V_given} L of reactant gas in a {ratio} to one mole ratio?",
    "Compute the product volume for {V_given} L of reactant gas with a molar ratio of {ratio}.",
    "{V_given} L of gas reacts at constant temperature and pressure, producing {ratio} mol of gas per mole. Determine the product volume.",
    "Calculate the volume of gas produced when {V_given} L of reactant reacts in a {ratio}:1 ratio at constant pressure.",
    "Find the volume of gaseous product from {V_given} L of a reactant whose mole ratio to product is {ratio}.",
    "Given {V_given} L of gaseous reactant and a mole ratio of {ratio} to the product, what volume of gas forms?",
    "Determine the product volume when {V_given} L of gas is consumed and each mole yields {ratio} mol of product gas.",
    "A reaction consumes {V_given} L of gas and makes {ratio} mol of product gas per mole, at the same temperature and pressure. What product volume results?",
    "What volume of product gas is formed from {V_given} L of reactant gas at a ratio of {ratio} to one?",
]

TEMPLATES["mass_from_percent_composition"] = [
    "A sample is {percent} percent of one element by mass and has a total mass of {total_mass} g. Find the mass of that element in the sample.",
    "Find the mass of an element that is {percent} percent by mass of a {total_mass} g sample.",
    "What mass of element is present when it makes up {percent} percent of a {total_mass} g sample?",
    "Compute the element's mass for a {percent} percent composition in a {total_mass} g sample.",
    "A sample weighing {total_mass} g is {percent} percent that element by mass. Determine the element's mass.",
    "Calculate the mass of element in {total_mass} g of material whose composition is {percent} percent.",
    "Find how many grams of the element a {total_mass} g sample holds at {percent} percent by mass.",
    "Given a sample of {total_mass} g and a composition of {percent} percent, what mass is that element?",
    "Determine the mass of element in a {total_mass} g sample that analyses as {percent} percent of it.",
    "An analysis gives {percent} percent of one element in a {total_mass} g sample. What mass does that element contribute?",
    "What mass of element corresponds to {percent} percent of a sample weighing {total_mass} g?",
]

TEMPLATES["ph_of_water"] = [
    "At a particular temperature the ionic product of water makes pKw = {pkw}. Find the pH of pure water at that temperature.",
    "Find the pH of pure water where pKw = {pkw}.",
    "What is the pH of neutral water when pKw is {pkw}?",
    "Compute the pH of pure water for a pKw of {pkw}.",
    "Pure water has pKw = {pkw} at some temperature. Determine its pH.",
    "Calculate the pH of water at a temperature where pKw = {pkw}.",
    "Find the pH of pure water given an ionic product exponent of pKw = {pkw}.",
    "Given pKw = {pkw}, what is the pH of pure water?",
    "Determine the pH of neutral water whose pKw is {pkw}.",
    "At the temperature in question pKw = {pkw}. What pH does pure water show there?",
    "What pH does pure water have at a temperature where pKw = {pkw}?",
]

TEMPLATES["vsepr_bond_angle"] = [
    "A molecule has {electron_domains} electron domains around its central atom and {lone_pairs} of them are lone pairs. Find its bond angle in degrees, from the VSEPR table.",
    "Find the bond angle of a molecule with {electron_domains} electron domains and {lone_pairs} lone pairs.",
    "What bond angle does VSEPR give for {electron_domains} electron domains with {lone_pairs} lone pairs?",
    "Read the bond angle from the VSEPR table for {electron_domains} electron domains and {lone_pairs} lone pairs.",
    "A molecule's central atom carries {electron_domains} electron domains, of which {lone_pairs} are lone pairs. Give its bond angle in degrees.",
    "Look up the bond angle for {electron_domains} electron domains and {lone_pairs} lone pairs on the central atom.",
    "What angle separates the bonds when {electron_domains} domains surround the central atom and {lone_pairs} are lone pairs?",
    "With {electron_domains} electron domains and {lone_pairs} lone pairs, what bond angle does the VSEPR table list?",
    "Determine the bond angle for a central atom with {electron_domains} electron domains, {lone_pairs} of them lone pairs.",
    "A VSEPR table lists the angle for {electron_domains} electron domains and {lone_pairs} lone pairs. What angle does this molecule have?",
    "What bond angle, in degrees, corresponds to {electron_domains} electron domains and {lone_pairs} lone pairs?",
]

TEMPLATES["stoich_rate"] = [
    "For a reaction whose balanced equation has coefficient {coeff_given} on species A and coefficient {coeff_target} on species B, species A is consumed at a rate of {rate} M/s. What is the rate of formation of B?",
    "In a reaction, species A has stoichiometric coefficient {coeff_given} and disappears at {rate} M/s. Species B has coefficient {coeff_target}. Find the rate at which B forms.",
    "A reactant with coefficient {coeff_given} is consumed at an initial rate of {rate} M/s, while the product has coefficient {coeff_target}. Determine the product's rate of formation.",
    "The balanced equation shows coefficient {coeff_given} for the species disappearing at {rate} M/s and coefficient {coeff_target} for the species appearing. Calculate the rate of appearance.",
    "Species A is consumed at {rate} M/s and has coefficient {coeff_given}; the product B has coefficient {coeff_target} in the balanced reaction. Find the rate of formation of B in M/s.",
    "For the reaction, the rate of disappearance of the species with coefficient {coeff_given} is {rate} M/s. Find the rate of appearance of the species with coefficient {coeff_target}.",
    "One species in a balanced reaction has coefficient {coeff_given} and is consumed at {rate} M/s. Another has coefficient {coeff_target}. What is the latter's rate of formation?",
    "A stoichiometric coefficient of {coeff_given} belongs to the reactant consumed at {rate} M/s, and the coefficient of the product is {coeff_target}. Determine the rate of formation of the product.",
    "Given coefficient {coeff_given} on the reactant consumed at {rate} M/s and coefficient {coeff_target} on the product, find the product's rate of formation.",
    "What rate of formation does a product have when its coefficient is {coeff_target} and the reactant with coefficient {coeff_given} is consumed at {rate} M/s?",
]

TEMPLATES["avg_rate_coeff"] = [
    "A reactant whose stoichiometric coefficient in the balanced equation is {coeff} falls in concentration by {change} M over {time} s. What is the average rate of the reaction?",
    "Find the average rate of reaction when a species of coefficient {coeff} decreases by {change} M in {time} s.",
    "The concentration of a reactant with coefficient {coeff} drops by {change} M during {time} s. Calculate the average reaction rate.",
    "For a reaction where the reactant has coefficient {coeff}, the concentration changes by {change} M in {time} s. Determine the average rate of reaction.",
    "A species with coefficient {coeff} is consumed at an average concentration change of {change} M over {time} s. Find the average rate of the reaction.",
    "What is the reaction rate if a reactant whose coefficient is {coeff} changes by {change} M over {time} s?",
    "Given a reactant coefficient of {coeff} and a concentration change of {change} M over {time} s, calculate the average rate of the reaction.",
    "A balanced equation gives the reactant coefficient {coeff}. Its concentration falls {change} M in {time} s. Find the reaction rate.",
    "Compute the average rate of reaction for a species of coefficient {coeff} whose concentration decreases by {change} M in {time} s.",
    "The reactant has coefficient {coeff}; its concentration drops {change} M in {time} s. What is the average rate of reaction?",
]

TEMPLATES["order_from_rates"] = [
    "In trial 1 the concentration of reactant A is {c1} M and the initial rate is {r1} M/s. In trial 2 the concentration of A is {c2} M and the initial rate is {r2} M/s. Find the reaction order with respect to A.",
    "Two trials compare reactant A. Trial 1 uses [A] = {c1} M with initial rate {r1} M/s; trial 2 uses [A] = {c2} M with initial rate {r2} M/s. Determine the order in A.",
    "An experiment measures an initial rate of {r1} M/s when [A] = {c1} M, and {r2} M/s when [A] = {c2} M. What is the reaction order with respect to A?",
    "From the data, [A] = {c1} M gives an initial rate of {r1} M/s, while [A] = {c2} M gives {r2} M/s. Calculate the order of the reaction in A.",
    "Find the order with respect to A if doubling or changing its concentration from {c1} M to {c2} M changes the initial rate from {r1} M/s to {r2} M/s.",
    "A kinetics experiment reports initial rates of {r1} M/s at {c1} M A and {r2} M/s at {c2} M A. Determine the reaction order in A.",
    "Given two trials with concentration {c1} M and rate {r1} M/s, then concentration {c2} M and rate {r2} M/s, what is the order in A?",
    "What reaction order with respect to A follows from an initial rate of {r1} M/s at [A] = {c1} M and {r2} M/s at [A] = {c2} M?",
    "Trial 1 has [A] = {c1} M and rate {r1} M/s; trial 2 has [A] = {c2} M and rate {r2} M/s. Compute the order in A from the method of initial rates.",
    "Determine the order of reaction in A using the initial rates {r1} M/s at {c1} M and {r2} M/s at {c2} M.",
]

TEMPLATES["order_from_factor"] = [
    "When the concentration of a reactant is multiplied by {f_conc}, the rate of the reaction is multiplied by {f_rate}. What is the reaction order with respect to that reactant?",
    "A concentration change by a factor of {f_conc} changes the rate by a factor of {f_rate}. Find the reaction order in that reactant.",
    "If multiplying a reactant's concentration by {f_conc} multiplies the rate by {f_rate}, what is the order in that reactant?",
    "The rate increases by a factor of {f_rate} when a reactant concentration increases by a factor of {f_conc}. Determine the reaction order.",
    "Find the order with respect to a reactant when its concentration is scaled by {f_conc} and the rate scales by {f_rate}.",
    "What is the order in a reactant if its concentration is multiplied by {f_conc} and the rate is multiplied by {f_rate}?",
    "A factor of {f_conc} on one concentration produces a factor of {f_rate} on the rate. Calculate the order with respect to that reactant.",
    "Determine the reaction order from a concentration multiplier of {f_conc} and a rate multiplier of {f_rate}.",
    "Scaling a reactant concentration by {f_conc} scales the rate by {f_rate}. What order in that reactant does this show?",
    "Given a concentration factor of {f_conc} and a rate factor of {f_rate}, find the order of the reaction in that reactant.",
]

TEMPLATES["rate_law_rate"] = [
    "A reaction has the rate law rate = k[A]^{oA}[B]^{oB} with k = {k}. Find the reaction rate when [A] = {cA} M and [B] = {cB} M.",
    "The rate law is rate = k[A]^{oA}[B]^{oB}, with rate constant {k}. Calculate the rate for [A] = {cA} M and [B] = {cB} M.",
    "For a reaction with rate constant {k}, order {oA} in A and order {oB} in B, what is the rate when [A] = {cA} M and [B] = {cB} M?",
    "Use the rate law rate = k[A]^{oA}[B]^{oB} to find the rate for k = {k}, [A] = {cA} M, and [B] = {cB} M.",
    "Given k = {k}, rate = k[A]^{oA}[B]^{oB}, find the rate at [A] = {cA} M and [B] = {cB} M.",
    "The reaction is order {oA} in A and order {oB} in B with k = {k}. Determine its rate at [A] = {cA} M and [B] = {cB} M.",
    "Calculate the reaction rate from rate = k[A]^{oA}[B]^{oB} using k = {k}, [A] = {cA} M, and [B] = {cB} M.",
    "What rate does rate = k[A]^{oA}[B]^{oB} predict when k = {k}, [A] = {cA} M, and [B] = {cB} M?",
    "A reaction follows rate = k[A]^{oA}[B]^{oB}. With k = {k}, [A] = {cA} M, and [B] = {cB} M, find the rate in M/s.",
    "Find the rate of reaction for k = {k} and concentrations [A] = {cA} M and [B] = {cB} M, given orders {oA} in A and {oB} in B.",
]

TEMPLATES["rate_constant"] = [
    "The initial rate of a reaction is {rate} M/s when [A] = {cA} M and [B] = {cB} M. The reaction is order {oA} in A and order {oB} in B. Find the rate constant.",
    "Find the rate constant when the rate is {rate} M/s at [A] = {cA} M and [B] = {cB} M, with order {oA} in A and {oB} in B.",
    "A reaction has initial rate {rate} M/s for [A] = {cA} M and [B] = {cB} M. Given the orders {oA} in A and {oB} in B, calculate k.",
    "Calculate the rate constant for a reaction whose rate is {rate} M/s at [A] = {cA} M and [B] = {cB} M, with orders {oA} and {oB} in A and B respectively.",
    "Given an initial rate of {rate} M/s, [A] = {cA} M, [B] = {cB} M, order {oA} in A, and order {oB} in B, determine the rate constant.",
    "What rate constant gives a rate of {rate} M/s when [A] = {cA} M and [B] = {cB} M, with order {oA} in A and {oB} in B?",
    "The rate is {rate} M/s at [A] = {cA} M and [B] = {cB} M, and the reaction is order {oA} in A and order {oB} in B. Find k.",
    "Determine the rate constant from a rate of {rate} M/s, concentrations [A] = {cA} M and [B] = {cB} M, and orders {oA} in A and {oB} in B.",
    "With rate {rate} M/s at [A] = {cA} M and [B] = {cB} M, and reaction orders {oA} for A and {oB} for B, find the rate constant.",
    "Find k for a reaction of rate {rate} M/s when [A] = {cA} M and [B] = {cB} M, with order {oA} in A and order {oB} in B.",
]

TEMPLATES["elementary_rate"] = [
    "An elementary step has rate constant {k} and is order {coeff} in reactant A. Find its rate when [A] = {conc} M.",
    "For an elementary reaction that is order {coeff} in A with rate constant {k}, what is the rate at [A] = {conc} M?",
    "A reaction step has rate constant {k} and depends on [A]^{coeff}. Calculate its rate when [A] = {conc} M.",
    "Given an elementary step with k = {k} and order {coeff} in A, find the rate at [A] = {conc} M.",
    "An elementary step of order {coeff} in A has k = {k}. Determine its rate at [A] = {conc} M.",
    "What rate results from an elementary step with rate constant {k}, order {coeff} in A, and [A] = {conc} M?",
    "Calculate the rate of an elementary reaction with coefficient {coeff} in A and k = {k} when [A] = {conc} M.",
    "A single-step reaction has rate constant {k} and is order {coeff} in A. Find the rate at [A] = {conc} M.",
    "Find the rate for an elementary step with k = {k}, order {coeff} in A, and concentration {conc} M.",
    "Given rate constant {k} and order {coeff} in A for an elementary step, what is the rate when [A] = {conc} M?",
]

TEMPLATES["first_order_conc"] = [
    "A first-order reaction starts at [A]0 = {c0} M with rate constant k = {k} per second. What is the concentration of A after {t} s?",
    "Find the concentration remaining after {t} s for a first-order reaction with [A]0 = {c0} M and k = {k} per second.",
    "A first-order reaction begins with {c0} M and has rate constant {k} per second. Calculate [A] at {t} s.",
    "Given initial concentration {c0} M, rate constant {k} per second, and time {t} s, find [A] for a first-order reaction.",
    "Use the first-order integrated rate law to find [A] after {t} s when [A]0 = {c0} M and k = {k} per second.",
    "What is the concentration of A after {t} s if a first-order reaction starts at {c0} M with k = {k} per second?",
    "A first-order reaction has [A]0 = {c0} M and rate constant {k} per second. Determine its concentration after {t} s.",
    "Calculate the remaining concentration at {t} s for a first-order reaction starting at {c0} M with k = {k} per second.",
    "For a first-order reaction with rate constant {k} per second and initial concentration {c0} M, what is [A] at {t} s?",
    "Find [A] after {t} s for a first-order process whose rate constant is {k} per second and whose initial concentration is {c0} M.",
]

TEMPLATES["first_order_time"] = [
    "A first-order reaction has an initial concentration of {c0} M and a rate constant of {k} per second. How long does it take for the concentration to fall to {ct} M?",
    "Find the time needed for a first-order reaction to fall from {c0} M to {ct} M with rate constant {k} per second.",
    "A first-order reaction with k = {k} per second starts at {c0} M. How many seconds until [A] = {ct} M?",
    "Calculate the time for a first-order reaction to drop from {c0} M to {ct} M when k = {k} per second.",
    "Given a first-order reaction with initial concentration {c0} M and rate constant {k} per second, how long until [A] reaches {ct} M?",
    "What time does a first-order reaction need to go from {c0} M to {ct} M at rate constant {k} per second?",
    "For a first-order reaction with [A]0 = {c0} M and [A]t = {ct} M, find the required time when k = {k} per second.",
    "A first-order reaction has k = {k} per second. Determine how much time passes as its concentration falls from {c0} M to {ct} M.",
    "How long must a first-order reaction run to go from {c0} M to {ct} M if its rate constant is {k} per second?",
    "Find t when a first-order reaction with rate constant {k} per second falls from {c0} M to {ct} M.",
]

TEMPLATES["first_order_k"] = [
    "In a first-order reaction the concentration falls from {c0} M to {ct} M over {t} s. Find the rate constant.",
    "Find the rate constant for a first-order reaction whose concentration drops from {c0} M to {ct} M in {t} s.",
    "A first-order reaction changes [A] from {c0} M to {ct} M during {t} s. Calculate k.",
    "What is the first-order rate constant if [A] falls from {c0} M to {ct} M in {t} s?",
    "Use the first-order integrated rate law to find k from [A]0 = {c0} M, [A]t = {ct} M, and t = {t} s.",
    "A first-order reaction starts at {c0} M and reaches {ct} M after {t} s. Determine its rate constant.",
    "Calculate the rate constant for a first-order process that falls from {c0} M to {ct} M over {t} s.",
    "Given initial concentration {c0} M, final concentration {ct} M, and elapsed time {t} s for a first-order reaction, find k.",
    "Find k when a first-order reaction drops from {c0} M to {ct} M in {t} s.",
    "The concentration in a first-order reaction goes from {c0} M to {ct} M over {t} s. What is the rate constant?",
]

TEMPLATES["first_order_half"] = [
    "A reaction is first order with rate constant k = {k} per second. Find its half-life.",
    "Find the half-life of a first-order reaction whose rate constant is {k} per second.",
    "What is the half-life when a first-order reaction has k = {k} per second?",
    "Calculate the half-life for a first-order reaction with rate constant {k} per second.",
    "Given k = {k} per second for a first-order reaction, determine its half-life in seconds.",
    "A first-order reaction has rate constant {k} per second. How long is its half-life?",
    "Determine the half-life of a first-order process with k = {k} per second.",
    "For a first-order reaction with rate constant {k} per second, what is t1/2?",
    "Find the half-life in seconds of a first-order reaction with k = {k} per second.",
    "What half-life does a first-order reaction have if its rate constant is {k} per second?",
]

TEMPLATES["second_order_conc"] = [
    "A second-order reaction begins with [A]0 = {c0} M and has rate constant {k} L/(mol s). Find [A] after {t} s.",
    "Find the concentration remaining after {t} s for a second-order reaction with [A]0 = {c0} M and k = {k} L/(mol s).",
    "A second-order reaction starts at {c0} M with rate constant {k} L/(mol s). Calculate [A] at {t} s.",
    "Given [A]0 = {c0} M, k = {k} L/(mol s), and time {t} s, find the concentration for a second-order reaction.",
    "Use the second-order integrated rate law to find [A] after {t} s for [A]0 = {c0} M and k = {k} L/(mol s).",
    "What is [A] after {t} s if a second-order reaction starts at {c0} M with rate constant {k} L/(mol s)?",
    "A second-order reaction has initial concentration {c0} M and rate constant {k} L/(mol s). Determine its concentration after {t} s.",
    "Calculate the remaining concentration at {t} s for a second-order reaction starting at {c0} M with k = {k} L/(mol s).",
    "For a second-order reaction with k = {k} L/(mol s) and [A]0 = {c0} M, find [A] at {t} s.",
    "Find [A] after {t} s for a second-order process with rate constant {k} L/(mol s) and initial concentration {c0} M.",
]

TEMPLATES["second_order_half"] = [
    "A second-order reaction has initial concentration {c0} M and rate constant {k} L/(mol s). Find its half-life.",
    "Find the half-life of a second-order reaction with [A]0 = {c0} M and k = {k} L/(mol s).",
    "What is the half-life when a second-order reaction starts at {c0} M with rate constant {k} L/(mol s)?",
    "Calculate the half-life for a second-order reaction whose initial concentration is {c0} M and k = {k} L/(mol s).",
    "Given [A]0 = {c0} M and k = {k} L/(mol s) for a second-order reaction, determine its half-life in seconds.",
    "A second-order reaction has rate constant {k} L/(mol s) and starts at {c0} M. How long is its half-life?",
    "Determine the half-life of a second-order process with [A]0 = {c0} M and k = {k} L/(mol s).",
    "For a second-order reaction with [A]0 = {c0} M and rate constant {k} L/(mol s), what is t1/2?",
    "Find the half-life in seconds of a second-order reaction with initial concentration {c0} M and k = {k} L/(mol s).",
    "What half-life does a second-order reaction have if [A]0 = {c0} M and k = {k} L/(mol s)?",
]

TEMPLATES["second_order_k"] = [
    "In a second-order reaction the concentration falls from {c0} M to {ct} M over {t} s. Find the rate constant.",
    "Find the rate constant for a second-order reaction whose concentration drops from {c0} M to {ct} M in {t} s.",
    "A second-order reaction changes [A] from {c0} M to {ct} M during {t} s. Calculate k.",
    "What is the second-order rate constant if [A] falls from {c0} M to {ct} M in {t} s?",
    "Use the second-order integrated rate law to find k from [A]0 = {c0} M, [A]t = {ct} M, and t = {t} s.",
    "A second-order reaction starts at {c0} M and reaches {ct} M after {t} s. Determine its rate constant.",
    "Calculate the rate constant for a second-order process that falls from {c0} M to {ct} M over {t} s.",
    "Given initial concentration {c0} M, final concentration {ct} M, and elapsed time {t} s for a second-order reaction, find k.",
    "Find k when a second-order reaction drops from {c0} M to {ct} M in {t} s.",
    "The concentration in a second-order reaction goes from {c0} M to {ct} M over {t} s. What is the rate constant?",
]

TEMPLATES["zero_order_conc"] = [
    "A zero-order reaction starts with [A]0 = {c0} M and has rate constant {k} M/s. What is [A] after {t} s?",
    "Find the concentration remaining after {t} s for a zero-order reaction with [A]0 = {c0} M and k = {k} M/s.",
    "A zero-order reaction starts at {c0} M with rate constant {k} M/s. Calculate [A] at {t} s.",
    "Given initial concentration {c0} M, rate constant {k} M/s, and time {t} s, find [A] for a zero-order reaction.",
    "Use the zero-order integrated rate law to find [A] after {t} s when [A]0 = {c0} M and k = {k} M/s.",
    "What is [A] after {t} s if a zero-order reaction starts at {c0} M with rate constant {k} M/s?",
    "A zero-order reaction has initial concentration {c0} M and rate constant {k} M/s. Determine its concentration after {t} s.",
    "Calculate the remaining concentration at {t} s for a zero-order reaction starting at {c0} M with k = {k} M/s.",
    "For a zero-order reaction with k = {k} M/s and [A]0 = {c0} M, find [A] at {t} s.",
    "Find [A] after {t} s for a zero-order process with rate constant {k} M/s and initial concentration {c0} M.",
]

TEMPLATES["zero_order_half"] = [
    "A zero-order reaction has initial concentration {c0} M and rate constant {k} M/s. Find its half-life.",
    "Find the half-life of a zero-order reaction with [A]0 = {c0} M and k = {k} M/s.",
    "What is the half-life when a zero-order reaction starts at {c0} M with rate constant {k} M/s?",
    "Calculate the half-life for a zero-order reaction whose initial concentration is {c0} M and k = {k} M/s.",
    "Given [A]0 = {c0} M and k = {k} M/s for a zero-order reaction, determine its half-life in seconds.",
    "A zero-order reaction has rate constant {k} M/s and starts at {c0} M. How long is its half-life?",
    "Determine the half-life of a zero-order process with [A]0 = {c0} M and k = {k} M/s.",
    "For a zero-order reaction with [A]0 = {c0} M and rate constant {k} M/s, what is t1/2?",
    "Find the half-life in seconds of a zero-order reaction with initial concentration {c0} M and k = {k} M/s.",
    "What half-life does a zero-order reaction have if [A]0 = {c0} M and k = {k} M/s?",
]

TEMPLATES["zero_order_k"] = [
    "In a zero-order reaction the concentration falls from {c0} M to {ct} M over {t} s. Find the rate constant.",
    "Find the rate constant for a zero-order reaction whose concentration drops from {c0} M to {ct} M in {t} s.",
    "A zero-order reaction changes [A] from {c0} M to {ct} M during {t} s. Calculate k.",
    "What is the zero-order rate constant if [A] falls from {c0} M to {ct} M in {t} s?",
    "Use the zero-order integrated rate law to find k from [A]0 = {c0} M, [A]t = {ct} M, and t = {t} s.",
    "A zero-order reaction starts at {c0} M and reaches {ct} M after {t} s. Determine its rate constant.",
    "Calculate the rate constant for a zero-order process that falls from {c0} M to {ct} M over {t} s.",
    "Given initial concentration {c0} M, final concentration {ct} M, and elapsed time {t} s for a zero-order reaction, find k.",
    "Find k when a zero-order reaction drops from {c0} M to {ct} M in {t} s.",
    "The concentration in a zero-order reaction goes from {c0} M to {ct} M over {t} s. What is the rate constant?",
]

TEMPLATES["order_from_half_life"] = [
    "Two trials of a reaction start at different concentrations. When the initial concentration is {c1} M the half-life is {t1} s; when it is {c2} M the half-life is {t2} s. Find the reaction order.",
    "Find the reaction order when a half-life changes from {t1} s at {c1} M to {t2} s at {c2} M.",
    "A reaction has a half-life of {t1} s at initial concentration {c1} M and {t2} s at {c2} M. Determine its order.",
    "Given two trials with [A]0 = {c1} M giving t1/2 = {t1} s and [A]0 = {c2} M giving t1/2 = {t2} s, calculate the order.",
    "What reaction order is consistent with half-lives of {t1} s at {c1} M and {t2} s at {c2} M?",
    "The half-life is {t1} s when the concentration is {c1} M and {t2} s when the concentration is {c2} M. Find the order of reaction.",
    "Calculate the reaction order from half-life {t1} s at concentration {c1} M and half-life {t2} s at concentration {c2} M.",
    "For a reaction with half-life {t1} s at {c1} M and {t2} s at {c2} M, determine the order.",
    "Determine the order of a reaction whose half-life is {t1} s at {c1} M and {t2} s at {c2} M.",
    "What order follows from initial concentration {c1} M having half-life {t1} s and initial concentration {c2} M having half-life {t2} s?",
]

TEMPLATES["arrhenius_ea"] = [
    "The rate constant of a reaction is {k1} per second at {T1} K and {k2} per second at {T2} K. Find the activation energy in kJ/mol.",
    "Find the activation energy when k changes from {k1} per second at {T1} K to {k2} per second at {T2} K.",
    "A reaction has rate constant {k1} per second at {T1} K and {k2} per second at {T2} K. Calculate Ea in kJ/mol.",
    "Use the two-point Arrhenius equation to find the activation energy from k1 = {k1} per second at {T1} K and k2 = {k2} per second at {T2} K.",
    "Given rate constants {k1} per second at {T1} K and {k2} per second at {T2} K, determine the activation energy in kJ/mol.",
    "What activation energy gives a rate constant of {k1} per second at {T1} K and {k2} per second at {T2} K?",
    "Calculate the activation energy in kJ/mol for a reaction whose rate constant is {k1} per second at {T1} K and {k2} per second at {T2} K.",
    "The rate constant rises from {k1} per second at {T1} K to {k2} per second at {T2} K. Find the activation energy.",
    "Determine Ea in kJ/mol from rate constants {k1} per second at {T1} K and {k2} per second at {T2} K.",
    "At {T1} K the rate constant is {k1} per second, and at {T2} K it is {k2} per second. Find the activation energy in kJ/mol.",
]

TEMPLATES["arrhenius_k2"] = [
    "A reaction has rate constant {k1} per second at {T1} K and an activation energy of {ea} kJ/mol. Find the rate constant at {T2} K.",
    "Find the new rate constant at {T2} K when a reaction has k = {k1} per second at {T1} K and Ea = {ea} kJ/mol.",
    "A reaction with k = {k1} per second at {T1} K has activation energy {ea} kJ/mol. Calculate k at {T2} K.",
    "Given k1 = {k1} per second at {T1} K and activation energy {ea} kJ/mol, find the rate constant at {T2} K.",
    "Use the Arrhenius equation to find k at {T2} K from k1 = {k1} per second at {T1} K and Ea = {ea} kJ/mol.",
    "What rate constant does a reaction have at {T2} K if its rate constant at {T1} K is {k1} per second and Ea = {ea} kJ/mol?",
    "Calculate the rate constant at {T2} K for a reaction with activation energy {ea} kJ/mol and k = {k1} per second at {T1} K.",
    "The rate constant at {T1} K is {k1} per second and Ea is {ea} kJ/mol. Determine k at {T2} K.",
    "Determine the rate constant at {T2} K from k1 = {k1} per second at {T1} K and Ea = {ea} kJ/mol.",
    "At {T1} K a reaction has k = {k1} per second and Ea = {ea} kJ/mol. Find its rate constant at {T2} K.",
]

TEMPLATES["arrhenius_k"] = [
    "A reaction has Arrhenius pre-exponential factor {A} per second and activation energy {ea} kJ/mol. Find the rate constant at {T} K.",
    "Find the rate constant at {T} K for a reaction with A = {A} per second and Ea = {ea} kJ/mol.",
    "Calculate k at {T} K when the pre-exponential factor is {A} per second and the activation energy is {ea} kJ/mol.",
    "Given A = {A} per second and Ea = {ea} kJ/mol, determine the rate constant at {T} K.",
    "Use the Arrhenius equation k = A e^(-Ea/RT) to find k at {T} K for A = {A} per second and Ea = {ea} kJ/mol.",
    "What rate constant results at {T} K from A = {A} per second and Ea = {ea} kJ/mol?",
    "A reaction has A = {A} per second and Ea = {ea} kJ/mol. Calculate its rate constant at {T} K.",
    "Find k at {T} K for a reaction whose pre-exponential factor is {A} per second and whose activation energy is {ea} kJ/mol.",
    "Determine the rate constant at {T} K from A = {A} per second and Ea = {ea} kJ/mol.",
    "At {T} K, what is the rate constant for a reaction with A = {A} per second and Ea = {ea} kJ/mol?",
]

TEMPLATES["arrhenius_fraction"] = [
    "For a reaction with activation energy {ea} kJ/mol at {T} K, what fraction of collisions has enough energy to react?",
    "Find the fraction of collisions with sufficient energy when Ea = {ea} kJ/mol and T = {T} K.",
    "Calculate the fraction e^(-Ea/RT) for an activation energy of {ea} kJ/mol at {T} K.",
    "What fraction of collisions exceeds the activation energy {ea} kJ/mol at {T} K?",
    "Given Ea = {ea} kJ/mol and T = {T} K, determine the fraction of collisions with enough energy to react.",
    "A reaction has activation energy {ea} kJ/mol at {T} K. Find the fraction of collisions that have sufficient energy.",
    "Determine the energy-sufficient collision fraction for Ea = {ea} kJ/mol at {T} K.",
    "Calculate the fraction of collisions able to react when the activation energy is {ea} kJ/mol at {T} K.",
    "At {T} K, what fraction of collisions has energy at least {ea} kJ/mol?",
    "Find e^(-Ea/RT) for Ea = {ea} kJ/mol and T = {T} K.",
]

TEMPLATES["ea_from_slope"] = [
    "An Arrhenius plot of ln k against 1/T has a slope of {slope} K. Find the activation energy in kJ/mol.",
    "Find the activation energy when the slope of ln k versus 1/T is {slope} K.",
    "A plot of ln k against 1/T gives a slope of {slope} K. Calculate Ea in kJ/mol.",
    "The slope of an Arrhenius plot is {slope} K. Determine the activation energy in kJ/mol.",
    "Given a slope of {slope} K for ln k vs 1/T, find the activation energy.",
    "What activation energy corresponds to an Arrhenius slope of {slope} K?",
    "Calculate Ea in kJ/mol from an Arrhenius plot slope of {slope} K.",
    "An Arrhenius plot has slope {slope} K. Find Ea.",
    "Determine the activation energy in kJ/mol if the slope of ln k against 1/T is {slope} K.",
    "The slope of ln k versus 1/T is {slope} K. What is the activation energy in kJ/mol?",
]

TEMPLATES["profile_enthalpy"] = [
    "A reaction energy profile has a forward activation energy of {ea_fwd} kJ/mol and a reverse activation energy of {ea_rev} kJ/mol. Find the enthalpy change of the reaction in kJ/mol.",
    "Find the enthalpy change when the forward activation energy is {ea_fwd} kJ/mol and the reverse activation energy is {ea_rev} kJ/mol.",
    "A energy profile shows Ea(forward) = {ea_fwd} kJ/mol and Ea(reverse) = {ea_rev} kJ/mol. Calculate the enthalpy change.",
    "Given forward activation energy {ea_fwd} kJ/mol and reverse activation energy {ea_rev} kJ/mol, determine the reaction enthalpy.",
    "What is the reaction enthalpy if the forward and reverse activation energies are {ea_fwd} kJ/mol and {ea_rev} kJ/mol?",
    "Calculate ΔH in kJ/mol for a reaction whose forward activation energy is {ea_fwd} kJ/mol and reverse activation energy is {ea_rev} kJ/mol.",
    "A reaction profile gives a forward barrier of {ea_fwd} kJ/mol and a reverse barrier of {ea_rev} kJ/mol. Find the enthalpy change.",
    "Determine the enthalpy change from a forward activation energy of {ea_fwd} kJ/mol and a reverse activation energy of {ea_rev} kJ/mol.",
    "With forward Ea = {ea_fwd} kJ/mol and reverse Ea = {ea_rev} kJ/mol, find ΔH in kJ/mol.",
    "Find the enthalpy change of a reaction whose forward activation energy is {ea_fwd} kJ/mol and reverse activation energy is {ea_rev} kJ/mol.",
]

TEMPLATES["second_order_time"] = [
    "In a second-order reaction the concentration falls from {c0} M to {ct} M with rate constant {k} L/(mol s). How long does this take?",
    "Find the time for a second-order reaction to fall from {c0} M to {ct} M when k = {k} L/(mol s).",
    "A second-order reaction with rate constant {k} L/(mol s) drops from {c0} M to {ct} M. How long does it take?",
    "Calculate the time required for a second-order reaction with [A]0 = {c0} M and [A]t = {ct} M when k = {k} L/(mol s).",
    "Given a second-order reaction starting at {c0} M and ending at {ct} M with k = {k} L/(mol s), how much time passes?",
    "What time does a second-order reaction need to go from {c0} M to {ct} M at rate constant {k} L/(mol s)?",
    "Use the second-order integrated rate law to find the time for [A] to fall from {c0} M to {ct} M with k = {k} L/(mol s).",
    "A second-order reaction has [A]0 = {c0} M and k = {k} L/(mol s). How long until [A] = {ct} M?",
    "Determine the time needed for a second-order reaction to decrease from {c0} M to {ct} M when k = {k} L/(mol s).",
    "How many seconds does a second-order reaction with k = {k} L/(mol s) take to fall from {c0} M to {ct} M?",
]

TEMPLATES["zero_order_time"] = [
    "A zero-order reaction falls in concentration from {c0} M to {ct} M with rate constant {k} M/s. How long does this take?",
    "Find the time for a zero-order reaction to fall from {c0} M to {ct} M when k = {k} M/s.",
    "A zero-order reaction with rate constant {k} M/s drops from {c0} M to {ct} M. How long does it take?",
    "Calculate the time required for a zero-order reaction with [A]0 = {c0} M and [A]t = {ct} M when k = {k} M/s.",
    "Given a zero-order reaction starting at {c0} M and ending at {ct} M with k = {k} M/s, how much time passes?",
    "What time does a zero-order reaction need to go from {c0} M to {ct} M at rate constant {k} M/s?",
    "Use the zero-order integrated rate law to find the time for [A] to fall from {c0} M to {ct} M with k = {k} M/s.",
    "A zero-order reaction has [A]0 = {c0} M and k = {k} M/s. How long until [A] = {ct} M?",
    "Determine the time needed for a zero-order reaction to decrease from {c0} M to {ct} M when k = {k} M/s.",
    "How many seconds does a zero-order reaction with k = {k} M/s take to fall from {c0} M to {ct} M?",
]

TEMPLATES["avg_atomic_mass"] = [
    "An element has two isotopes: one with mass {mass1} amu and percent abundance {abundance1}, and another with mass {mass2} amu and percent abundance {abundance2}. Find its average atomic mass in amu.",
    "Find the average atomic mass of an element with isotopes of mass {mass1} amu ({abundance1}%) and {mass2} amu ({abundance2}%).",
    "Using isotope masses {mass1} amu and {mass2} amu with percent abundances {abundance1} and {abundance2}, calculate the average atomic mass.",
    "A sample has isotopes at {mass1} amu with abundance {abundance1} and {mass2} amu with abundance {abundance2}. What is the average atomic mass?",
    "Calculate the average atomic mass from isotope masses {mass1} amu and {mass2} amu whose percent abundances are {abundance1} and {abundance2}.",
    "Two isotopes of mass {mass1} amu and {mass2} amu occur at {abundance1}% and {abundance2}%. Determine the element's average atomic mass.",
    "What average atomic mass results from isotopes {mass1} amu at {abundance1}% abundance and {mass2} amu at {abundance2}%?",
    "Given isotope masses {mass1} amu and {mass2} amu and percent abundances {abundance1} and {abundance2}, find the average atomic mass.",
]

TEMPLATES["effective_nuclear_charge"] = [
    "An electron in an atom with atomic number {Z} experiences shielding from core electrons equal to {shielding}. Estimate the effective nuclear charge.",
    "Find the effective nuclear charge for an atom with Z = {Z} and shielding constant {shielding}.",
    "An atom has atomic number {Z} and core shielding {shielding}. Calculate Z_eff.",
    "Calculate the effective nuclear charge when the nuclear charge is {Z} and the shielding is {shielding}.",
    "Given Z = {Z} and shielding {shielding}, what is the effective nuclear charge?",
    "What effective nuclear charge does an electron see when Z is {Z} and shielding equals {shielding}?",
    "Determine the effective nuclear charge for nuclear charge {Z} with shielding {shielding}.",
    "For atomic number {Z} and shielding {shielding}, find the effective nuclear charge.",
]

TEMPLATES["formal_charge"] = [
    "A Lewis structure gives an atom {valence} valence electrons, {nonbonding} nonbonding electrons, and {bonds} bonds. Calculate the formal charge on that atom.",
    "Find the formal charge for an atom with {valence} valence electrons, {nonbonding} nonbonding electrons, and {bonds} bonds.",
    "An atom in a Lewis structure has {bonds} bonds, {nonbonding} nonbonding electrons, and {valence} valence electrons. What is its formal charge?",
    "Calculate the formal charge when valence electrons are {valence}, nonbonding electrons are {nonbonding}, and bonds are {bonds}.",
    "Given {valence} valence electrons, {nonbonding} nonbonding electrons, and {bonds} bonds, determine the formal charge.",
    "What formal charge does an atom carry with {valence} valence electrons, {bonds} bonds, and {nonbonding} nonbonding electrons?",
    "Determine the formal charge for {valence} valence electrons, {nonbonding} nonbonding electrons, and {bonds} bonds.",
    "For an atom with valence {valence}, nonbonding {nonbonding}, and bonds {bonds}, find the formal charge.",
]

TEMPLATES["bond_order"] = [
    "A molecular orbital diagram places {bonding} electrons in bonding orbitals and {antibonding} in antibonding orbitals. Find the bond order.",
    "Find the bond order when bonding electrons number {bonding} and antibonding electrons number {antibonding}.",
    "An MO diagram has {bonding} bonding electrons and {antibonding} antibonding electrons. Calculate the bond order.",
    "Calculate bond order from {bonding} bonding electrons and {antibonding} antibonding electrons.",
    "Given {bonding} bonding electrons and {antibonding} antibonding electrons, what is the bond order?",
    "What bond order results from {bonding} bonding and {antibonding} antibonding electrons?",
    "Determine the bond order for {bonding} bonding electrons and {antibonding} antibonding electrons.",
    "With {bonding} bonding electrons and {antibonding} antibonding electrons, find the bond order.",
]

TEMPLATES["unit_cell_density"] = [
    "A cubic unit cell contains {Z} atoms, the element has molar mass {molar_mass} g/mol, and the cell edge is {edge_pm} pm. Calculate the density in g/cm^3.",
    "Find the density of a cubic cell with {Z} atoms of molar mass {molar_mass} g/mol and edge length {edge_pm} pm.",
    "A cubic unit cell has {Z} atoms, edge {edge_pm} pm, and molar mass {molar_mass} g/mol. What is its density?",
    "Calculate the density when a cubic cell has {Z} atoms of molar mass {molar_mass} g/mol and edge length {edge_pm} pm.",
    "Given {Z} atoms per cubic unit cell, molar mass {molar_mass} g/mol, and edge {edge_pm} pm, find the density.",
    "What density does a cubic cell have with edge {edge_pm} pm, {Z} atoms per cell, and molar mass {molar_mass} g/mol?",
    "Determine the density of a cubic unit cell with {Z} atoms, molar mass {molar_mass} g/mol, and edge {edge_pm} pm.",
    "For a cubic unit cell of edge {edge_pm} pm containing {Z} atoms of molar mass {molar_mass} g/mol, find the density.",
]

TEMPLATES["graham_effusion"] = [
    "Two gases have molar masses {m1} g/mol and {m2} g/mol. Find the ratio of the effusion rate of the first gas to that of the second gas.",
    "Find the effusion rate ratio when the molar masses are {m1} g/mol and {m2} g/mol.",
    "Gas A has molar mass {m1} g/mol and gas B has molar mass {m2} g/mol. Calculate the ratio of their effusion rates.",
    "Calculate the ratio of effusion rates for gases with molar masses {m1} g/mol and {m2} g/mol.",
    "Given molar masses {m1} g/mol and {m2} g/mol, determine the effusion ratio.",
    "What is the ratio of effusion rates between gases of molar mass {m1} g/mol and {m2} g/mol?",
    "Determine the effusion rate ratio for two gases with molar masses {m1} g/mol and {m2} g/mol.",
    "For gases with molar masses {m1} g/mol and {m2} g/mol, find the ratio of their effusion rates.",
]

TEMPLATES["van_der_waals"] = [
    "A gas sample of {n} mol occupies {V} L at {T} K. Its van der Waals constants are a = {a} L^2 atm/mol^2 and b = {b} L/mol. Find the pressure in atm.",
    "Find the pressure of {n} mol of gas in {V} L at {T} K with a = {a} L^2 atm/mol^2 and b = {b} L/mol.",
    "Use the van der Waals equation to find the pressure for {n} mol, volume {V} L, temperature {T} K, a = {a}, and b = {b}.",
    "Calculate the pressure when {n} mol occupies {V} L at {T} K with constants a = {a} and b = {b}.",
    "Given {n} mol, {V} L, {T} K, a = {a} L^2 atm/mol^2, and b = {b} L/mol, determine the pressure.",
    "What pressure does the van der Waals equation give for {n} mol in {V} L at {T} K with a = {a} and b = {b}?",
    "Determine the pressure of {n} mol at {T} K in {V} L using a = {a} and b = {b}.",
    "For {n} mol in {V} L at {T} K with van der Waals constants {a} and {b}, find the pressure.",
]

TEMPLATES["heating_curve_energy"] = [
    "A {m} g sample with specific heat {c} J/(g C) is warmed by {dT} C and then changes phase with latent heat {L} J/g. Find the total energy required in J.",
    "Find the total energy to warm {m} g of a sample with specific heat {c} by {dT} C and then change its phase with latent heat {L} J/g.",
    "A {m} g sample is heated by {dT} C with specific heat {c} J/(g C) and melts with latent heat {L} J/g. Calculate the energy in J.",
    "Calculate the energy needed to warm {m} g of a substance with c = {c} J/(g C) through {dT} C and change its phase with L = {L} J/g.",
    "Given mass {m} g, specific heat {c} J/(g C), temperature change {dT} C, and latent heat {L} J/g, find the total energy.",
    "What energy is required to warm {m} g of material with specific heat {c} by {dT} C and then apply latent heat {L} J/g?",
    "Determine the total energy for {m} g, c = {c} J/(g C), dT = {dT} C, and L = {L} J/g.",
    "For a {m} g sample with c = {c}, temperature change {dT} C, and latent heat {L} J/g, find the total energy in J.",
]

TEMPLATES["titration_volume"] = [
    "A {v_acid} mL sample of acid at {c_acid} M is titrated with {c_base} M base. The reaction requires {ratio} mol of base per mol of acid. Find the volume of base needed in mL.",
    "Find the volume of {c_base} M base needed to titrate {v_acid} mL of {c_acid} M acid when the base-to-acid mole ratio is {ratio}.",
    "A titration uses {v_acid} mL of {c_acid} M acid and {c_base} M base with a stoichiometric ratio of {ratio} base per acid. Calculate the base volume.",
    "Calculate the volume of {c_base} M base needed for {v_acid} mL of {c_acid} M acid if the mole ratio is {ratio}.",
    "Given {v_acid} mL of acid at {c_acid} M, base at {c_base} M, and ratio {ratio}, find the base volume in mL.",
    "What volume of {c_base} M base reacts with {v_acid} mL of {c_acid} M acid at a base-to-acid ratio of {ratio}?",
    "Determine the volume of base at {c_base} M required to titrate {v_acid} mL of {c_acid} M acid with ratio {ratio}.",
    "For {v_acid} mL of {c_acid} M acid titrated by {c_base} M base at ratio {ratio}, find the base volume.",
]

TEMPLATES["electrons_transferred"] = [
    "In a redox reaction an element changes oxidation state from {initial_ox} to {final_ox} in a species containing {atoms} atoms of that element. How many electrons are transferred in total?",
    "Find the number of electrons transferred when oxidation state changes from {initial_ox} to {final_ox} for {atoms} atoms.",
    "An element goes from oxidation state {initial_ox} to {final_ox} with {atoms} atoms reacting. Calculate the total electrons transferred.",
    "Calculate the electrons transferred when {atoms} atoms change oxidation state from {initial_ox} to {final_ox}.",
    "Given an oxidation state change from {initial_ox} to {final_ox} for {atoms} atoms, determine the electrons transferred.",
    "What number of electrons is transferred when {atoms} atoms change from oxidation state {initial_ox} to {final_ox}?",
    "Determine the electrons transferred for {atoms} atoms going from oxidation state {initial_ox} to {final_ox}.",
    "For {atoms} atoms changing from {initial_ox} to {final_ox}, find the total electrons transferred.",
]

TEMPLATES["hess_law"] = [
    "A reaction is the sum of two steps. Step 1 has enthalpy change {dh1} kJ/mol and is multiplied by {factor1}; step 2 has enthalpy change {dh2} kJ/mol and is multiplied by {factor2}. Find the overall enthalpy change in kJ/mol.",
    "Find the overall enthalpy change when step 1 ({dh1} kJ/mol) is multiplied by {factor1} and step 2 ({dh2} kJ/mol) is multiplied by {factor2}.",
    "Two reaction steps have enthalpies {dh1} kJ/mol and {dh2} kJ/mol, multiplied by {factor1} and {factor2} respectively. Apply Hess's law to find the overall enthalpy.",
    "Use Hess's law with {factor1} times {dh1} kJ/mol plus {factor2} times {dh2} kJ/mol to find the total enthalpy change.",
    "Given step enthalpies {dh1} kJ/mol and {dh2} kJ/mol with factors {factor1} and {factor2}, determine the overall enthalpy change.",
    "What overall enthalpy results from {factor1} times {dh1} kJ/mol and {factor2} times {dh2} kJ/mol?",
    "Determine the overall enthalpy change for steps {dh1} kJ/mol (factor {factor1}) and {dh2} kJ/mol (factor {factor2}).",
    "For two steps of {dh1} kJ/mol scaled by {factor1} and {dh2} kJ/mol scaled by {factor2}, find the overall enthalpy.",
]

TEMPLATES["bond_enthalpy"] = [
    "Bond breaking in a reaction requires {bonds_broken} kJ/mol and bond formation releases {bonds_formed} kJ/mol. Find the enthalpy change in kJ/mol.",
    "Find the enthalpy change when bonds broken total {bonds_broken} kJ/mol and bonds formed total {bonds_formed} kJ/mol.",
    "A reaction breaks bonds requiring {bonds_broken} kJ/mol and forms bonds releasing {bonds_formed} kJ/mol. Calculate the enthalpy change.",
    "Calculate the enthalpy change from bond energies: broken {bonds_broken} kJ/mol, formed {bonds_formed} kJ/mol.",
    "Given broken bond energy {bonds_broken} kJ/mol and formed bond energy {bonds_formed} kJ/mol, determine the enthalpy change.",
    "What enthalpy change results from breaking {bonds_broken} kJ/mol of bonds and forming {bonds_formed} kJ/mol?",
    "Determine the reaction enthalpy for bonds broken {bonds_broken} kJ/mol and bonds formed {bonds_formed} kJ/mol.",
    "For bond breaking {bonds_broken} kJ/mol and bond formation {bonds_formed} kJ/mol, find the enthalpy change.",
]

TEMPLATES["reaction_enthalpy_formation"] = [
    "The sum of the standard enthalpies of formation of the products is {products_sum} kJ/mol and the sum for the reactants is {reactants_sum} kJ/mol. Find the reaction enthalpy in kJ/mol.",
    "Find the reaction enthalpy when the sum of product formation enthalpies is {products_sum} kJ/mol and reactant sum is {reactants_sum} kJ/mol.",
    "A reaction has product formation-enthalpy sum {products_sum} kJ/mol and reactant sum {reactants_sum} kJ/mol. Calculate the enthalpy change.",
    "Calculate the reaction enthalpy from formation-enthalpy sums {products_sum} kJ/mol for products and {reactants_sum} kJ/mol for reactants.",
    "Given product sum {products_sum} kJ/mol and reactant sum {reactants_sum} kJ/mol, determine the reaction enthalpy.",
    "What reaction enthalpy results when product formation sums to {products_sum} kJ/mol and reactants sum to {reactants_sum} kJ/mol?",
    "Determine the enthalpy change for product formation sum {products_sum} kJ/mol minus reactant sum {reactants_sum} kJ/mol.",
    "For formation-enthalpy sums {products_sum} kJ/mol and {reactants_sum} kJ/mol, find the reaction enthalpy.",
]

TEMPLATES["reaction_quotient"] = [
    "For a reaction the product concentration is {products} M and the reactant concentration is {reactants} M. The product coefficient is {coeff_p} and the reactant coefficient is {coeff_r}. Calculate the reaction quotient Q.",
    "Find the reaction quotient when products are {products} M, reactants are {reactants} M, and the coefficients are {coeff_p} and {coeff_r}.",
    "Calculate Q for a reaction with product concentration {products} M raised to {coeff_p} and reactant concentration {reactants} M raised to {coeff_r}.",
    "Given product concentration {products} M, reactant concentration {reactants} M, product coefficient {coeff_p}, and reactant coefficient {coeff_r}, find Q.",
    "What is the reaction quotient Q when [products] = {products} M with coefficient {coeff_p} and [reactants] = {reactants} M with coefficient {coeff_r}?",
    "Determine the reaction quotient for products at {products} M (coefficient {coeff_p}) and reactants at {reactants} M (coefficient {coeff_r}).",
    "For [products] = {products} M, [reactants] = {reactants} M, and coefficients {coeff_p} and {coeff_r}, calculate Q.",
    "Calculate the reaction quotient from {products} M product (power {coeff_p}) and {reactants} M reactant (power {coeff_r}).",
]

TEMPLATES["kp_from_pressures"] = [
    "A vessel starts with a reactant pressure of {initial} atm. At equilibrium the product pressure is {product} atm and the reaction makes {coefficient} mol of product per mol of reactant. Find Kp.",
    "Find Kp when the initial reactant pressure is {initial} atm, the equilibrium product pressure is {product} atm, and the coefficient is {coefficient}.",
    "A reaction starts at a reactant pressure of {initial} atm and reaches {product} atm of product, with {coefficient} product units per reactant unit. Calculate Kp.",
    "Calculate Kp from initial pressure {initial} atm, equilibrium product pressure {product} atm, and stoichiometric coefficient {coefficient}.",
    "Given initial pressure {initial} atm, product pressure {product} atm, and coefficient {coefficient}, determine Kp.",
    "What Kp results from an initial reactant pressure {initial} atm and equilibrium product pressure {product} atm with coefficient {coefficient}?",
    "Determine Kp for initial pressure {initial} atm, equilibrium product pressure {product} atm, and coefficient {coefficient}.",
    "For initial pressure {initial} atm and product pressure {product} atm with coefficient {coefficient}, find Kp.",
]

TEMPLATES["weak_acid_ph"] = [
    "A weak acid solution has concentration {c0} M and acid dissociation constant Ka = {ka}. Use the small-x approximation to find its pH.",
    "Find the pH of a {c0} M weak acid with Ka = {ka}, using the small-x approximation.",
    "A weak acid at {c0} M has Ka {ka}. Calculate the pH by the small-x approximation.",
    "Calculate the pH for a weak acid solution of concentration {c0} M and Ka = {ka}.",
    "Given a weak acid concentration {c0} M and Ka = {ka}, use the small-x approximation to determine pH.",
    "What pH does a {c0} M weak acid with Ka = {ka} have under the small-x approximation?",
    "Determine the pH of a weak acid solution at {c0} M with Ka {ka} using the square-root approximation.",
    "For a weak acid of concentration {c0} M and Ka {ka}, find the pH.",
]

TEMPLATES["weak_base_ph"] = [
    "A weak base solution has concentration {c0} M and base dissociation constant Kb = {kb}. Use the small-x approximation to find its pH.",
    "Find the pH of a {c0} M weak base with Kb = {kb}, using the small-x approximation.",
    "A weak base at {c0} M has Kb {kb}. Calculate the pH by the small-x approximation.",
    "Calculate the pH for a weak base solution of concentration {c0} M and Kb = {kb}.",
    "Given a weak base concentration {c0} M and Kb = {kb}, use the small-x approximation to determine pH.",
    "What pH does a {c0} M weak base with Kb = {kb} have under the small-x approximation?",
    "Determine the pH of a weak base solution at {c0} M with Kb {kb} using the square-root approximation.",
    "For a weak base of concentration {c0} M and Kb {kb}, find the pH.",
]

TEMPLATES["pka_pkb"] = [
    "The conjugate acid of a base has pKa = {pka}. Find the pKb of the base at 25 C.",
    "Find pKb when the conjugate acid has pKa = {pka}.",
    "A conjugate acid has pKa {pka}. Calculate the corresponding pKb.",
    "Calculate pKb from pKa = {pka} at 25 C.",
    "Given pKa = {pka}, determine pKb.",
    "What pKb corresponds to a conjugate acid with pKa {pka}?",
    "Determine the base's pKb if its conjugate acid has pKa {pka}.",
    "For a conjugate acid with pKa {pka}, find the base's pKb.",
]

TEMPLATES["entropy_reaction"] = [
    "The sum of the standard molar entropies of the products is {products_sum} J/(mol K) and the sum for the reactants is {reactants_sum} J/(mol K). Find the standard entropy change of the reaction.",
    "Find the entropy change when product entropy sums to {products_sum} J/(mol K) and reactant entropy sums to {reactants_sum} J/(mol K).",
    "A reaction has total product entropy {products_sum} J/(mol K) and total reactant entropy {reactants_sum} J/(mol K). Calculate the standard entropy change.",
    "Calculate the entropy change from products_sum {products_sum} J/(mol K) and reactants_sum {reactants_sum} J/(mol K).",
    "Given product entropy sum {products_sum} J/(mol K) and reactant sum {reactants_sum} J/(mol K), determine the reaction entropy.",
    "What entropy change results from product entropies summing to {products_sum} J/(mol K) and reactants to {reactants_sum} J/(mol K)?",
    "Determine the standard entropy change for product sum {products_sum} J/(mol K) and reactant sum {reactants_sum} J/(mol K).",
    "For product entropy sum {products_sum} J/(mol K) and reactant sum {reactants_sum} J/(mol K), find the entropy change.",
]

TEMPLATES["gibbs_from_k"] = [
    "An equilibrium has equilibrium constant {K} at {T} K. Find the standard Gibbs free energy change in kJ/mol.",
    "Find the standard Gibbs free energy change when K = {K} at {T} K.",
    "At {T} K an equilibrium constant is {K}. Calculate the standard Gibbs free energy change.",
    "Calculate the standard Gibbs free energy change from K = {K} and T = {T} K.",
    "Given equilibrium constant {K} at temperature {T} K, determine the standard Gibbs free energy change in kJ/mol.",
    "What standard Gibbs free energy change corresponds to K = {K} at {T} K?",
    "Determine the standard Gibbs free energy change for equilibrium constant {K} at {T} K.",
    "For K = {K} at {T} K, find the standard Gibbs free energy change.",
]

TEMPLATES["k_from_gibbs"] = [
    "A reaction has standard Gibbs free energy change {dg} kJ/mol at {T} K. Find its equilibrium constant.",
    "Find the equilibrium constant when the standard Gibbs free energy change is {dg} kJ/mol at {T} K.",
    "A reaction with dG = {dg} kJ/mol occurs at {T} K. Calculate its equilibrium constant.",
    "Calculate the equilibrium constant from a standard Gibbs free energy change of {dg} kJ/mol at {T} K.",
    "Given standard Gibbs free energy change {dg} kJ/mol and temperature {T} K, determine the equilibrium constant.",
    "What equilibrium constant corresponds to dG = {dg} kJ/mol at {T} K?",
    "Determine the equilibrium constant for a reaction with standard Gibbs free energy change {dg} kJ/mol at {T} K.",
    "For a standard Gibbs free energy change of {dg} kJ/mol at {T} K, find the equilibrium constant.",
]

TEMPLATES["nernst"] = [
    "A cell has standard potential {e0} V, transfers {n} electrons, and has reaction quotient Q = {Q}. Find the cell potential at 298 K.",
    "Find the cell potential when E0 = {e0} V, n = {n}, and Q = {Q}.",
    "A voltaic cell has E0 = {e0} V, {n} electrons transferred, and Q = {Q}. Calculate the nonstandard cell potential.",
    "Calculate the cell potential using the Nernst equation with E0 = {e0} V, n = {n}, and Q = {Q}.",
    "Given E0 = {e0} V, n = {n}, and Q = {Q}, determine the cell potential at 298 K.",
    "What cell potential does the Nernst equation give for E0 = {e0} V, n = {n}, and Q = {Q}?",
    "Determine the cell potential for standard potential {e0} V, {n} electrons, and Q = {Q}.",
    "For E0 = {e0} V, n = {n}, and Q = {Q}, find the cell potential at 298 K.",
]

TEMPLATES["gibbs_cell"] = [
    "A voltaic cell transfers {n} electrons and has cell potential {E} V. Find the standard Gibbs free energy change in kJ/mol.",
    "Find the standard Gibbs free energy change for a cell with {n} electrons and E = {E} V.",
    "A cell has n = {n} and cell potential {E} V. Calculate the standard Gibbs free energy change.",
    "Calculate the standard Gibbs free energy change using {n} electrons and cell potential {E} V.",
    "Given {n} electrons transferred and cell potential {E} V, determine the standard Gibbs free energy change.",
    "What standard Gibbs free energy change results from {n} electrons and a cell potential of {E} V?",
    "Determine the standard Gibbs free energy change for {n} electrons and E = {E} V.",
    "For a cell transferring {n} electrons with potential {E} V, find the standard Gibbs free energy change.",
]

TEMPLATES["electrolysis_time"] = [
    "Electrolysis deposits {mass} g of a metal with molar mass {molar_mass} g/mol and {electrons} electrons per ion at a current of {current} A. How many seconds does this take?",
    "Find the time in seconds to deposit {mass} g of a metal of molar mass {molar_mass} g/mol with {electrons} electrons per ion at {current} A.",
    "A current of {current} A deposits {mass} g of a metal with molar mass {molar_mass} g/mol and {electrons} electrons per ion. Calculate the time.",
    "Calculate the electrolysis time for {mass} g, molar mass {molar_mass} g/mol, {electrons} electrons per ion, and current {current} A.",
    "Given mass {mass} g, molar mass {molar_mass} g/mol, {electrons} electrons per ion, and current {current} A, determine the time.",
    "What time is needed at {current} A to deposit {mass} g of a metal with molar mass {molar_mass} g/mol and {electrons} electrons per ion?",
    "Determine the seconds required for {current} A to deposit {mass} g of metal with {electrons} electrons per ion and molar mass {molar_mass} g/mol.",
    "For {mass} g, {molar_mass} g/mol, {electrons} electrons per ion, and {current} A, find the electrolysis time.",
]
