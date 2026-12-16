#include <stdio.h>
#include <string.h>

#include "solvers.h"
#include "solvers_subject.h"

static int solve_moles(const char *const *args, char *out, size_t outlen)
{
	rat mass, mm, q;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &mass, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &mm, NULL)) != 0)
		return rc;
	if (mm.n == 0)
		return -4;
	if ((rc = rat_div(&q, &mass, &mm)) != 0)
		return rc;
	if ((rc = dec4_render(q.n, q.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_dilution(const char *const *args, char *out, size_t outlen)
{
	rat c1, v1, v2, t, q;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &c1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &v1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &v2, NULL)) != 0)
		return rc;
	if (v2.n == 0)
		return -4;
	if ((rc = rat_mul(&t, &c1, &v1)) != 0 ||
	    (rc = rat_div(&q, &t, &v2)) != 0)
		return rc;
	if ((rc = dec4_render(q.n, q.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s M", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_gasp(const char *const *args, char *out, size_t outlen)
{
	rat n, t, v, big_r, t1, p;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &n, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &t, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &v, NULL)) != 0)
		return rc;
	if (v.n == 0)
		return -4;
	big_r.n = 8206;
	big_r.d = 100000;
	if ((rc = rat_mul(&t1, &n, &big_r)) != 0 ||
	    (rc = rat_mul(&t1, &t1, &t)) != 0 ||
	    (rc = rat_div(&p, &t1, &v)) != 0)
		return rc;
	if ((rc = dec4_render(p.n, p.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s atm", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_molarity(const char *const *args, char *out, size_t outlen)
{
	rat n, V;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &n, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &V, NULL)) != 0)
		return rc;
	if (V.n == 0)
		return -4;
	if ((rc = dec4_render(n.n * V.d, n.d * V.n, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol/L", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_ph(const char *const *args, char *out, size_t outlen)
{
	rat H;
	int rc;
	long long l;
	char f1[48];

	if ((rc = parse_rat(args[0], &H, NULL)) != 0)
		return rc;
	if (H.n <= 0)
		return -4;
	l = log10_9(H.n, H.d, &rc);
	if (rc != 0)
		return rc;
	if ((rc = dec4_render(-l, 1000000000LL, f1, sizeof(f1))) != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

static int solve_poh(const char *const *args, char *out, size_t outlen)
{
	return solve_ph(args, out, outlen);
}

static int solve_ph_from_poh(const char *const *args, char *out,
                             size_t outlen)
{
	rat poh;
	int rc;
	char f1[48];

	if ((rc = parse_rat(args[0], &poh, NULL)) != 0)
		return rc;
	if ((rc = dec4_render(14 * poh.d - poh.n, poh.d, f1, sizeof(f1))) != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

static int solve_percent_yield(const char *const *args, char *out,
                               size_t outlen)
{
	rat actual, theoretical;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &actual, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &theoretical, NULL)) != 0)
		return rc;
	if (theoretical.n == 0)
		return -4;
	if ((rc = dec4_render(100 * actual.n * theoretical.d,
	                      actual.d * theoretical.n, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s%%", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_boyles(const char *const *args, char *out, size_t outlen)
{
	rat P1, V1, V2;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &P1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &V1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &V2, NULL)) != 0)
		return rc;
	if (V2.n == 0)
		return -4;
	if ((rc = dec4_render(P1.n * V1.n * V2.d,
	                      P1.d * V1.d * V2.n, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s atm", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_charles(const char *const *args, char *out, size_t outlen)
{
	rat V1, T1, T2;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &V1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &T1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &T2, NULL)) != 0)
		return rc;
	if (T1.n == 0)
		return -4;
	if ((rc = dec4_render(V1.n * T2.n * T1.d,
	                      V1.d * T2.d * T1.n, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s L", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_combined_gas(const char *const *args, char *out,
                              size_t outlen)
{
	rat P1, V1, T1, P2, T2;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &P1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &V1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &T1, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &P2, NULL)) != 0 ||
	    (rc = parse_rat(args[4], &T2, NULL)) != 0)
		return rc;
	if (T1.n == 0 || P2.n == 0)
		return -4;
	if ((rc = dec4_render(P1.n * V1.n * T2.n * T1.d * P2.d,
	                      P1.d * V1.d * T2.d * T1.n * P2.n,
	                      f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s L", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_density(const char *const *args, char *out, size_t outlen)
{
	rat m, V;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &m, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &V, NULL)) != 0)
		return rc;
	if (V.n == 0)
		return -4;
	if ((rc = dec4_render(m.n * V.d, m.d * V.n, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s g/mL", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_stoichiometry(const char *const *args, char *out,
                               size_t outlen)
{
	rat n, ratio;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &n, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ratio, NULL)) != 0)
		return rc;
	if ((rc = dec4_render(n.n * ratio.n, n.d * ratio.d,
	                      f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_dilution_v1(const char *const *args, char *out,
                             size_t outlen)
{
	rat m1, m2, v2, t, q;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &m1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &m2, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &v2, NULL)) != 0)
		return rc;
	if (m1.n == 0)
		return -4;
	if ((rc = rat_mul(&t, &m2, &v2)) != 0 ||
	    (rc = rat_div(&q, &t, &m1)) != 0)
		return rc;
	if ((rc = dec4_render(q.n, q.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mL", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_molality(const char *const *args, char *out, size_t outlen)
{
	rat n, kg, q;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &n, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &kg, NULL)) != 0)
		return rc;
	if (kg.n == 0)
		return -4;
	if ((rc = rat_div(&q, &n, &kg)) != 0)
		return rc;
	if ((rc = dec4_render(q.n, q.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol/kg", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_h_from_ph(const char *const *args, char *out, size_t outlen)
{
	rat ph;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &ph, NULL)) != 0)
		return rc;
	if (ph.d != 1 || ph.n < 0 || ph.n > 17)
		return -4;
	if ((rc = dec4_render(1, P10[ph.n], f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol/L", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_buffer_ph(const char *const *args, char *out, size_t outlen)
{
	rat pka, base, acid, ratio;
	long long l9, num, den;
	int rc;
	char f1[48];

	if ((rc = parse_rat(args[0], &pka, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &base, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &acid, NULL)) != 0)
		return rc;
	if (base.n <= 0 || acid.n <= 0)
		return -4;
	if ((rc = rat_div(&ratio, &base, &acid)) != 0)
		return rc;
	l9 = log10_9(ratio.n, ratio.d, &rc);
	if (rc != 0)
		return rc;
	num = pka.n * 1000000000LL + pka.d * l9;
	den = pka.d * 1000000000LL;
	if ((rc = dec4_render(num, den, f1, sizeof(f1))) != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

static int solve_calorimetry_mass(const char *const *args, char *out,
                                  size_t outlen)
{
	rat q, c, dT, t, m;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &q, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &c, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &dT, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&t, &c, &dT)) != 0)
		return rc;
	if (t.n == 0)
		return -4;
	if ((rc = rat_div(&m, &q, &t)) != 0)
		return rc;
	if ((rc = dec4_render(m.n, m.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s g", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_calorimetry_c(const char *const *args, char *out,
                               size_t outlen)
{
	rat q, m, dT, t, c;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &q, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &m, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &dT, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&t, &m, &dT)) != 0)
		return rc;
	if (t.n == 0)
		return -4;
	if ((rc = rat_div(&c, &q, &t)) != 0)
		return rc;
	if ((rc = dec4_render(c.n, c.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s J/(g C)", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_latent_heat(const char *const *args, char *out, size_t outlen)
{
	rat m, L, q;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &m, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &L, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&q, &m, &L)) != 0)
		return rc;
	if ((rc = dec4_render(q.n, q.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s J", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_first_law(const char *const *args, char *out, size_t outlen)
{
	rat q, w, du;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &q, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &w, NULL)) != 0)
		return rc;
	if ((rc = rat_add(&du, &q, &w)) != 0)
		return rc;
	if ((rc = dec4_render(du.n, du.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s J", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_gibbs(const char *const *args, char *out, size_t outlen)
{
	rat dh, t, ds, thousand, p, g;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &dh, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &t, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &ds, NULL)) != 0)
		return rc;
	thousand.n = 1000;
	thousand.d = 1;
	if ((rc = rat_mul(&p, &t, &ds)) != 0 ||
	    (rc = rat_div(&p, &p, &thousand)) != 0 ||
	    (rc = rat_sub(&g, &dh, &p)) != 0)
		return rc;
	if ((rc = dec4_render(g.n, g.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s kJ", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_carnot(const char *const *args, char *out, size_t outlen)
{
	rat th, tc, d;
	int rc;
	char f1[48];

	if ((rc = parse_rat(args[0], &th, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &tc, NULL)) != 0)
		return rc;
	if (th.n == 0)
		return -4;
	/* A fraction, not a percent: this relation and carnot_efficiency are one
	 * quantity under two names, and one quantity has one format (ELV-77). */
	if ((rc = rat_sub(&d, &th, &tc)) != 0 ||
	    (rc = rat_div(&d, &d, &th)) != 0)
		return rc;
	if ((rc = dec4_render(d.n, d.d, f1, sizeof(f1))) != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

static int solve_mass_percent(const char *const *args, char *out,
                              size_t outlen)
{
	rat solute, solution, hundred, p;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &solute, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &solution, NULL)) != 0)
		return rc;
	if (solution.n == 0)
		return -4;
	hundred.n = 100;
	hundred.d = 1;
	if ((rc = rat_mul(&p, &solute, &hundred)) != 0 ||
	    (rc = rat_div(&p, &p, &solution)) != 0)
		return rc;
	if ((rc = dec4_render(p.n, p.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s%%", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_stoich_mass(const char *const *args, char *out, size_t outlen)
{
	rat mass, mm_given, mm_product, ratio, moles, p;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &mass, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &mm_given, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &mm_product, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &ratio, NULL)) != 0)
		return rc;
	if (mm_given.n == 0)
		return -4;
	if ((rc = rat_div(&moles, &mass, &mm_given)) != 0 ||
	    (rc = rat_mul(&p, &moles, &ratio)) != 0 ||
	    (rc = rat_mul(&p, &p, &mm_product)) != 0)
		return rc;
	if ((rc = dec4_render(p.n, p.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s g", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_mole_fraction(const char *const *args, char *out,
                               size_t outlen)
{
	rat na, nb, total, p;
	int rc;
	char f1[48];

	if ((rc = parse_rat(args[0], &na, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &nb, NULL)) != 0)
		return rc;
	if ((rc = rat_add(&total, &na, &nb)) != 0)
		return rc;
	if (total.n == 0)
		return -4;
	if ((rc = rat_div(&p, &na, &total)) != 0)
		return rc;
	if ((rc = dec4_render(p.n, p.d, f1, sizeof(f1))) != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

static int solve_kc_from_conc(const char *const *args, char *out,
                              size_t outlen)
{
	rat product, reactant, p;
	int rc, coef;
	char f1[48];

	if ((rc = parse_rat(args[0], &product, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &reactant, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &p, NULL)) != 0)
		return rc;
	if (reactant.n == 0)
		return -4;
	coef = (int)(p.n / p.d);
	if (coef < 1 || coef > 4)
		return -4;
	p = product;
	for (int i = 1; i < coef; i++)
		if ((rc = rat_mul(&p, &p, &product)) != 0)
			return rc;
	if ((rc = rat_div(&p, &p, &reactant)) != 0)
		return rc;
	if ((rc = dec4_render(p.n, p.d, f1, sizeof(f1))) != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

static int solve_avg_rate(const char *const *args, char *out, size_t outlen)
{
	rat change, time, p;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &change, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &time, NULL)) != 0)
		return rc;
	if (time.n == 0)
		return -4;
	if ((rc = rat_div(&p, &change, &time)) != 0)
		return rc;
	if ((rc = dec4_render(p.n, p.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s M/s", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_heat_reaction(const char *const *args, char *out,
                               size_t outlen)
{
	rat moles, enthalpy, p;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &moles, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &enthalpy, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&p, &moles, &enthalpy)) != 0)
		return rc;
	if ((rc = dec4_render(p.n, p.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s kJ", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_limiting_moles(const char *const *args, char *out,
                                size_t outlen)
{
	rat ma, mma, mb, mmb;
	int rc;
	char f1[48];

	if ((rc = parse_rat(args[0], &ma, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &mma, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &mb, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &mmb, NULL)) != 0)
		return rc;
	if (mma.n == 0 || mmb.n == 0)
		return -4;
	if (ma.n * mma.d * mmb.n * mb.d <= mb.n * mmb.d * mma.n * ma.d)
		rc = dec4_render(ma.n * mma.d, ma.d * mma.n, f1, sizeof(f1));
	else
		rc = dec4_render(mb.n * mmb.d, mb.d * mmb.n, f1, sizeof(f1));
	if (rc != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

static int solve_partial_pressure(const char *const *args, char *out,
                                  size_t outlen)
{
	rat n_i, n_total, p_total, t, p;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &n_i, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &n_total, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &p_total, NULL)) != 0)
		return rc;
	if (n_total.n == 0)
		return -4;
	if ((rc = rat_mul(&t, &n_i, &p_total)) != 0 ||
	    (rc = rat_div(&p, &t, &n_total)) != 0)
		return rc;
	if ((rc = dec4_render(p.n, p.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s atm", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_cell_potential(const char *const *args, char *out,
                                size_t outlen)
{
	rat e_cat, e_an, e_cell;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &e_cat, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &e_an, NULL)) != 0)
		return rc;
	if ((rc = rat_sub(&e_cell, &e_cat, &e_an)) != 0)
		return rc;
	if ((rc = dec4_render(e_cell.n, e_cell.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s V", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_ksp_from_solubility(const char *const *args, char *out,
                                     size_t outlen)
{
	rat s, n, m;
	long long num = 1, den = 1, g;
	int rc, i, in, im;

	if ((rc = parse_rat(args[0], &s, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &n, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &m, NULL)) != 0)
		return rc;
	if ((rc = rat_norm(&s)) != 0)
		return rc;
	if (s.n <= 0 || s.d <= 0 || n.d != 1 || m.d != 1 ||
	    n.n < 1 || n.n > 8 || m.n < 1 || m.n > 8)
		return -4;
	in = (int)n.n;
	im = (int)m.n;

	/*
	 * Ksp = (in*s)^in * (im*s)^im with s = sn/sd, so the exact answer is
	 * in^in * im^im * sn^(in+im) / sd^(in+im). Built as integers rather than
	 * through rat_mul: rat_norm refuses a numerator or denominator above
	 * 2e9, and a Ksp of 1e-14 is a denominator of 1e14. The three factors
	 * are multiplied with an overflow guard, reduced once, and only then
	 * measured against what the renderer accepts, which is the same test the
	 * catalogue applies to the reduced rational.
	 */
	for (i = 0; i < in; i++) {
		if (num > P10[17] / in)
			return -4;
		num *= in;
	}
	for (i = 0; i < im; i++) {
		if (num > P10[17] / im)
			return -4;
		num *= im;
	}
	for (i = 0; i < in + im; i++) {
		if (num > P10[18] / s.n || den > P10[18] / s.d)
			return -4;
		num *= s.n;
		den *= s.d;
	}
	g = gcd_ll(num, den);
	num /= g;
	den /= g;
	if (num > WIDE_LIMIT || den > P10[17])
		return -4;
	if ((rc = dec4_render(num, den, out, outlen)) != 0)
		return rc;
	return 0;
}

static int solve_beer_lambert(const char *const *args, char *out,
                              size_t outlen)
{
	rat a, eps, l, el, c;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &a, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &eps, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &l, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&el, &eps, &l)) != 0)
		return rc;
	if (el.n == 0)
		return -4;
	if ((rc = rat_div(&c, &a, &el)) != 0)
		return rc;
	if ((rc = dec4_render(c.n, c.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol/L", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_atoms_from_mass(const char *const *args, char *out,
                                 size_t outlen)
{
	rat mass, mm, r, avo = { 6022, 1000 };
	int rc, e = 0;
	char f1[48], buf[72];

	if ((rc = parse_rat(args[0], &mass, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &mm, NULL)) != 0)
		return rc;
	if (mass.n <= 0 || mm.n <= 0)
		return -4;
	if ((rc = rat_mul(&r, &mass, &avo)) != 0 ||
	    (rc = rat_div(&r, &r, &mm)) != 0)
		return rc;

	/*
	 * N = (m/M) * 6.022e23, which is around 1e22 and cannot be one rational
	 * for dec4_render: its numerator stops at 9e15. Shifting the exact
	 * rational into [1, 10) before rounding keeps the four printed figures
	 * identical to the catalogue's dec_exact, and the exponent is printed
	 * rather than computed.
	 */
	while (r.n >= r.d * 10) {
		if (r.d > P10[17] / 10)
			return -4;
		r.d *= 10;
		e++;
	}
	while (r.n < r.d) {
		if (r.n > WIDE_LIMIT / 10)
			return -4;
		r.n *= 10;
		e--;
	}
	if ((rc = dec4_render(r.n, r.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%se+%02d atoms", f1, 23 + e);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_wavelength_from_frequency(const char *const *args, char *out,
                                           size_t outlen)
{
	rat f;
	long long den;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &f, NULL)) != 0)
		return rc;
	/* The argument is in THz, so lambda = 2.998e8 / (f * 1e12) m, which is
	 * 2998 / (1e7 * f). Built as integers for the same reason as Ksp: the
	 * answer is a few hundred nanometres, far below rat_norm's 2e9 floor. */
	if (f.n <= 0 || f.d != 1 || f.n > P10[17] / 10000000LL)
		return -4;
	den = f.n * 10000000LL;
	if ((rc = dec4_render(2998, den, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s m", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_percent_dissociation(const char *const *args, char *out,
                                      size_t outlen)
{
	rat ka, c0, r;
	long long root;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ka, NULL)) != 0)
		return rc;
	if (c0.n <= 0 || ka.n <= 0)
		return -4;
	if ((rc = rat_div(&r, &ka, &c0)) != 0)
		return rc;

	/*
	 * percent = 100*sqrt(Ka/c0), the small-x approximation an exam answer is
	 * written from. The ratio is exact, so the root is taken on a 1e12 grid and
	 * lands on 1e6 of the square root; printing that over 1e4 keeps four
	 * figures, two more than the grid error can reach. relations/chemistry.py
	 * runs the same integer arithmetic, which is what makes the two prints
	 * identical rather than merely close.
	 */
	if (r.n > 8000000)
		return -4;
	root = (long long)isqrt64((unsigned long long)(r.n * 1000000000000LL / r.d));
	if ((rc = dec4_render(root, 10000, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s%%", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_mixing_concentration(const char *const *args, char *out,
                                      size_t outlen)
{
	rat v1, c1, v2, c2, m1, m2, moles, vol, c;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &v1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &c1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &v2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &c2, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&m1, &c1, &v1)) != 0 ||
	    (rc = rat_mul(&m2, &c2, &v2)) != 0 ||
	    (rc = rat_add(&moles, &m1, &m2)) != 0 ||
	    (rc = rat_add(&vol, &v1, &v2)) != 0)
		return rc;
	if (vol.n == 0)
		return -4;
	if ((rc = rat_div(&c, &moles, &vol)) != 0)
		return rc;
	if ((rc = dec4_render(c.n, c.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol/L", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_hydrate_water(const char *const *args, char *out,
                               size_t outlen)
{
	rat m_hydrate, m_anhydrous, mm_anhydrous, mm_water, water, salt, x;
	int rc;
	char f1[48];

	if ((rc = parse_rat(args[0], &m_hydrate, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &m_anhydrous, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &mm_anhydrous, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &mm_water, NULL)) != 0)
		return rc;
	if (mm_water.n == 0 || mm_anhydrous.n == 0 || m_anhydrous.n == 0 ||
	    m_hydrate.n <= m_anhydrous.n)
		return -4;
	if ((rc = rat_sub(&x, &m_hydrate, &m_anhydrous)) != 0 ||
	    (rc = rat_div(&water, &x, &mm_water)) != 0 ||
	    (rc = rat_div(&salt, &m_anhydrous, &mm_anhydrous)) != 0)
		return rc;
	if ((rc = rat_div(&x, &water, &salt)) != 0)
		return rc;
	if ((rc = dec4_render(x.n, x.d, f1, sizeof(f1))) != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

static int solve_faraday_deposit(const char *const *args, char *out,
                                 size_t outlen)
{
	rat faradays, n, mm, q, m;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &faradays, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &n, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &mm, NULL)) != 0)
		return rc;
	if (n.n == 0)
		return -4;
	if ((rc = rat_mul(&q, &faradays, &mm)) != 0 ||
	    (rc = rat_div(&m, &q, &n)) != 0)
		return rc;
	if ((rc = dec4_render(m.n, m.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s g", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_rate_factor(const char *const *args, char *out,
                             size_t outlen)
{
	rat f1, o1, f2, o2, p1, p2, one = { 1, 1 };
	int rc, i, n1, n2;
	char f1s[48];

	if ((rc = parse_rat(args[0], &f1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &o1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &f2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &o2, NULL)) != 0)
		return rc;
	if (o1.d != 1 || o2.d != 1 || o1.n < 0 || o1.n > 4 ||
	    o2.n < 0 || o2.n > 4 || f1.n <= 0 || f2.n <= 0)
		return -4;
	n1 = (int)o1.n;
	n2 = (int)o2.n;
	p1 = one;
	for (i = 0; i < n1; i++)
		if ((rc = rat_mul(&p1, &p1, &f1)) != 0)
			return rc;
	p2 = one;
	for (i = 0; i < n2; i++)
		if ((rc = rat_mul(&p2, &p2, &f2)) != 0)
			return rc;
	p1.n *= p2.n;
	p1.d *= p2.d;
	if ((rc = rat_norm(&p1)) != 0)
		return rc;
	if ((rc = dec4_render(p1.n, p1.d, f1s, sizeof(f1s))) != 0)
		return rc;
	out_set(out, outlen, f1s);
	return 0;
}

/* Kc from an ICE row: [reactant] = initial - c*[product].
 *
 * The divisions are interleaved on purpose. Raising both sides to c first
 * leaves a numerator around 1e12 for a four-decimal input, past the exact
 * rational's limit, and the solver would refuse a question it can answer.
 * product/left^c is (product/left)/left^(c-1), and each of those steps stays
 * inside the range. */
/* The excess after one-to-one mixing: |v1*c1 - v2*c2| / 1000, volumes in mL. */
static int solve_excess_moles(const char *const *args, char *out, size_t outlen)
{
	rat v1, c1, v2, c2, a, b, diff, n;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &v1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &c1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &v2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &c2, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&a, &v1, &c1)) != 0 ||
	    (rc = rat_mul(&b, &v2, &c2)) != 0 ||
	    (rc = rat_sub(&diff, &a, &b)) != 0)
		return rc;
	if (diff.n < 0)
		diff.n = -diff.n;
	{
		rat thousand = { 1000, 1 };
		if ((rc = rat_div(&n, &diff, &thousand)) != 0)
			return rc;
	}
	if ((rc = dec4_render(n.n, n.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol", f1);
	out_set(out, outlen, buf);
	return 0;
}

/* The excess reagent's concentration: |v1*c1 - v2*c2| / (v1 + v2), mL over mL. */
static int solve_excess_concentration(const char *const *args, char *out,
                                      size_t outlen)
{
	rat v1, c1, v2, c2, a, b, diff, total, n;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &v1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &c1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &v2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &c2, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&a, &v1, &c1)) != 0 ||
	    (rc = rat_mul(&b, &v2, &c2)) != 0 ||
	    (rc = rat_sub(&diff, &a, &b)) != 0 ||
	    (rc = rat_add(&total, &v1, &v2)) != 0)
		return rc;
	if (total.n == 0)
		return -4;
	if (diff.n < 0)
		diff.n = -diff.n;
	if ((rc = rat_div(&n, &diff, &total)) != 0)
		return rc;
	if ((rc = dec4_render(n.n, n.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol/L", f1);
	out_set(out, outlen, buf);
	return 0;
}

/* Total moles of one ion from two solutes: n1*i1 + n2*i2. */
static int solve_ions_from_mixture(const char *const *args, char *out,
                                   size_t outlen)
{
	rat n1, i1, n2, i2, a, b, total;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &n1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &i1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &n2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &i2, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&a, &n1, &i1)) != 0 ||
	    (rc = rat_mul(&b, &n2, &i2)) != 0 ||
	    (rc = rat_add(&total, &a, &b)) != 0)
		return rc;
	if ((rc = dec4_render(total.n, total.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol", f1);
	out_set(out, outlen, buf);
	return 0;
}

/* One ion's concentration from Ksp: (Ksp/other)^(1/2), on the same exact grid
 * the percent_dissociation root uses, so C and the reference print the same
 * four figures rather than merely close ones. */
static int solve_ion_from_ksp(const char *const *args, char *out, size_t outlen)
{
	rat ksp, other, r, count;
	long long root;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &ksp, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &other, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &count, NULL)) != 0)
		return rc;
	if (other.n == 0 || ksp.n <= 0 || other.n <= 0)
		return -4;
	if (count.d == 0 || count.n != 2 * count.d)
		return -4;
	if ((rc = rat_div(&r, &ksp, &other)) != 0)
		return rc;
	if (r.n > 8000000)
		return -4;
	root = (long long)isqrt64((unsigned long long)(r.n * 1000000000000LL / r.d));
	if ((rc = dec4_render(root, 1000000, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol/L", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_kc_from_ice(const char *const *args, char *out, size_t outlen)
{
	rat initial, product, coef, left, value;
	int rc, c;
	char f1[48];

	if ((rc = parse_rat(args[0], &initial, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &product, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &coef, NULL)) != 0)
		return rc;
	if (coef.d == 0 || coef.n % coef.d != 0)
		return -4;
	c = (int)(coef.n / coef.d);
	if (c < 1 || c > 4)
		return -4;
	left = initial;
	for (int i = 0; i < c; i++) {
		rat next;

		if ((rc = rat_sub(&next, &left, &product)) != 0)
			return rc;
		left = next;
	}
	if (left.n <= 0)
		return -4;
	value = product;
	for (int i = 0; i < c; i++) {
		rat next;

		if ((rc = rat_div(&next, &value, &left)) != 0)
			return rc;
		value = next;
	}
	if ((rc = dec4_render(value.n, value.d, f1, sizeof(f1))) != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

/* The smaller of two numbers: what "limiting" decides, as a call. */
static int solve_min_of(const char *const *args, char *out, size_t outlen)
{
	rat a, b;
	int rc;

	if ((rc = parse_rat(args[0], &a, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &b, NULL)) != 0)
		return rc;
	/* Compare by cross-multiplication so an exact fraction needs no float. */
	if (a.n * b.d <= b.n * a.d) {
		if ((rc = dec4_render(a.n, a.d, out, outlen)) != 0)
			return rc;
	} else {
		if ((rc = dec4_render(b.n, b.d, out, outlen)) != 0)
			return rc;
	}
	return 0;
}

/* n = c*V: the first step of a titration, and the inverse of `molarity`. */
static int solve_moles_from_molarity(const char *const *args, char *out,
                                     size_t outlen)
{
	rat c, v, n;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &c, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &v, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&n, &c, &v)) != 0)
		return rc;
	if ((rc = dec4_render(n.n, n.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s mol", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_mass_from_molarity(const char *const *args, char *out,
                                    size_t outlen)
{
	rat c, v, mm, moles, m;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &c, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &v, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &mm, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&moles, &c, &v)) != 0 ||
	    (rc = rat_mul(&m, &moles, &mm)) != 0)
		return rc;
	if ((rc = dec4_render(m.n, m.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s g", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_gas_mixture_pressure(const char *const *args, char *out,
                                      size_t outlen)
{
	rat p_i, v_i, v_f, pv, p_f;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &p_i, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &v_i, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &v_f, NULL)) != 0)
		return rc;
	if (v_f.n == 0)
		return -4;
	if ((rc = rat_mul(&pv, &p_i, &v_i)) != 0 ||
	    (rc = rat_div(&p_f, &pv, &v_f)) != 0)
		return rc;
	if ((rc = dec4_render(p_f.n, p_f.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s atm", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_mixture_final_temperature(const char *const *args, char *out,
                                           size_t outlen)
{
	rat m1, t1, m2, t2, h1, h2, heat, mass, t;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &m1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &t1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &m2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &t2, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&h1, &m1, &t1)) != 0 ||
	    (rc = rat_mul(&h2, &m2, &t2)) != 0 ||
	    (rc = rat_add(&heat, &h1, &h2)) != 0 ||
	    (rc = rat_add(&mass, &m1, &m2)) != 0)
		return rc;
	if (mass.n == 0)
		return -4;
	if ((rc = rat_div(&t, &heat, &mass)) != 0)
		return rc;
	if ((rc = dec4_render(t.n, t.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s K", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_stoich_volume_gas(const char *const *args, char *out,
                                   size_t outlen)
{
	rat v, ratio, product;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &v, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ratio, NULL)) != 0)
		return rc;
	if ((rc = rat_mul(&product, &v, &ratio)) != 0)
		return rc;
	if ((rc = dec4_render(product.n, product.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s L", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_mass_from_percent_composition(const char *const *args,
                                               char *out, size_t outlen)
{
	rat percent, total, hundred = { 100, 1 }, share, mass;
	int rc;
	char f1[48], buf[64];

	if ((rc = parse_rat(args[0], &percent, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &total, NULL)) != 0)
		return rc;
	if ((rc = rat_div(&share, &percent, &hundred)) != 0 ||
	    (rc = rat_mul(&mass, &share, &total)) != 0)
		return rc;
	if ((rc = dec4_render(mass.n, mass.d, f1, sizeof(f1))) != 0)
		return rc;
	snprintf(buf, sizeof(buf), "%s g", f1);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_ph_of_water(const char *const *args, char *out, size_t outlen)
{
	rat pkw, two = { 2, 1 }, ph;
	int rc;
	char f1[48];

	if ((rc = parse_rat(args[0], &pkw, NULL)) != 0)
		return rc;
	if (pkw.n <= 0)
		return -4;
	if ((rc = rat_div(&ph, &pkw, &two)) != 0)
		return rc;
	if ((rc = dec4_render(ph.n, ph.d, f1, sizeof(f1))) != 0)
		return rc;
	out_set(out, outlen, f1);
	return 0;
}

static int solve_vsepr_bond_angle(const char *const *args, char *out,
                                  size_t outlen)
{
	static const struct {
		int domains;
		int lone;
		long long num;
		long long den;
	} table[] = {
		{ 2, 0, 180, 1 },
		{ 3, 0, 120, 1 },
		{ 4, 0, 1095, 10 },
		{ 3, 1, 107, 1 },
		{ 2, 2, 1045, 10 },
		{ 6, 0, 90, 1 },
	};
	rat domains, lone;
	size_t i;
	int rc;

	if ((rc = parse_rat(args[0], &domains, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &lone, NULL)) != 0)
		return rc;
	if (domains.d != 1 || lone.d != 1)
		return -4;
	/*
	 * A lookup, not a computation: this is the angle VSEPR assigns to the
	 * shape, and a shape whose answer is not one number (the trigonal
	 * bipyramid has 90 and 120) is absent so that the caller is told
	 * "uncertain" rather than given half a right answer.
	 */
	for (i = 0; i < sizeof(table) / sizeof(table[0]); i++) {
		if (table[i].domains == (int)domains.n &&
		    table[i].lone == (int)lone.n)
			return dec4_render(table[i].num, table[i].den, out, outlen);
	}
	return -4;
}

static int kin_mul_ok(long long a, long long b)
{
	long long aa = a < 0 ? -a : a;
	long long bb = b < 0 ? -b : b;

	if (aa == 0 || bb == 0)
		return 1;
	return aa <= WIDE_LIMIT / bb;
}

static int kin_norm(rat *r)
{
	long long g;

	if (r->d == 0)
		return -4;
	if (r->d < 0) {
		r->n = -r->n;
		r->d = -r->d;
	}
	if (r->n == 0) {
		r->d = 1;
		return 0;
	}
	g = gcd_ll(r->n, r->d);
	r->n /= g;
	r->d /= g;
	if (r->n > WIDE_LIMIT || -r->n > WIDE_LIMIT || r->d > P10[17])
		return -4;
	return 0;
}

static int kin_mul(rat *out, const rat *a, const rat *b)
{
	long long an = a->n, ad = a->d, bn = b->n, bd = b->d, g;

	if (an == 0 || bn == 0) {
		out->n = 0;
		out->d = 1;
		return 0;
	}
	g = gcd_ll(an, bd);
	if (g > 1) {
		an /= g;
		bd /= g;
	}
	g = gcd_ll(bn, ad);
	if (g > 1) {
		bn /= g;
		ad /= g;
	}
	if (!kin_mul_ok(an, bn) || !kin_mul_ok(ad, bd) || bd == 0)
		return -4;
	if (ad > P10[17] / (bd < 0 ? -bd : bd))
		return -4;
	out->n = an * bn;
	out->d = ad * bd;
	return kin_norm(out);
}

static int kin_div(rat *out, const rat *a, const rat *b)
{
	rat inv;

	if (b->n == 0)
		return -4;
	inv.n = b->d;
	inv.d = b->n;
	if (inv.d < 0) {
		inv.n = -inv.n;
		inv.d = -inv.d;
	}
	return kin_mul(out, a, &inv);
}

static int kin_addsub(rat *out, const rat *a, const rat *b, int subtract)
{
	long long g = gcd_ll(a->d, b->d);
	long long ad, bd, n1, n2, n, d;

	if (g == 0)
		return -4;
	ad = a->d / g;
	bd = b->d / g;
	if (!kin_mul_ok(a->n, bd) || !kin_mul_ok(b->n, ad))
		return -4;
	n1 = a->n * bd;
	n2 = b->n * ad;
	if (subtract) {
		if (!kin_mul_ok(a->d, bd))
			return -4;
		if ((n2 > 0 && n1 < -WIDE_LIMIT + n2) ||
		    (n2 < 0 && n1 > WIDE_LIMIT + n2))
			return -4;
		n = n1 - n2;
	} else {
		if ((n1 > 0 && n2 > WIDE_LIMIT - n1) ||
		    (n1 < 0 && n2 < -WIDE_LIMIT - n1))
			return -4;
		n = n1 + n2;
	}
	if (!kin_mul_ok(a->d, bd))
		return -4;
	d = a->d * bd;
	if (d > P10[17])
		return -4;
	out->n = n;
	out->d = d;
	return kin_norm(out);
}

static int kin_pow(rat *out, const rat *base, int exp)
{
	rat acc = { 1, 1 };
	int i, rc;

	if (exp < 0 || exp > 4)
		return -4;
	for (i = 0; i < exp; i++) {
		if ((rc = kin_mul(&acc, &acc, base)) != 0)
			return rc;
	}
	*out = acc;
	return 0;
}

static int kin_int_arg(const rat *r, int lo, int hi, int *out)
{
	if (r->d != 1 || r->n < lo || r->n > hi)
		return -4;
	*out = (int)r->n;
	return 0;
}

static long long kin_ln_ratio9(const rat *a, const rat *b, int *rc)
{
	rat r;
	long long num, den;

	*rc = 0;
	if (a->n <= 0 || b->n <= 0) {
		*rc = -4;
		return 0;
	}
	if (kin_div(&r, a, b) != 0 || r.n <= 0) {
		*rc = -4;
		return 0;
	}
	num = r.n;
	den = r.d;
	while (den > 1000000000LL) {
		num /= 10;
		den /= 10;
	}
	if (num <= 0 || den <= 0) {
		*rc = -4;
		return 0;
	}
	return ln_9(num, den, rc);
}

/* round(r * 1e9) without overflowing on an unreduced numerator. */
static int kin_scale_1e9(const rat *r, long long *out)
{
	long long q, rem, d, frac;

	if (r->d <= 0)
		return -4;
	q = r->n / r->d;
	rem = r->n % r->d;
	d = r->d;
	if (q > 9000000000LL || q < -9000000000LL)
		return -4;
	while (rem > 9000000000LL || rem < -9000000000LL) {
		rem /= 10;
		d /= 10;
		if (d <= 0)
			return -4;
	}
	if (rem != 0 && d > 1)
		frac = div_round(rem * 1000000000LL, d);
	else
		frac = 0;
	*out = q * 1000000000LL + frac;
	if (*out > 20000000000LL || *out < -20000000000LL)
		return -4;
	return 0;
}

static long long kin_log10_rat9(const rat *r, int *rc)
{
	rat rr = *r;
	long long num, den;

	*rc = 0;
	if (rr.n <= 0 || rr.d <= 0) {
		*rc = -4;
		return 0;
	}
	num = rr.n;
	den = rr.d;
	while (den > 1000000000LL) {
		num /= 10;
		den /= 10;
	}
	if (num <= 0 || den <= 0) {
		*rc = -4;
		return 0;
	}
	return log10_9(num, den, rc);
}

static int kin_render_unit(const rat *r, const char *unit, char *out,
                           size_t outlen)
{
	char f[48], buf[80];
	int rc;

	if ((rc = dec4_render(r->n, r->d, f, sizeof(f))) != 0)
		return rc;
	if (unit != NULL && unit[0] != '\0')
		snprintf(buf, sizeof(buf), "%s %s", f, unit);
	else
		snprintf(buf, sizeof(buf), "%s", f);
	out_set(out, outlen, buf);
	return 0;
}

static int solve_stoich_rate(const char *const *args, char *out,
                             size_t outlen)
{
	rat rate, cg, ct, p, q;
	int rc;

	if ((rc = parse_rat(args[0], &rate, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &cg, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &ct, NULL)) != 0)
		return rc;
	if (cg.n <= 0 || ct.n <= 0)
		return -4;
	if ((rc = kin_mul(&p, &rate, &ct)) != 0 ||
	    (rc = kin_div(&q, &p, &cg)) != 0)
		return rc;
	return kin_render_unit(&q, "M/s", out, outlen);
}

static int solve_avg_rate_coeff(const char *const *args, char *out,
                                size_t outlen)
{
	rat change, time, coeff, den, q;
	int rc;

	if ((rc = parse_rat(args[0], &change, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &time, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &coeff, NULL)) != 0)
		return rc;
	if (time.n <= 0 || coeff.n <= 0)
		return -4;
	if ((rc = kin_mul(&den, &time, &coeff)) != 0 ||
	    (rc = kin_div(&q, &change, &den)) != 0)
		return rc;
	return kin_render_unit(&q, "M/s", out, outlen);
}

static int solve_order_from_rates(const char *const *args, char *out,
                                  size_t outlen)
{
	rat c1, r1, c2, r2;
	long long lr, lc;
	int rc;

	if ((rc = parse_rat(args[0], &c1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &r1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &c2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &r2, NULL)) != 0)
		return rc;
	if (c1.n <= 0 || c2.n <= 0 || r1.n <= 0 || r2.n <= 0 ||
	    c1.n * c2.d == c2.n * c1.d)
		return -4;
	lr = kin_ln_ratio9(&r2, &r1, &rc);
	if (rc != 0)
		return rc;
	lc = kin_ln_ratio9(&c2, &c1, &rc);
	if (rc != 0 || lc == 0)
		return rc != 0 ? rc : -4;
	if (lc < 0) {
		lc = -lc;
		lr = -lr;
	}
	if ((rc = dec4_render(lr, lc, out, outlen)) != 0)
		return rc;
	return 0;
}

static int solve_order_from_factor(const char *const *args, char *out,
                                   size_t outlen)
{
	rat fc, fr;
	long long lc, lr;
	int rc;

	if ((rc = parse_rat(args[0], &fc, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &fr, NULL)) != 0)
		return rc;
	if (fc.n <= 0 || fr.n <= 0 || fc.n == fc.d)
		return -4;
	lc = kin_ln_ratio9(&fc, &(rat){ 1, 1 }, &rc);
	if (rc != 0)
		return rc;
	lr = kin_ln_ratio9(&fr, &(rat){ 1, 1 }, &rc);
	if (rc != 0 || lc == 0)
		return rc != 0 ? rc : -4;
	if (lc < 0) {
		lc = -lc;
		lr = -lr;
	}
	return dec4_render(lr, lc, out, outlen);
}

static int solve_rate_law(const char *const *args, char *out, size_t outlen,
                          int solving_k)
{
	rat first, cA, cB, oA_r, oB_r, pA, pB, q;
	int rc, oA, oB;

	if ((rc = parse_rat(args[0], &first, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &cA, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &oA_r, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &cB, NULL)) != 0 ||
	    (rc = parse_rat(args[4], &oB_r, NULL)) != 0)
		return rc;
	if ((rc = kin_int_arg(&oA_r, 0, 4, &oA)) != 0 ||
	    (rc = kin_int_arg(&oB_r, 0, 4, &oB)) != 0)
		return rc;
	if (cA.n <= 0 || cB.n <= 0)
		return -4;
	if ((rc = kin_pow(&pA, &cA, oA)) != 0 ||
	    (rc = kin_pow(&pB, &cB, oB)) != 0 ||
	    (rc = kin_mul(&q, &pA, &pB)) != 0)
		return rc;
	if (solving_k) {
		if ((rc = kin_div(&q, &first, &q)) != 0)
			return rc;
		{
			static const char *const units[4] = {
				"M/s", "1/s", "L/(mol s)", "L^2/(mol^2 s)"
			};
			int order = oA + oB;
			if (order < 0 || order > 3)
				return -4;
			return kin_render_unit(&q, units[order], out, outlen);
		}
	}
	if ((rc = kin_mul(&q, &first, &q)) != 0)
		return rc;
	return kin_render_unit(&q, "M/s", out, outlen);
}

static int solve_elementary_rate(const char *const *args, char *out,
                                 size_t outlen)
{
	rat k, conc, coeff_r, p, q;
	int rc, coeff;

	if ((rc = parse_rat(args[0], &k, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &conc, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &coeff_r, NULL)) != 0)
		return rc;
	if ((rc = kin_int_arg(&coeff_r, 0, 4, &coeff)) != 0 ||
	    conc.n <= 0)
		return rc != 0 ? rc : -4;
	if ((rc = kin_pow(&p, &conc, coeff)) != 0 ||
	    (rc = kin_mul(&q, &k, &p)) != 0)
		return rc;
	return kin_render_unit(&q, "M/s", out, outlen);
}

static int solve_first_order_conc(const char *const *args, char *out,
                                  size_t outlen)
{
	rat c0, k, t, kt, e, q;
	long long x9, e9;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &k, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &t, NULL)) != 0)
		return rc;
	if (c0.n < 0 || k.n < 0 || t.n < 0)
		return -4;
	if ((rc = kin_mul(&kt, &k, &t)) != 0)
		return rc;
	kt.n = -kt.n;
	if ((rc = kin_scale_1e9(&kt, &x9)) != 0)
		return rc;
	e9 = exp_9(x9, &rc);
	if (rc != 0)
		return rc;
	e.n = e9;
	e.d = 1000000000LL;
	if ((rc = kin_mul(&q, &c0, &e)) != 0)
		return rc;
	return kin_render_unit(&q, "M", out, outlen);
}

static int solve_ln_first(const char *const *args, char *out, size_t outlen,
                          int mode)
{
	rat c0, ct, third, lr, q;
	long long l9;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ct, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &third, NULL)) != 0)
		return rc;
	if (c0.n <= 0 || ct.n <= 0 || third.n <= 0)
		return -4;
	l9 = kin_ln_ratio9(&c0, &ct, &rc);
	if (rc != 0)
		return rc;
	lr.n = l9;
	lr.d = 1000000000LL;
	if ((rc = kin_div(&q, &lr, &third)) != 0)
		return rc;
	if (mode == 0)
		return kin_render_unit(&q, "s", out, outlen);
	if (mode == 1)
		return kin_render_unit(&q, "1/s", out, outlen);
	{
		rat two = { 693147181, 1000000000LL };
		if ((rc = kin_div(&q, &two, &third)) != 0)
			return rc;
		return kin_render_unit(&q, "s", out, outlen);
	}
}

static int solve_first_order_half(const char *const *args, char *out,
                                  size_t outlen)
{
	rat k;
	int rc;

	if ((rc = parse_rat(args[0], &k, NULL)) != 0)
		return rc;
	if (k.n <= 0)
		return -4;
	return solve_ln_first((const char *const[]){ "2", "1", args[0] },
	                      out, outlen, 2);
}

static int solve_second_order_conc(const char *const *args, char *out,
                                   size_t outlen)
{
	rat c0, k, t, inv, kt, sum, one = { 1, 1 }, q;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &k, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &t, NULL)) != 0)
		return rc;
	if (c0.n <= 0 || k.n < 0 || t.n < 0)
		return -4;
	if ((rc = kin_div(&inv, &one, &c0)) != 0 ||
	    (rc = kin_mul(&kt, &k, &t)) != 0 ||
	    (rc = kin_addsub(&sum, &inv, &kt, 0)) != 0 ||
	    (rc = kin_div(&q, &one, &sum)) != 0)
		return rc;
	return kin_render_unit(&q, "M", out, outlen);
}

static int solve_second_order_half(const char *const *args, char *out,
                                   size_t outlen)
{
	rat c0, k, p, one = { 1, 1 }, q;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &k, NULL)) != 0)
		return rc;
	if (c0.n <= 0 || k.n <= 0)
		return -4;
	if ((rc = kin_mul(&p, &k, &c0)) != 0 ||
	    (rc = kin_div(&q, &one, &p)) != 0)
		return rc;
	return kin_render_unit(&q, "s", out, outlen);
}

static int solve_second_order_k(const char *const *args, char *out,
                                size_t outlen)
{
	rat c0, ct, t, i0, it, diff, q;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ct, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &t, NULL)) != 0)
		return rc;
	if (c0.n <= 0 || ct.n <= 0 || t.n <= 0)
		return -4;
	if ((rc = kin_div(&i0, &(rat){ 1, 1 }, &c0)) != 0 ||
	    (rc = kin_div(&it, &(rat){ 1, 1 }, &ct)) != 0 ||
	    (rc = kin_addsub(&diff, &it, &i0, 1)) != 0 ||
	    (rc = kin_div(&q, &diff, &t)) != 0)
		return rc;
	return kin_render_unit(&q, "L/(mol s)", out, outlen);
}

static int solve_second_order_time(const char *const *args, char *out,
                                   size_t outlen)
{
	rat c0, ct, k, i0, it, diff, q;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ct, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &k, NULL)) != 0)
		return rc;
	if (c0.n <= 0 || ct.n <= 0 || k.n <= 0)
		return -4;
	if ((rc = kin_div(&i0, &(rat){ 1, 1 }, &c0)) != 0 ||
	    (rc = kin_div(&it, &(rat){ 1, 1 }, &ct)) != 0 ||
	    (rc = kin_addsub(&diff, &it, &i0, 1)) != 0 ||
	    (rc = kin_div(&q, &diff, &k)) != 0)
		return rc;
	return kin_render_unit(&q, "s", out, outlen);
}

static int solve_zero_order_conc(const char *const *args, char *out,
                                 size_t outlen)
{
	rat c0, k, t, kt, q;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &k, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &t, NULL)) != 0)
		return rc;
	if (c0.n < 0 || k.n < 0 || t.n < 0)
		return -4;
	if ((rc = kin_mul(&kt, &k, &t)) != 0 ||
	    (rc = kin_addsub(&q, &c0, &kt, 1)) != 0)
		return rc;
	return kin_render_unit(&q, "M", out, outlen);
}

static int solve_zero_order_half(const char *const *args, char *out,
                                 size_t outlen)
{
	rat c0, k, p, q;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &k, NULL)) != 0)
		return rc;
	if (c0.n <= 0 || k.n <= 0)
		return -4;
	if ((rc = kin_mul(&p, &k, &(rat){ 2, 1 })) != 0 ||
	    (rc = kin_div(&q, &c0, &p)) != 0)
		return rc;
	return kin_render_unit(&q, "s", out, outlen);
}

static int solve_zero_order_k(const char *const *args, char *out,
                              size_t outlen)
{
	rat c0, ct, t, diff, q;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ct, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &t, NULL)) != 0)
		return rc;
	if (t.n <= 0)
		return -4;
	if ((rc = kin_addsub(&diff, &c0, &ct, 1)) != 0 ||
	    (rc = kin_div(&q, &diff, &t)) != 0)
		return rc;
	return kin_render_unit(&q, "M/s", out, outlen);
}

static int solve_zero_order_time(const char *const *args, char *out,
                                 size_t outlen)
{
	rat c0, ct, k, diff, q;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ct, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &k, NULL)) != 0)
		return rc;
	if (k.n <= 0)
		return -4;
	if ((rc = kin_addsub(&diff, &c0, &ct, 1)) != 0 ||
	    (rc = kin_div(&q, &diff, &k)) != 0)
		return rc;
	return kin_render_unit(&q, "s", out, outlen);
}

static int solve_order_from_half_life(const char *const *args, char *out,
                                      size_t outlen)
{
	rat t1, c1, t2, c2;
	long long lt, lc, num;
	int rc;

	if ((rc = parse_rat(args[0], &t1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &c1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &t2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &c2, NULL)) != 0)
		return rc;
	if (t1.n <= 0 || t2.n <= 0 || c1.n <= 0 || c2.n <= 0)
		return -4;
	lt = kin_ln_ratio9(&t2, &t1, &rc);
	if (rc != 0)
		return rc;
	lc = kin_ln_ratio9(&c2, &c1, &rc);
	if (rc != 0 || lc == 0)
		return rc != 0 ? rc : -4;
	if (lc < 0) {
		lc = -lc;
		lt = -lt;
	}
	num = lc - lt;
	return dec4_render(num, lc, out, outlen);
}

static int solve_arrhenius_ea(const char *const *args, char *out,
                              size_t outlen)
{
	rat k1, k2, T1, T2, diff, tp, ratio, q;
	long long l9, l6;
	int rc;

	if ((rc = parse_rat(args[0], &k1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &k2, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &T1, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &T2, NULL)) != 0)
		return rc;
	if (k1.n <= 0 || k2.n <= 0 || T1.n <= 0 || T2.n <= 0)
		return -4;
	if ((rc = kin_addsub(&diff, &T2, &T1, 1)) != 0)
		return rc;
	if (diff.n == 0)
		return -4;
	l9 = kin_ln_ratio9(&k2, &k1, &rc);
	if (rc != 0)
		return rc;
	l6 = div_round(l9, 1000);
	if ((rc = kin_mul(&tp, &T1, &T2)) != 0 ||
	    (rc = kin_div(&ratio, &tp, &diff)) != 0)
		return rc;
	q.n = l6;
	q.d = 1;
	if ((rc = kin_mul(&q, &q, &(rat){ 8314, 1 })) != 0 ||
	    (rc = kin_mul(&q, &q, &ratio)) != 0 ||
	    (rc = kin_mul(&q, &q, &(rat){ 1, 1000000000000LL })) != 0)
		return rc;
	return kin_render_unit(&q, "kJ/mol", out, outlen);
}

static int solve_arrhenius_k2(const char *const *args, char *out,
                              size_t outlen)
{
	rat k1, ea, T1, T2, conv, diff, tp, ratio, x;
	long long x9, e9;
	int rc;

	if ((rc = parse_rat(args[0], &k1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ea, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &T1, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &T2, NULL)) != 0)
		return rc;
	if (k1.n <= 0 || T1.n <= 0 || T2.n <= 0)
		return -4;
	conv.n = 500000;
	conv.d = 4157;
	if ((rc = kin_mul(&x, &ea, &conv)) != 0 ||
	    (rc = kin_addsub(&diff, &T2, &T1, 1)) != 0 ||
	    (rc = kin_mul(&tp, &T1, &T2)) != 0 ||
	    (rc = kin_div(&ratio, &diff, &tp)) != 0 ||
	    (rc = kin_mul(&x, &x, &ratio)) != 0)
		return rc;
	if ((rc = kin_scale_1e9(&x, &x9)) != 0)
		return rc;
	e9 = exp_9(x9, &rc);
	if (rc != 0)
		return rc;
	if ((rc = kin_mul(&x, &k1, &(rat){ e9, 1000000000LL })) != 0)
		return rc;
	return kin_render_unit(&x, "1/s", out, outlen);
}

static int solve_arrhenius_k(const char *const *args, char *out,
                             size_t outlen, int with_a)
{
	rat a_or_one, ea, T, conv, x, q;
	long long x9, e9;
	int rc;

	if (with_a) {
		if ((rc = parse_rat(args[0], &a_or_one, NULL)) != 0 ||
		    (rc = parse_rat(args[1], &ea, NULL)) != 0 ||
		    (rc = parse_rat(args[2], &T, NULL)) != 0)
			return rc;
		if (a_or_one.n <= 0)
			return -4;
	} else {
		a_or_one.n = 1;
		a_or_one.d = 1;
		if ((rc = parse_rat(args[0], &ea, NULL)) != 0 ||
		    (rc = parse_rat(args[1], &T, NULL)) != 0)
			return rc;
	}
	if (T.n <= 0)
		return -4;
	conv.n = 500000;
	conv.d = 4157;
	if ((rc = kin_mul(&x, &ea, &conv)) != 0 ||
	    (rc = kin_div(&x, &x, &T)) != 0)
		return rc;
	x.n = -x.n;
	if ((rc = kin_scale_1e9(&x, &x9)) != 0)
		return rc;
	e9 = exp_9(x9, &rc);
	if (rc != 0)
		return rc;
	if ((rc = kin_mul(&q, &a_or_one, &(rat){ e9, 1000000000LL })) != 0)
		return rc;
	return kin_render_unit(&q, with_a ? "1/s" : NULL, out, outlen);
}

static int solve_ea_from_slope(const char *const *args, char *out,
                               size_t outlen)
{
	rat slope, q;
	int rc;

	if ((rc = parse_rat(args[0], &slope, NULL)) != 0)
		return rc;
	slope.n = -slope.n;
	if ((rc = kin_mul(&q, &slope, &(rat){ 8314, 1000000 })) != 0)
		return rc;
	return kin_render_unit(&q, "kJ/mol", out, outlen);
}

static int solve_profile_enthalpy(const char *const *args, char *out,
                                  size_t outlen)
{
	rat fwd, rev, q;
	int rc;

	if ((rc = parse_rat(args[0], &fwd, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &rev, NULL)) != 0)
		return rc;
	if ((rc = kin_addsub(&q, &fwd, &rev, 1)) != 0)
		return rc;
	return kin_render_unit(&q, "kJ/mol", out, outlen);
}

static int solve_avg_atomic_mass(const char *const *args, char *out,
                                 size_t outlen)
{
	rat m1, a1, m2, a2, p1, p2, sum, hundred = { 100, 1 }, q;
	int rc;

	if ((rc = parse_rat(args[0], &m1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &a1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &m2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &a2, NULL)) != 0)
		return rc;
	if ((rc = kin_mul(&p1, &m1, &a1)) != 0 ||
	    (rc = kin_mul(&p2, &m2, &a2)) != 0 ||
	    (rc = kin_addsub(&sum, &p1, &p2, 0)) != 0 ||
	    (rc = kin_div(&q, &sum, &hundred)) != 0)
		return rc;
	return kin_render_unit(&q, "amu", out, outlen);
}

static int solve_effective_nuclear_charge(const char *const *args, char *out,
                                          size_t outlen)
{
	rat z, s, q;
	int rc;

	if ((rc = parse_rat(args[0], &z, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &s, NULL)) != 0)
		return rc;
	if ((rc = kin_addsub(&q, &z, &s, 1)) != 0)
		return rc;
	return kin_render_unit(&q, NULL, out, outlen);
}

static int solve_formal_charge(const char *const *args, char *out,
                               size_t outlen)
{
	rat v, nb, b, q;
	int rc;

	if ((rc = parse_rat(args[0], &v, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &nb, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &b, NULL)) != 0)
		return rc;
	if ((rc = kin_addsub(&q, &v, &nb, 1)) != 0 ||
	    (rc = kin_addsub(&q, &q, &b, 1)) != 0)
		return rc;
	return kin_render_unit(&q, NULL, out, outlen);
}

static int solve_bond_order(const char *const *args, char *out,
                            size_t outlen)
{
	rat b, a, d, q;
	int rc;

	if ((rc = parse_rat(args[0], &b, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &a, NULL)) != 0)
		return rc;
	if ((rc = kin_addsub(&d, &b, &a, 1)) != 0 ||
	    (rc = kin_div(&q, &d, &(rat){ 2, 1 })) != 0)
		return rc;
	return kin_render_unit(&q, NULL, out, outlen);
}

static int solve_unit_cell_density(const char *const *args, char *out,
                                   size_t outlen)
{
	rat z, mm, edge, p, den, num, q;
	int rc;

	if ((rc = parse_rat(args[0], &z, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &mm, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &edge, NULL)) != 0)
		return rc;
	if (edge.n <= 0)
		return -4;
	if ((rc = kin_pow(&p, &edge, 3)) != 0 ||
	    (rc = kin_mul(&den, &p, &(rat){ 3011, 1 })) != 0 ||
	    (rc = kin_mul(&num, &z, &mm)) != 0 ||
	    (rc = kin_mul(&num, &num, &(rat){ 5000000000LL, 1 })) != 0 ||
	    (rc = kin_div(&q, &num, &den)) != 0)
		return rc;
	return kin_render_unit(&q, "g/cm^3", out, outlen);
}

static int solve_graham_effusion(const char *const *args, char *out,
                                 size_t outlen)
{
	rat m1, m2, r;
	long long root;
	int rc;

	if ((rc = parse_rat(args[0], &m1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &m2, NULL)) != 0)
		return rc;
	if (m1.n <= 0 || m2.n <= 0)
		return -4;
	if ((rc = kin_div(&r, &m2, &m1)) != 0)
		return rc;
	if (r.n <= 0 || r.n > 8000000LL)
		return -4;
	root = (long long)isqrt64((unsigned long long)(r.n * 1000000000000LL / r.d));
	return dec4_render(root, 1000000, out, outlen);
}

static int solve_van_der_waals(const char *const *args, char *out,
                               size_t outlen)
{
	rat n, V, T, a, b, nb, vden, nrt, t1, n2, v2, t2, an2, q;
	int rc;

	if ((rc = parse_rat(args[0], &n, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &V, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &T, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &a, NULL)) != 0 ||
	    (rc = parse_rat(args[4], &b, NULL)) != 0)
		return rc;
	if (V.n <= 0)
		return -4;
	if ((rc = kin_mul(&nb, &n, &b)) != 0 ||
	    (rc = kin_addsub(&vden, &V, &nb, 1)) != 0 || vden.n <= 0)
		return rc != 0 ? rc : -4;
	if ((rc = kin_mul(&nrt, &n, &(rat){ 4103, 50000 })) != 0 ||
	    (rc = kin_mul(&nrt, &nrt, &T)) != 0 ||
	    (rc = kin_div(&t1, &nrt, &vden)) != 0)
		return rc;
	if ((rc = kin_pow(&n2, &n, 2)) != 0 ||
	    (rc = kin_pow(&v2, &V, 2)) != 0 ||
	    (rc = kin_mul(&an2, &a, &n2)) != 0 ||
	    (rc = kin_div(&t2, &an2, &v2)) != 0 ||
	    (rc = kin_addsub(&q, &t1, &t2, 1)) != 0)
		return rc;
	return kin_render_unit(&q, "atm", out, outlen);
}

static int solve_heating_curve_energy(const char *const *args, char *out,
                                      size_t outlen)
{
	rat m, c, dT, L, p, q;
	int rc;

	if ((rc = parse_rat(args[0], &m, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &c, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &dT, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &L, NULL)) != 0)
		return rc;
	if ((rc = kin_mul(&p, &m, &c)) != 0 ||
	    (rc = kin_mul(&p, &p, &dT)) != 0 ||
	    (rc = kin_mul(&q, &m, &L)) != 0 ||
	    (rc = kin_addsub(&q, &p, &q, 0)) != 0)
		return rc;
	return kin_render_unit(&q, "J", out, outlen);
}

static int solve_titration_volume(const char *const *args, char *out,
                                  size_t outlen)
{
	rat ca, va, cb, ratio, p, q;
	int rc;

	if ((rc = parse_rat(args[0], &ca, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &va, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &cb, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &ratio, NULL)) != 0)
		return rc;
	if (cb.n <= 0)
		return -4;
	if ((rc = kin_mul(&p, &ca, &va)) != 0 ||
	    (rc = kin_mul(&p, &p, &ratio)) != 0 ||
	    (rc = kin_div(&q, &p, &cb)) != 0)
		return rc;
	return kin_render_unit(&q, "mL", out, outlen);
}

static int solve_electrons_transferred(const char *const *args, char *out,
                                       size_t outlen)
{
	rat i0, f0, atoms, d, q;
	int rc;

	if ((rc = parse_rat(args[0], &i0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &f0, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &atoms, NULL)) != 0)
		return rc;
	if ((rc = kin_addsub(&d, &f0, &i0, 1)) != 0)
		return rc;
	if (d.n < 0)
		d.n = -d.n;
	if ((rc = kin_mul(&q, &d, &atoms)) != 0)
		return rc;
	return kin_render_unit(&q, NULL, out, outlen);
}

static int solve_hess_law(const char *const *args, char *out, size_t outlen)
{
	rat dh1, f1, dh2, f2, p1, p2, q;
	int rc;

	if ((rc = parse_rat(args[0], &dh1, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &f1, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &dh2, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &f2, NULL)) != 0)
		return rc;
	if ((rc = kin_mul(&p1, &dh1, &f1)) != 0 ||
	    (rc = kin_mul(&p2, &dh2, &f2)) != 0 ||
	    (rc = kin_addsub(&q, &p1, &p2, 0)) != 0)
		return rc;
	return kin_render_unit(&q, "kJ/mol", out, outlen);
}

static int solve_bond_enthalpy(const char *const *args, char *out,
                               size_t outlen)
{
	rat broken, formed, q;
	int rc;

	if ((rc = parse_rat(args[0], &broken, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &formed, NULL)) != 0)
		return rc;
	if ((rc = kin_addsub(&q, &broken, &formed, 1)) != 0)
		return rc;
	return kin_render_unit(&q, "kJ/mol", out, outlen);
}

static int solve_reaction_enthalpy_formation(const char *const *args,
                                             char *out, size_t outlen)
{
	rat ps, rs, q;
	int rc;

	if ((rc = parse_rat(args[0], &ps, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &rs, NULL)) != 0)
		return rc;
	if ((rc = kin_addsub(&q, &ps, &rs, 1)) != 0)
		return rc;
	return kin_render_unit(&q, "kJ/mol", out, outlen);
}

static int solve_reaction_quotient(const char *const *args, char *out,
                                   size_t outlen)
{
	rat prod, react, cp_r, cr_r, p, r, q;
	int rc, cp, cr;

	if ((rc = parse_rat(args[0], &prod, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &react, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &cp_r, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &cr_r, NULL)) != 0)
		return rc;
	if ((rc = kin_int_arg(&cp_r, 0, 4, &cp)) != 0 ||
	    (rc = kin_int_arg(&cr_r, 0, 4, &cr)) != 0 || react.n <= 0)
		return rc != 0 ? rc : -4;
	if ((rc = kin_pow(&p, &prod, cp)) != 0 ||
	    (rc = kin_pow(&r, &react, cr)) != 0 ||
	    (rc = kin_div(&q, &p, &r)) != 0)
		return rc;
	return kin_render_unit(&q, NULL, out, outlen);
}

static int solve_kp_from_pressures(const char *const *args, char *out,
                                   size_t outlen)
{
	rat initial, product, coef_r, left, p, q;
	int rc, c;

	if ((rc = parse_rat(args[0], &initial, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &product, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &coef_r, NULL)) != 0)
		return rc;
	if ((rc = kin_int_arg(&coef_r, 1, 4, &c)) != 0)
		return rc;
	if ((rc = kin_mul(&p, &coef_r, &product)) != 0 ||
	    (rc = kin_addsub(&left, &initial, &p, 1)) != 0 || left.n <= 0)
		return rc != 0 ? rc : -4;
	if ((rc = kin_pow(&p, &left, c)) != 0 ||
	    (rc = kin_div(&q, &product, &p)) != 0)
		return rc;
	return kin_render_unit(&q, NULL, out, outlen);
}

static int solve_weak_acid_ph(const char *const *args, char *out,
                              size_t outlen)
{
	rat c0, ka, p;
	long long l;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &ka, NULL)) != 0)
		return rc;
	if (c0.n <= 0 || ka.n <= 0)
		return -4;
	if ((rc = kin_mul(&p, &ka, &c0)) != 0)
		return rc;
	l = kin_log10_rat9(&p, &rc);
	if (rc != 0)
		return rc;
	return dec4_render(-l, 2000000000LL, out, outlen);
}

static int solve_weak_base_ph(const char *const *args, char *out,
                              size_t outlen)
{
	rat c0, kb, p;
	long long l;
	int rc;

	if ((rc = parse_rat(args[0], &c0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &kb, NULL)) != 0)
		return rc;
	if (c0.n <= 0 || kb.n <= 0)
		return -4;
	if ((rc = kin_mul(&p, &kb, &c0)) != 0)
		return rc;
	l = kin_log10_rat9(&p, &rc);
	if (rc != 0)
		return rc;
	return dec4_render(28000000000LL + l, 2000000000LL, out, outlen);
}

static int solve_pka_pkb(const char *const *args, char *out, size_t outlen)
{
	rat pka, q;
	int rc;

	if ((rc = parse_rat(args[0], &pka, NULL)) != 0)
		return rc;
	if ((rc = kin_addsub(&q, &(rat){ 14, 1 }, &pka, 1)) != 0)
		return rc;
	return kin_render_unit(&q, NULL, out, outlen);
}

static int solve_entropy_reaction(const char *const *args, char *out,
                                  size_t outlen)
{
	rat ps, rs, q;
	int rc;

	if ((rc = parse_rat(args[0], &ps, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &rs, NULL)) != 0)
		return rc;
	if ((rc = kin_addsub(&q, &ps, &rs, 1)) != 0)
		return rc;
	return kin_render_unit(&q, "J/(mol K)", out, outlen);
}

static int solve_gibbs_from_k(const char *const *args, char *out,
                              size_t outlen)
{
	rat T, K, q;
	long long l9, l6;
	int rc;

	if ((rc = parse_rat(args[0], &T, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &K, NULL)) != 0)
		return rc;
	if (T.n <= 0 || K.n <= 0)
		return -4;
	l9 = kin_ln_ratio9(&K, &(rat){ 1, 1 }, &rc);
	if (rc != 0)
		return rc;
	l6 = div_round(l9, 1000);
	q.n = -l6;
	q.d = 1;
	if ((rc = kin_mul(&q, &q, &(rat){ 8314, 1 })) != 0 ||
	    (rc = kin_mul(&q, &q, &T)) != 0 ||
	    (rc = kin_mul(&q, &q, &(rat){ 1, 1000000000000LL })) != 0)
		return rc;
	return kin_render_unit(&q, "kJ/mol", out, outlen);
}

static int solve_k_from_gibbs(const char *const *args, char *out,
                              size_t outlen)
{
	rat dg, T, x;
	long long x9, e9;
	int rc;

	if ((rc = parse_rat(args[0], &dg, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &T, NULL)) != 0)
		return rc;
	if (T.n <= 0)
		return -4;
	if ((rc = kin_mul(&x, &dg, &(rat){ 500000, 4157 })) != 0 ||
	    (rc = kin_div(&x, &x, &T)) != 0)
		return rc;
	x.n = -x.n;
	if ((rc = kin_scale_1e9(&x, &x9)) != 0)
		return rc;
	e9 = exp_9(x9, &rc);
	if (rc != 0)
		return rc;
	return kin_render_unit(&(rat){ e9, 1000000000LL }, NULL, out, outlen);
}

static int solve_nernst(const char *const *args, char *out, size_t outlen)
{
	rat e0, n, Q, term, q;
	long long l;
	int rc;

	if ((rc = parse_rat(args[0], &e0, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &n, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &Q, NULL)) != 0)
		return rc;
	if (n.n <= 0 || Q.n <= 0)
		return -4;
	l = kin_log10_rat9(&Q, &rc);
	if (rc != 0)
		return rc;
	term.n = l;
	term.d = 1000000000LL;
	if ((rc = kin_mul(&term, &term, &(rat){ 592, 10000 })) != 0 ||
	    (rc = kin_div(&term, &term, &n)) != 0 ||
	    (rc = kin_addsub(&q, &e0, &term, 1)) != 0)
		return rc;
	return kin_render_unit(&q, "V", out, outlen);
}

static int solve_gibbs_cell(const char *const *args, char *out,
                            size_t outlen)
{
	rat n, E, q;
	int rc;

	if ((rc = parse_rat(args[0], &n, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &E, NULL)) != 0)
		return rc;
	if ((rc = kin_mul(&q, &n, &(rat){ 96485, 1 })) != 0 ||
	    (rc = kin_mul(&q, &q, &E)) != 0 ||
	    (rc = kin_div(&q, &q, &(rat){ 1000, 1 })) != 0)
		return rc;
	q.n = -q.n;
	return kin_render_unit(&q, "kJ/mol", out, outlen);
}

static int solve_electrolysis_time(const char *const *args, char *out,
                                   size_t outlen)
{
	rat mass, mm, elec, cur, p, d, q;
	int rc;

	if ((rc = parse_rat(args[0], &mass, NULL)) != 0 ||
	    (rc = parse_rat(args[1], &mm, NULL)) != 0 ||
	    (rc = parse_rat(args[2], &elec, NULL)) != 0 ||
	    (rc = parse_rat(args[3], &cur, NULL)) != 0)
		return rc;
	if (mm.n <= 0 || elec.n <= 0 || cur.n <= 0)
		return -4;
	if ((rc = kin_mul(&p, &mass, &elec)) != 0 ||
	    (rc = kin_mul(&p, &p, &(rat){ 96485, 1 })) != 0 ||
	    (rc = kin_mul(&d, &mm, &cur)) != 0 ||
	    (rc = kin_div(&q, &p, &d)) != 0)
		return rc;
	return kin_render_unit(&q, "s", out, outlen);
}

int solvers_chem_solve(const char *name, const char *const *args,
                       int nargs, char *out, size_t outlen)
{
	int rc;

	if (strcmp(name, "moles") == 0) {
		if (nargs == 2)
			rc = solve_moles(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "dilution") == 0) {
		if (nargs == 3)
			rc = solve_dilution(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "gas_p") == 0) {
		if (nargs == 3)
			rc = solve_gasp(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "molarity") == 0) {
		if (nargs == 2)
			rc = solve_molarity(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "ph") == 0) {
		if (nargs == 1)
			rc = solve_ph(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "poh") == 0) {
		if (nargs == 1)
			rc = solve_poh(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "ph_from_poh") == 0) {
		if (nargs == 1)
			rc = solve_ph_from_poh(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "percent_yield") == 0) {
		if (nargs == 2)
			rc = solve_percent_yield(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "boyles") == 0) {
		if (nargs == 3)
			rc = solve_boyles(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "charles") == 0) {
		if (nargs == 3)
			rc = solve_charles(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "combined_gas") == 0) {
		if (nargs == 5)
			rc = solve_combined_gas(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "density") == 0) {
		if (nargs == 2)
			rc = solve_density(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "stoichiometry") == 0) {
		if (nargs == 2)
			rc = solve_stoichiometry(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "dilution_v1") == 0) {
		if (nargs == 3)
			rc = solve_dilution_v1(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "molality") == 0) {
		if (nargs == 2)
			rc = solve_molality(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "h_from_ph") == 0) {
		if (nargs == 1)
			rc = solve_h_from_ph(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "buffer_ph") == 0) {
		if (nargs == 3)
			rc = solve_buffer_ph(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "calorimetry_mass") == 0) {
		if (nargs == 3)
			rc = solve_calorimetry_mass(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "calorimetry_c") == 0) {
		if (nargs == 3)
			rc = solve_calorimetry_c(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "latent_heat") == 0) {
		if (nargs == 2)
			rc = solve_latent_heat(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "first_law") == 0) {
		if (nargs == 2)
			rc = solve_first_law(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "gibbs") == 0) {
		if (nargs == 3)
			rc = solve_gibbs(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "carnot") == 0) {
		if (nargs == 2)
			rc = solve_carnot(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "mass_percent") == 0) {
		if (nargs == 2)
			rc = solve_mass_percent(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "stoich_mass") == 0) {
		if (nargs == 4)
			rc = solve_stoich_mass(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "mole_fraction") == 0) {
		if (nargs == 2)
			rc = solve_mole_fraction(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "kc_from_conc") == 0) {
		if (nargs == 3)
			rc = solve_kc_from_conc(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "avg_rate") == 0) {
		if (nargs == 2)
			rc = solve_avg_rate(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "limiting_moles") == 0) {
		if (nargs == 4)
			rc = solve_limiting_moles(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "heat_reaction") == 0) {
		if (nargs == 2)
			rc = solve_heat_reaction(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "partial_pressure") == 0) {
		if (nargs == 3)
			rc = solve_partial_pressure(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "cell_potential") == 0) {
		if (nargs == 2)
			rc = solve_cell_potential(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "ksp_from_solubility") == 0) {
		if (nargs == 3)
			rc = solve_ksp_from_solubility(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "beer_lambert") == 0) {
		if (nargs == 3)
			rc = solve_beer_lambert(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "atoms_from_mass") == 0) {
		if (nargs == 2)
			rc = solve_atoms_from_mass(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "wavelength_from_frequency") == 0) {
		if (nargs == 1)
			rc = solve_wavelength_from_frequency(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "percent_dissociation") == 0) {
		if (nargs == 2)
			rc = solve_percent_dissociation(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "mixing_concentration") == 0) {
		if (nargs == 4)
			rc = solve_mixing_concentration(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "hydrate_water") == 0) {
		if (nargs == 4)
			rc = solve_hydrate_water(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "faraday_deposit") == 0) {
		if (nargs == 3)
			rc = solve_faraday_deposit(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "rate_factor") == 0) {
		if (nargs == 4)
			rc = solve_rate_factor(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "excess_concentration") == 0) {
		if (nargs == 4)
			rc = solve_excess_concentration(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "excess_moles") == 0) {
		if (nargs == 4)
			rc = solve_excess_moles(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "ions_from_mixture") == 0) {
		if (nargs == 4)
			rc = solve_ions_from_mixture(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "ion_from_ksp") == 0) {
		if (nargs == 3)
			rc = solve_ion_from_ksp(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "kc_from_ice") == 0) {
		if (nargs == 3)
			rc = solve_kc_from_ice(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "min_of") == 0) {
		if (nargs == 2)
			rc = solve_min_of(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "moles_from_molarity") == 0) {
		if (nargs == 2)
			rc = solve_moles_from_molarity(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "mass_from_molarity") == 0) {
		if (nargs == 3)
			rc = solve_mass_from_molarity(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "gas_mixture_pressure") == 0) {
		if (nargs == 3)
			rc = solve_gas_mixture_pressure(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "mixture_final_temperature") == 0) {
		if (nargs == 4)
			rc = solve_mixture_final_temperature(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "stoich_volume_gas") == 0) {
		if (nargs == 2)
			rc = solve_stoich_volume_gas(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "mass_from_percent_composition") == 0) {
		if (nargs == 2)
			rc = solve_mass_from_percent_composition(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "ph_of_water") == 0) {
		if (nargs == 1)
			rc = solve_ph_of_water(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "vsepr_bond_angle") == 0) {
		if (nargs == 2)
			rc = solve_vsepr_bond_angle(args, out, outlen);
		else
			rc = -2;
	} else if (strcmp(name, "stoich_rate") == 0) {
		rc = nargs == 3 ? solve_stoich_rate(args, out, outlen) : -2;
	} else if (strcmp(name, "avg_rate_coeff") == 0) {
		rc = nargs == 3 ? solve_avg_rate_coeff(args, out, outlen) : -2;
	} else if (strcmp(name, "order_from_rates") == 0) {
		rc = nargs == 4 ? solve_order_from_rates(args, out, outlen) : -2;
	} else if (strcmp(name, "order_from_factor") == 0) {
		rc = nargs == 2 ? solve_order_from_factor(args, out, outlen) : -2;
	} else if (strcmp(name, "rate_law_rate") == 0) {
		rc = nargs == 5 ? solve_rate_law(args, out, outlen, 0) : -2;
	} else if (strcmp(name, "rate_constant") == 0) {
		rc = nargs == 5 ? solve_rate_law(args, out, outlen, 1) : -2;
	} else if (strcmp(name, "elementary_rate") == 0) {
		rc = nargs == 3 ? solve_elementary_rate(args, out, outlen) : -2;
	} else if (strcmp(name, "first_order_conc") == 0) {
		rc = nargs == 3 ? solve_first_order_conc(args, out, outlen) : -2;
	} else if (strcmp(name, "first_order_time") == 0) {
		rc = nargs == 3 ? solve_ln_first(args, out, outlen, 0) : -2;
	} else if (strcmp(name, "first_order_k") == 0) {
		rc = nargs == 3 ? solve_ln_first(args, out, outlen, 1) : -2;
	} else if (strcmp(name, "first_order_half") == 0) {
		rc = nargs == 1 ? solve_first_order_half(args, out, outlen) : -2;
	} else if (strcmp(name, "second_order_conc") == 0) {
		rc = nargs == 3 ? solve_second_order_conc(args, out, outlen) : -2;
	} else if (strcmp(name, "second_order_half") == 0) {
		rc = nargs == 2 ? solve_second_order_half(args, out, outlen) : -2;
	} else if (strcmp(name, "second_order_k") == 0) {
		rc = nargs == 3 ? solve_second_order_k(args, out, outlen) : -2;
	} else if (strcmp(name, "second_order_time") == 0) {
		rc = nargs == 3 ? solve_second_order_time(args, out, outlen) : -2;
	} else if (strcmp(name, "zero_order_conc") == 0) {
		rc = nargs == 3 ? solve_zero_order_conc(args, out, outlen) : -2;
	} else if (strcmp(name, "zero_order_half") == 0) {
		rc = nargs == 2 ? solve_zero_order_half(args, out, outlen) : -2;
	} else if (strcmp(name, "zero_order_k") == 0) {
		rc = nargs == 3 ? solve_zero_order_k(args, out, outlen) : -2;
	} else if (strcmp(name, "zero_order_time") == 0) {
		rc = nargs == 3 ? solve_zero_order_time(args, out, outlen) : -2;
	} else if (strcmp(name, "order_from_half_life") == 0) {
		rc = nargs == 4 ? solve_order_from_half_life(args, out, outlen) : -2;
	} else if (strcmp(name, "arrhenius_ea") == 0) {
		rc = nargs == 4 ? solve_arrhenius_ea(args, out, outlen) : -2;
	} else if (strcmp(name, "arrhenius_k2") == 0) {
		rc = nargs == 4 ? solve_arrhenius_k2(args, out, outlen) : -2;
	} else if (strcmp(name, "arrhenius_k") == 0) {
		rc = nargs == 3 ? solve_arrhenius_k(args, out, outlen, 1) : -2;
	} else if (strcmp(name, "arrhenius_fraction") == 0) {
		rc = nargs == 2 ? solve_arrhenius_k(args, out, outlen, 0) : -2;
	} else if (strcmp(name, "ea_from_slope") == 0) {
		rc = nargs == 1 ? solve_ea_from_slope(args, out, outlen) : -2;
	} else if (strcmp(name, "profile_enthalpy") == 0) {
		rc = nargs == 2 ? solve_profile_enthalpy(args, out, outlen) : -2;
	} else if (strcmp(name, "avg_atomic_mass") == 0) {
		rc = nargs == 4 ? solve_avg_atomic_mass(args, out, outlen) : -2;
	} else if (strcmp(name, "effective_nuclear_charge") == 0) {
		rc = nargs == 2 ? solve_effective_nuclear_charge(args, out, outlen) : -2;
	} else if (strcmp(name, "formal_charge") == 0) {
		rc = nargs == 3 ? solve_formal_charge(args, out, outlen) : -2;
	} else if (strcmp(name, "bond_order") == 0) {
		rc = nargs == 2 ? solve_bond_order(args, out, outlen) : -2;
	} else if (strcmp(name, "unit_cell_density") == 0) {
		rc = nargs == 3 ? solve_unit_cell_density(args, out, outlen) : -2;
	} else if (strcmp(name, "graham_effusion") == 0) {
		rc = nargs == 2 ? solve_graham_effusion(args, out, outlen) : -2;
	} else if (strcmp(name, "van_der_waals") == 0) {
		rc = nargs == 5 ? solve_van_der_waals(args, out, outlen) : -2;
	} else if (strcmp(name, "heating_curve_energy") == 0) {
		rc = nargs == 4 ? solve_heating_curve_energy(args, out, outlen) : -2;
	} else if (strcmp(name, "titration_volume") == 0) {
		rc = nargs == 4 ? solve_titration_volume(args, out, outlen) : -2;
	} else if (strcmp(name, "electrons_transferred") == 0) {
		rc = nargs == 3 ? solve_electrons_transferred(args, out, outlen) : -2;
	} else if (strcmp(name, "hess_law") == 0) {
		rc = nargs == 4 ? solve_hess_law(args, out, outlen) : -2;
	} else if (strcmp(name, "bond_enthalpy") == 0) {
		rc = nargs == 2 ? solve_bond_enthalpy(args, out, outlen) : -2;
	} else if (strcmp(name, "reaction_enthalpy_formation") == 0) {
		rc = nargs == 2 ? solve_reaction_enthalpy_formation(args, out, outlen) : -2;
	} else if (strcmp(name, "reaction_quotient") == 0) {
		rc = nargs == 4 ? solve_reaction_quotient(args, out, outlen) : -2;
	} else if (strcmp(name, "kp_from_pressures") == 0) {
		rc = nargs == 3 ? solve_kp_from_pressures(args, out, outlen) : -2;
	} else if (strcmp(name, "weak_acid_ph") == 0) {
		rc = nargs == 2 ? solve_weak_acid_ph(args, out, outlen) : -2;
	} else if (strcmp(name, "weak_base_ph") == 0) {
		rc = nargs == 2 ? solve_weak_base_ph(args, out, outlen) : -2;
	} else if (strcmp(name, "pka_pkb") == 0) {
		rc = nargs == 1 ? solve_pka_pkb(args, out, outlen) : -2;
	} else if (strcmp(name, "entropy_reaction") == 0) {
		rc = nargs == 2 ? solve_entropy_reaction(args, out, outlen) : -2;
	} else if (strcmp(name, "gibbs_from_k") == 0) {
		rc = nargs == 2 ? solve_gibbs_from_k(args, out, outlen) : -2;
	} else if (strcmp(name, "k_from_gibbs") == 0) {
		rc = nargs == 2 ? solve_k_from_gibbs(args, out, outlen) : -2;
	} else if (strcmp(name, "nernst") == 0) {
		rc = nargs == 3 ? solve_nernst(args, out, outlen) : -2;
	} else if (strcmp(name, "gibbs_cell") == 0) {
		rc = nargs == 2 ? solve_gibbs_cell(args, out, outlen) : -2;
	} else if (strcmp(name, "electrolysis_time") == 0) {
		rc = nargs == 4 ? solve_electrolysis_time(args, out, outlen) : -2;
	} else {
		return 0;
	}
	return rc == 0 ? 1 : rc;
}
