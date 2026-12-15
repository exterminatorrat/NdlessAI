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
	const char *a1[] = { "0.04", "2", "1" };
	const char *a2[] = { "0.01", "1", "3" };
	const char *a3[] = { "0.4", "20", "2" };
	const char *a4[] = { "0.1", "0.02", "0.2", "0.08" };
	const char *a5[] = { "0.1", "0.02", "0.2", "0.04" };
	const char *a6[] = { "0.1", "0.02", "0.4", "0.02" };
	const char *a7[] = { "2", "4" };
	const char *a8[] = { "3", "3" };
	const char *a9[] = { "4", "1" };
	const char *a10[] = { "0.5", "0.25" };
	const char *a11[] = { "0.1", "0.2", "1", "0.5", "2" };
	const char *a12[] = { "0.05", "0.1", "0", "0.2", "1" };
	const char *a13[] = { "0.005", "0.2", "1", "0.5", "2" };
	const char *a14[] = { "0.02", "0.1", "1", "0.2", "0" };
	const char *a15[] = { "0.02", "0.1", "2", "0.5", "1" };
	const char *a16[] = { "0.2", "0.25", "2" };
	const char *a17[] = { "0.1", "0.05", "20" };
	const char *a18[] = { "0.1", "0.025", "0.05" };
	const char *a19[] = { "1", "0.5", "10" };
	const char *a20[] = { "0.05" };
	const char *a21[] = { "1", "0.5", "20" };
	const char *a22[] = { "0.2", "0.1" };
	const char *a23[] = { "0.2", "0.1", "10" };
	const char *a24[] = { "0.5", "0.01", "20" };
	const char *a25[] = { "0.5", "0.01" };
	const char *a26[] = { "0.5", "0.1", "20" };
	const char *a27[] = { "100", "0.1", "200", "0.2" };
	const char *a28[] = { "100", "0.1", "100", "0.2" };
	const char *a29[] = { "100", "0.1", "50", "0.2" };
	const char *a30[] = { "0.01", "0.04", "300", "310" };
	const char *a31[] = { "0.01", "50", "300", "310" };
	const char *a32[] = { "10000", "25", "500" };
	const char *a33[] = { "25", "500" };
	const char *a34[] = { "-10000" };
	const char *a35[] = { "50", "30" };
	const char *a36[] = { "30", "50" };
	const char *a37[] = { "0.5", "0.2", "0.5" };
	const char *a38[] = { "1", "0.25", "0.1" };
	const char *a39[] = { "0.5", "0.1", "0.01" };
	const char *a40[] = { "1", "0.2", "0.05" };

	check("stoich_rate", a1, 3, "0.02 M/s");
	check("stoich_rate", a2, 3, "0.03 M/s");
	check("avg_rate_coeff", a3, 3, "0.01 M/s");
	check("order_from_rates", a4, 4, "2");
	check("order_from_rates", a5, 4, "1");
	check("order_from_rates", a6, 4, "0");
	check("order_from_factor", a7, 2, "2");
	check("order_from_factor", a8, 2, "1");
	check("order_from_factor", a9, 2, "0");
	check("order_from_factor", a10, 2, "2");
	check("rate_law_rate", a11, 5, "0.005 M/s");
	check("rate_law_rate", a12, 5, "0.01 M/s");
	check("rate_constant", a13, 5, "0.1 L^2/(mol^2 s)");
	check("rate_constant", a14, 5, "0.2 1/s");
	check("rate_constant", a15, 5, "4 L^2/(mol^2 s)");
	check("elementary_rate", a16, 3, "0.0125 M/s");
	check("first_order_conc", a17, 3, "0.03679 M");
	check("first_order_time", a18, 3, "27.73 s");
	check("first_order_k", a19, 3, "0.06931 1/s");
	check("first_order_half", a20, 1, "13.86 s");
	check("second_order_conc", a21, 3, "0.09091 M");
	check("second_order_half", a22, 2, "50 s");
	check("second_order_k", a23, 3, "0.5 L/(mol s)");
	check("zero_order_conc", a24, 3, "0.3 M");
	check("zero_order_half", a25, 2, "25 s");
	check("zero_order_k", a26, 3, "0.02 M/s");
	check("order_from_half_life", a27, 4, "0");
	check("order_from_half_life", a28, 4, "1");
	check("order_from_half_life", a29, 4, "2");
	check("arrhenius_ea", a30, 4, "107.2 kJ/mol");
	check("arrhenius_k2", a31, 4, "0.01909 1/s");
	check("arrhenius_k", a32, 3, "24.44 1/s");
	check("arrhenius_fraction", a33, 2, "0.002444");
	check("ea_from_slope", a34, 1, "83.14 kJ/mol");
	check("profile_enthalpy", a35, 2, "20 kJ/mol");
	check("profile_enthalpy", a36, 2, "-20 kJ/mol");
	check("second_order_time", a37, 3, "6 s");
	check("second_order_time", a38, 3, "30 s");
	check("zero_order_time", a39, 3, "40 s");
	check("zero_order_time", a40, 3, "16 s");

	{
		const char *bad_coeff[] = { "0.1", "2", "0" };
		const char *bad_time[] = { "0.1", "0", "2" };
		const char *same_conc[] = { "0.1", "0.02", "0.1", "0.08" };
		const char *bad_fc[] = { "1", "2" };
		const char *bad_fr[] = { "2", "0" };
		const char *frac_order[] = { "0.1", "0.2", "1.5", "0.5", "2" };
		const char *high_order[] = { "0.1", "0.2", "5", "0.5", "1" };
		const char *zero_conc[] = { "0.1", "0", "1", "0.5", "2" };
		const char *overall_four[] = { "0.1", "0.2", "2", "0.5", "2" };
		const char *bad_elem_order[] = { "0.1", "0.2", "-1" };
		const char *neg_k[] = { "0.1", "-0.05", "20" };
		const char *zero_k[] = { "0.1", "0.025", "0" };
		const char *zero_half_k[] = { "0" };
		const char *zero_c0[] = { "0", "0.05", "20" };
		const char *zero_s_half_k[] = { "0.2", "0" };
		const char *zero_t[] = { "0.2", "0.1", "0" };
		const char *same_half_conc[] = { "100", "0.1", "100", "0.1" };
		const char *same_T[] = { "0.01", "0.04", "300", "300" };
		const char *negative_k1[] = { "-0.01", "0.04", "300", "310" };
		const char *zero_T[] = { "0.01", "50", "300", "0" };
		const char *arr_zero_T[] = { "10000", "25", "0" };
		const char *short_args[] = { "0.05", "1" };

		check_rc("stoich_rate", bad_coeff, 3, -4);
		check_rc("avg_rate_coeff", bad_time, 3, -4);
		check_rc("order_from_rates", same_conc, 4, -4);
		check_rc("order_from_factor", bad_fc, 2, -4);
		check_rc("order_from_factor", bad_fr, 2, -4);
		check_rc("rate_law_rate", frac_order, 5, -4);
		check_rc("rate_law_rate", high_order, 5, -4);
		check_rc("rate_law_rate", zero_conc, 5, -4);
		check_rc("rate_constant", overall_four, 5, -4);
		check_rc("elementary_rate", bad_elem_order, 3, -4);
		check_rc("first_order_conc", neg_k, 3, -4);
		check_rc("first_order_time", zero_k, 3, -4);
		check_rc("first_order_half", zero_half_k, 1, -4);
		check_rc("second_order_conc", zero_c0, 3, -4);
		check_rc("second_order_half", zero_s_half_k, 2, -4);
		check_rc("second_order_k", zero_t, 3, -4);
		check_rc("order_from_half_life", same_half_conc, 4, -4);
		check_rc("arrhenius_ea", same_T, 4, -4);
		check_rc("arrhenius_ea", negative_k1, 4, -4);
		check_rc("arrhenius_k2", zero_T, 4, -4);
		check_rc("arrhenius_k", arr_zero_T, 3, -4);
		check_rc("first_order_half", short_args, 2, -2);
	}

	printf("%d cases, %d failures\n", total, failures);
	return failures ? 1 : 0;
}
