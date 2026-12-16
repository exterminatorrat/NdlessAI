#include <stdio.h>
#include <string.h>

#include "solvers.h"

static int total = 0;
static int failures = 0;

static void check(const char *name, const char *const *args, int nargs,
                  const char *want)
{
	char out[160];
	int rc = solvers_solve(name, args, nargs, out, sizeof(out));

	total++;
	if (rc != 0 || strcmp(out, want) != 0) {
		printf("FAIL %s rc=%d got='%s' want='%s'\n", name, rc, out, want);
		failures++;
	}
}

static void check_rc(const char *name, const char *const *args, int nargs,
                     int want)
{
	char out[160];
	int rc = solvers_solve(name, args, nargs, out, sizeof(out));

	total++;
	if (rc != want) {
		printf("FAIL %s rc=%d want_rc=%d\n", name, rc, want);
		failures++;
	}
}

int main(void)
{
	const char *a1[] = { "63", "80", "66", "20" };
	const char *a2[] = { "20", "8" };
	const char *a3[] = { "5", "6", "1" };
	const char *a4[] = { "6", "0" };
	const char *a5[] = { "2", "56", "600" };
	const char *a6[] = { "2", "16" };
	const char *a7[] = { "2", "2", "300", "0.034", "0.0428" };
	const char *a8[] = { "100", "4.18", "10", "334" };
	const char *a9[] = { "0.1", "10", "1", "3" };
	const char *a10[] = { "0", "4", "1" };
	const char *a11[] = { "400", "1", "-100", "1" };
	const char *a12[] = { "1200", "800" };
	const char *a13[] = { "600", "0" };
	const char *a14[] = { "0.5", "0.1", "2", "3" };
	const char *a15[] = { "3", "0.5", "2" };
	const char *a16[] = { "0.5", "0.002" };
	const char *a17[] = { "0.5", "0.002" };
	const char *a18[] = { "4.76" };
	const char *a19[] = { "500", "250" };
	const char *a20[] = { "400", "0.1" };
	const char *a21[] = { "-20", "500" };
	const char *a22[] = { "1", "3", "1" };
	const char *a23[] = { "3", "2" };
	const char *a24[] = { "2", "197", "1", "2" };

	check("avg_atomic_mass", a1, 4, "63.6 amu");
	check("effective_nuclear_charge", a2, 2, "12");
	check("formal_charge", a3, 3, "-2");
	check("bond_order", a4, 2, "3");
	check("unit_cell_density", a5, 3, "0.861 g/cm^3");
	check("graham_effusion", a6, 2, "2.828");
	check("van_der_waals", a7, 5, "25.68 atm");
	check("heating_curve_energy", a8, 4, "3.758e+04 J");
	check("titration_volume", a9, 4, "3 mL");
	check("electrons_transferred", a10, 3, "4");
	check("hess_law", a11, 4, "300 kJ/mol");
	check("bond_enthalpy", a12, 2, "400 kJ/mol");
	check("reaction_enthalpy_formation", a13, 2, "600 kJ/mol");
	check("reaction_quotient", a14, 4, "250");
	check("kp_from_pressures", a15, 3, "0.125");
	check("weak_acid_ph", a16, 2, "1.5");
	check("weak_base_ph", a17, 2, "12.5");
	check("pka_pkb", a18, 1, "9.24");
	check("entropy_reaction", a19, 2, "250 J/(mol K)");
	check("gibbs_from_k", a20, 2, "7.657 kJ/mol");
	check("k_from_gibbs", a21, 2, "122.9");
	check("nernst", a22, 3, "1 V");
	check("gibbs_cell", a23, 2, "-578.9 kJ/mol");
	check("electrolysis_time", a24, 4, "489.8 s");

	{
		const char *edge0[] = { "2", "56", "0" };
		const char *m10[] = { "0", "16" };
		const char *small_v[] = { "2", "0.05", "300", "0.034", "0.0428" };
		const char *r0[] = { "0.5", "0", "2", "3" };
		const char *kp_bad[] = { "1", "0.5", "2" };
		const char *wa0[] = { "0", "0.001" };
		const char *wb0[] = { "0.5", "0" };
		const char *gk0[] = { "400", "0" };
		const char *kg0[] = { "-20", "0" };
		const char *n0[] = { "1", "0", "10" };
		const char *e0[] = { "2", "197", "1", "0" };
		const char *short_args[] = { "0.5" };

		check_rc("unit_cell_density", edge0, 3, -4);
		check_rc("graham_effusion", m10, 2, -4);
		check_rc("van_der_waals", small_v, 5, -4);
		check_rc("reaction_quotient", r0, 4, -4);
		check_rc("kp_from_pressures", kp_bad, 3, -4);
		check_rc("weak_acid_ph", wa0, 2, -4);
		check_rc("weak_base_ph", wb0, 2, -4);
		check_rc("gibbs_from_k", gk0, 2, -4);
		check_rc("k_from_gibbs", kg0, 2, -4);
		check_rc("nernst", n0, 3, -4);
		check_rc("electrolysis_time", e0, 4, -4);
		check_rc("weak_acid_ph", short_args, 1, -2);
	}

	printf("%d cases, %d failures\n", total, failures);
	return failures ? 1 : 0;
}
