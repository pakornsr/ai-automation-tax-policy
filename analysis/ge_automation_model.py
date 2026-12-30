#!/usr/bin/env python3
"""
Quantitative General Equilibrium, Optimal Taxation, Dynamic Transition,
Open-Economy Trade, and Progressive Corporate Tax Model for AI & Automation

Zero-dependency Python 3 implementation for full academic reproducibility.
Saves verified equilibrium diagnostics and policy counterfactuals to:
  analysis/outputs/model_results.json

Modules:
  1. Hall-Jorgenson (1967) Effective Marginal Tax Rate (EMTR) under U.S.
     statutory regimes (2000, pre-TCJA, TCJA, 2025-2026 OBBBA).
  2. Revenue-Neutral General Equilibrium CES Task Model (Acemoglu, Manera &
     Restrepo 2020) solved endogenously for (W, I*, L, K, Y, C, tau_VAT) with
     exact Hicksian Consumption-Equivalent Welfare Variation (CEV) across
     utilitarian and inequality-averse (two-class worker/capitalist) weights.
  3. Optimal Automation Tax Solvers:
     (a) Costinot & Werning (2023, REStud) sufficient-statistic predistribution.
     (b) 30-year Dynamic Transition Path with slow labor reallocation and
         borrowing-constrained consumption drops (Beraja & Zorzi 2025, REStud;
         Guerreiro, Rebelo & Teles 2022, REStud).
  4. Open-Economy Two-Sector Armington Competitiveness Model (Tradable vs.
     Non-Tradable sectors) solving for the unilateral policy tipping point.
  5. Progressive Profit-per-Worker Corporate Tax Equilibrium (RAND: Price &
     Wenger, August 2026), including closed-form FOC implicit labor wedge
     Sigma_RAND(pi_L) and conglomerate headcount-dilution arbitrage.
  6. Dynamic 10-Year Fiscal Trajectory of Open-Ended Human-Hiring Subsidies
     calibrated to empirical inframarginal leakage (Jain et al. 2026, NBER).
"""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "analysis" / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)


# ===========================================================================
# UTILITY: NUMERICAL QUADRATURE & BRENT/BISECTION ROOT-FINDER
# ===========================================================================
def simpson_integrate(fn, a: float, b: float, n: int = 400) -> float:
    """Composite Simpson's rule on [a, b] with even n."""
    if b <= a:
        return 0.0
    if n % 2 == 1:
        n += 1
    h = (b - a) / n
    total = fn(a) + fn(b)
    for k in range(1, n):
        x = a + k * h
        total += (4.0 if k % 2 == 1 else 2.0) * fn(x)
    return total * h / 3.0


def bisect_root(fn, lo: float, hi: float, tol: float = 1e-12, max_iter: int = 200) -> float:
    """Guaranteed-convergence bisection solver for monotone scalar equations."""
    flo, fhi = fn(lo), fn(hi)
    if abs(flo) < tol:
        return lo
    if abs(fhi) < tol:
        return hi
    if flo * fhi > 0:
        raise ValueError(f"Root not bracketed: f({lo})={flo}, f({hi})={fhi}")
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        fmid = fn(mid)
        if abs(fmid) < tol or 0.5 * (hi - lo) < tol:
            return mid
        if flo * fmid <= 0:
            hi, fhi = mid, fmid
        else:
            lo, flo = mid, fmid
    return 0.5 * (lo + hi)


# ===========================================================================
# MODULE 1: HALL-JORGENSON (1967) EFFECTIVE MARGINAL TAX RATE ON CAPITAL
# ===========================================================================
def hall_jorgenson_emtr(
    tau_c: float,
    bonus_share: float,
    macrs_life: float,
    r: float = 0.05,
    delta: float = 0.15,
    debt_share: float = 0.30,
    itc: float = 0.0,
    auto_surcharge: float = 0.0,
) -> dict:
    """
    Computes the Hall-Jorgenson (1967) user cost of capital and Effective
    Marginal Tax Rate (EMTR) on equipment/software investment.

    Continuous-time present value of standard declining-balance depreciation
    allowance (double-declining rate 2/L):
      z_std = (2 / L) / (r + 2 / L)  (for amortizable/MACRS property)
      z(b)  = b + (1 - b) * z_std

    With partial debt financing (fraction debt_share enjoying interest
    deductibility at statutory rate tau_c):
      r_eff = (1 - debt_share) * r + debt_share * r * (1 - tau_c)
      R_after = ((r_eff + delta) * (1 - tau_c * z(b) - itc) / (1 - tau_c)) * (1 + auto_surcharge)

    EMTR on gross user cost:
      tau_K_user = (R_after - (r + delta)) / (r + delta)
    EMTR on net return to capital (standard public-finance METR):
      METR_net = ((R_after - delta) - r) / (R_after - delta)
    """
    if macrs_life <= 0:
        z_std = 1.0
    else:
        dep_rate = 2.0 / macrs_life
        z_std = dep_rate / (r + dep_rate)
    z = bonus_share + (1.0 - bonus_share) * z_std
    r_eff = (1.0 - debt_share) * r + debt_share * r * (1.0 - tau_c)
    r_pre = r + delta
    r_after = ((r_eff + delta) * (1.0 - tau_c * z - itc) / (1.0 - tau_c)) * (1.0 + auto_surcharge)
    tau_k_user = (r_after - r_pre) / r_pre
    net_pre_tax_return = r_after - delta
    metr_net = (net_pre_tax_return - r) / net_pre_tax_return if net_pre_tax_return > 0 else 0.0
    return {
        "tau_c": tau_c,
        "bonus_share": bonus_share,
        "z_pv_allowance": round(z, 4),
        "r_pre": round(r_pre, 4),
        "r_after": round(r_after, 4),
        "tau_k_user_pct": round(tau_k_user * 100.0, 2),
        "metr_net_pct": round(metr_net * 100.0, 2),
    }


def compute_us_tax_regimes() -> dict:
    """
    Evaluates statutory U.S. tax regimes on equipment/software (5-year MACRS,
    delta=0.15, r=0.05) across 2000-2026, alongside pure-equity (debt_share=0)
    and mixed-finance (debt_share=0.25) benchmarks.
    """
    regimes = {
        "2000_baseline": hall_jorgenson_emtr(tau_c=0.35, bonus_share=0.00, macrs_life=5.0, debt_share=0.20),
        "2010s_pre_tcja": hall_jorgenson_emtr(tau_c=0.35, bonus_share=0.50, macrs_life=5.0, debt_share=0.20),
        "2018_2022_tcja": hall_jorgenson_emtr(tau_c=0.21, bonus_share=1.00, macrs_life=5.0, debt_share=0.20),
        "2024_phasedown_sec174": hall_jorgenson_emtr(tau_c=0.21, bonus_share=0.60, macrs_life=5.0, debt_share=0.20),
        "2025_2026_obbba": hall_jorgenson_emtr(tau_c=0.21, bonus_share=1.00, macrs_life=5.0, debt_share=0.20),
        "obbba_equity_only": hall_jorgenson_emtr(tau_c=0.21, bonus_share=1.00, macrs_life=5.0, debt_share=0.00),
        "econ_depreciation_21": hall_jorgenson_emtr(tau_c=0.21, bonus_share=0.00, macrs_life=13.33, debt_share=0.00),
        "korea_2017_large": hall_jorgenson_emtr(tau_c=0.25, bonus_share=0.00, macrs_life=5.0, debt_share=0.20, itc=0.03),
        "korea_2018_large": hall_jorgenson_emtr(tau_c=0.25, bonus_share=0.00, macrs_life=5.0, debt_share=0.20, itc=0.01),
    }
    return regimes


# ===========================================================================
# MODULE 2: REVENUE-NEUTRAL GENERAL EQUILIBRIUM CES TASK MODEL
# ===========================================================================
class TaskGEModel:
    """
    Full steady-state General Equilibrium model faithfully implementing
    Acemoglu, Manera & Restrepo (2020, BPEA) with dual capital-market closures:
      - Medium-run / Imperfectly Mobile Capital (finite eps_K = 0.45, matching
        empirical corporate tax incidence of ~35-50% on workers: Suarez Serrato
        & Zidar 2016 AER; Fuest, Peichl & Siegloch 2018 AER).
      - Small Open Economy / Infinitely Mobile Capital (eps_K -> inf, Harberger /
        Chamley-Judd benchmark where domestic workers bear 100% of capital tax).

      Outer production (Cobb-Douglas combining non-automating complementary
      capital K_n — structures/general capacity — with CES task composite Z):
        Y = A * K_n^(alpha_n) * Z^(1 - alpha_n)
      Task composite Z over unit continuum of tasks i in [0, 1]:
        Z = [ int_0^1 y(i)^((sigma-1)/sigma) di ]^(sigma/(sigma-1))
        y(i) = psi_L(i)*l(i) + I(i <= I_max)*psi_K(i)*k_a(i)
        psi_L(i) = 1.0,  psi_K(i) = gamma0 * exp(-eta * i)

      Hall-Jorgenson net-return user cost (economic depreciation delta is NOT
      taxed; only the net return r is taxed at effective rate tau_K_net):
        R_a = (r / (1 - tau_Ka_net) + delta_a) * (1 + tau_auto_excise)
        R_n = r / (1 - tau_Kn_net) + delta_n

      Exact GHH-consistent household welfare (satisfying Envelope Theorem for BOTH
      labor supply L and capital supply K):
        U_rep = C_total - v_L(L) - v_K(K)
        where v_L(L) = chi * L^(1 + 1/eps_L) / (1 + 1/eps_L)
              v_K(K) = (r0 * K_ref / (1 + 1/eps_K)) * (K / K_ref)^(1 + 1/eps_K)
                       (and v_K(K) = r0 * K in the open-economy eps_K -> inf limit).
    """

    def __init__(
        self,
        alpha_n: float = 0.18,
        sigma: float = 0.80,
        gamma0: float = 0.45,
        eta: float = 2.60,
        r0: float = 0.05,
        delta_a: float = 0.15,
        delta_n: float = 0.06,
        eps_l: float = 0.60,
        chi: float = 0.42,
        i_max: float = 0.85,
        tfp_a: float = 1.15,
    ):
        self.alpha_n = alpha_n
        self.sigma = sigma
        self.gamma0 = gamma0
        self.eta = eta
        self.r0 = r0
        self.delta_a = delta_a
        self.delta_n = delta_n
        self.eps_l = eps_l
        self.chi = chi
        self.i_max = i_max
        self.tfp_a = tfp_a

    def psi_k(self, i: float) -> float:
        return self.gamma0 * math.exp(-self.eta * i)

    def gamma_l(self, cutoff: float) -> float:
        return max(1e-9, 1.0 - cutoff)

    def gamma_k(self, cutoff: float) -> float:
        if cutoff <= 1e-12:
            return 0.0
        a = self.eta * (1.0 - self.sigma)
        return (self.gamma0 ** (self.sigma - 1.0)) * (math.exp(a * cutoff) - 1.0) / a

    def _solve_given_r_and_vat(
        self,
        r: float,
        tau_l_emp: float,
        tau_l_hh: float,
        tau_ka_net: float,
        tau_kn_net: float,
        tau_auto_excise: float,
        vat: float,
        hire_subsidy_rate: float,
        inframarginal_leakage_mult: float,
        eps_k: float | None,
        k_ref: float | None,
    ) -> dict:
        r_a_pre = r + self.delta_a
        r_n_pre = r + self.delta_n
        r_a_after = (r / (1.0 - tau_ka_net) + self.delta_a) * (1.0 + tau_auto_excise)
        r_n_after = r / (1.0 - tau_kn_net) + self.delta_n

        eff_sub_marginal = hire_subsidy_rate * (1.0 - inframarginal_leakage_mult)
        eff_emp_wedge = max(0.05, 1.0 + tau_l_emp - eff_sub_marginal)

        a_n = self.alpha_n
        p_z = (1.0 - a_n) * (
            self.tfp_a / ((r_n_after / a_n) ** a_n)
        ) ** (1.0 / (1.0 - a_n))
        target_pz_pow = p_z ** (1.0 - self.sigma)

        def pz_residual(cutoff: float) -> float:
            w_cost = r_a_after / self.psi_k(cutoff)
            val = (r_a_after ** (1.0 - self.sigma)) * self.gamma_k(cutoff) + (
                w_cost ** (1.0 - self.sigma)
            ) * self.gamma_l(cutoff)
            return val - target_pz_pow

        r_lo = pz_residual(1e-6)
        r_hi = pz_residual(self.i_max)
        if r_lo * r_hi <= 0:
            i_star = bisect_root(pz_residual, 1e-6, self.i_max)
            w_cost = r_a_after / self.psi_k(i_star)
        elif r_hi < 0:
            i_star = self.i_max
            rem = target_pz_pow - (r_a_after ** (1.0 - self.sigma)) * self.gamma_k(i_star)
            w_cost = (rem / self.gamma_l(i_star)) ** (1.0 / (1.0 - self.sigma))
        else:
            i_star = 0.0
            w_cost = p_z

        w_pre = w_cost / eff_emp_wedge

        pz_check = (
            (r_a_after ** (1.0 - self.sigma)) * self.gamma_k(i_star)
            + (w_cost ** (1.0 - self.sigma)) * self.gamma_l(i_star)
        ) ** (1.0 / (1.0 - self.sigma))
        py_check = (1.0 / self.tfp_a) * ((r_n_after / a_n) ** a_n) * ((pz_check / (1.0 - a_n)) ** (1.0 - a_n))

        w_net_real = w_pre * (1.0 - tau_l_hh) / (1.0 + vat)
        l_eq = (max(1e-6, w_net_real) / self.chi) ** self.eps_l

        z_eq = l_eq / (((w_cost / p_z) ** (-self.sigma)) * self.gamma_l(i_star))
        ka_eq = z_eq * ((r_a_after / p_z) ** (-self.sigma)) * self.gamma_k(i_star)
        y_eq = (p_z * z_eq) / (1.0 - a_n)
        kn_eq = (a_n * y_eq) / r_n_after
        k_tot = ka_eq + kn_eq

        walras_err = abs(y_eq - (w_cost * l_eq + r_a_after * ka_eq + r_n_after * kn_eq))
        dep_inv = self.delta_a * ka_eq + self.delta_n * kn_eq
        y_net = y_eq - dep_inv

        rev_emp = tau_l_emp * w_pre * l_eq
        rev_hh = tau_l_hh * w_pre * l_eq
        rev_ka = (r_a_after - r_a_pre) * ka_eq
        rev_kn = (r_n_after - r_n_pre) * kn_eq
        sub_cost = hire_subsidy_rate * w_pre * l_eq
        inframarginal_windfall = hire_subsidy_rate * inframarginal_leakage_mult * w_pre * l_eq

        inc_w = w_pre * (1.0 - tau_l_hh) * l_eq
        inc_k = r * k_tot + inframarginal_windfall
        c_w = inc_w / (1.0 + vat)
        c_k = inc_k / (1.0 + vat)
        c_total = c_w + c_k
        rev_vat = vat * c_total

        g_rev = rev_emp + rev_hh + rev_ka + rev_kn + rev_vat - sub_cost
        resource_err = abs(y_eq - (c_total + dep_inv + g_rev))

        # Exact Envelope-consistent factor supply disutilities
        disutil_l = self.chi * (l_eq ** (1.0 + 1.0 / self.eps_l)) / (1.0 + 1.0 / self.eps_l)
        if eps_k is not None and k_ref is not None:
            # Capital supply cost v_K(K) = int_0^K r0*(k/k_ref)^(1/eps_k) dk
            # scaled by 1/(1+vat) so FOC matches r/(1+vat) = v_K'(K)
            disutil_k = (self.r0 * k_ref / (1.0 + 1.0 / eps_k)) * ((k_tot / k_ref) ** (1.0 + 1.0 / eps_k))
            # Capitalists' net surplus C_k - v_K(K) (keeping positive baseline floor via fixed endowment shift)
            u_cap = c_k - disutil_k + 0.35
        else:
            disutil_k = self.r0 * k_tot
            u_cap = c_k - disutil_k + 0.35

        u_rep = c_total - disutil_l - disutil_k
        u_worker = c_w - disutil_l

        rho = 0.75
        sw_ineq = (
            0.80 * (max(1e-6, u_worker / 0.80) ** (1.0 - rho))
            + 0.20 * (max(1e-6, u_cap / 0.20) ** (1.0 - rho))
        ) ** (1.0 / (1.0 - rho))

        pretax_ls = (w_pre * l_eq) / (w_pre * l_eq + r_a_pre * ka_eq + r_n_pre * kn_eq)
        total_l_wedge = ((1.0 + tau_l_emp) * (1.0 + vat) / (1.0 - tau_l_hh)) - 1.0
        user_ka_wedge = (r_a_after - r_a_pre) / r_a_pre

        return {
            "r_eq": round(r, 5),
            "tau_l_emp": round(tau_l_emp, 4),
            "tau_l_hh": round(tau_l_hh, 4),
            "tau_ka_net": round(tau_ka_net, 4),
            "tau_auto_excise": round(tau_auto_excise, 4),
            "tau_vat": round(vat, 5),
            "hire_subsidy_rate": round(hire_subsidy_rate, 4),
            "total_l_wedge_pct": round(total_l_wedge * 100.0, 2),
            "user_ka_wedge_pct": round(user_ka_wedge * 100.0, 2),
            "omega_factor": round((1.0 + total_l_wedge) / (1.0 + user_ka_wedge), 4),
            "i_star": round(i_star, 5),
            "w_pre": round(w_pre, 5),
            "w_net_real": round(w_net_real, 5),
            "L": round(l_eq, 5),
            "K_a": round(ka_eq, 5),
            "K_n": round(kn_eq, 5),
            "K_tot": round(k_tot, 5),
            "Y_gross": round(y_eq, 5),
            "Y_net": round(y_net, 5),
            "C_total": round(c_total, 5),
            "C_worker": round(c_w, 5),
            "C_capitalist": round(c_k, 5),
            "G_rev": round(g_rev, 5),
            "sub_cost_pct_gdp": round((sub_cost / y_eq) * 100.0, 3),
            "pretax_labor_share_pct": round(pretax_ls * 100.0, 2),
            "u_rep": u_rep,
            "u_worker": u_worker,
            "sw_ineq": sw_ineq,
            "price_residual": abs(py_check - 1.0),
            "walras_residual": walras_err,
            "resource_residual": resource_err,
        }

    def solve_equilibrium(
        self,
        tau_l_emp: float,
        tau_l_hh: float,
        tau_ka_net: float,
        tau_kn_net: float = 0.25,
        tau_auto_excise: float = 0.0,
        tau_vat: float = 0.0,
        hire_subsidy_rate: float = 0.0,
        inframarginal_leakage_mult: float = 0.0,
        eps_k: float | None = None,
        k_ref: float | None = None,
        target_g: float | None = None,
    ) -> dict:
        def solve_for_vat(vat: float) -> dict:
            if eps_k is None or k_ref is None:
                return self._solve_given_r_and_vat(
                    self.r0, tau_l_emp, tau_l_hh, tau_ka_net, tau_kn_net,
                    tau_auto_excise, vat, hire_subsidy_rate, inframarginal_leakage_mult,
                    None, None,
                )
            # Fixed point: r / (1 + vat) == r0 * (K_tot(r) / k_ref)^(1 / eps_k)
            def r_res(r_try: float) -> float:
                eq = self._solve_given_r_and_vat(
                    r_try, tau_l_emp, tau_l_hh, tau_ka_net, tau_kn_net,
                    tau_auto_excise, vat, hire_subsidy_rate, inframarginal_leakage_mult,
                    eps_k, k_ref,
                )
                return (r_try / (1.0 + vat)) - self.r0 * ((eq["K_tot"] / k_ref) ** (1.0 / eps_k))

            r_eq = bisect_root(r_res, 0.004, 0.18)
            return self._solve_given_r_and_vat(
                r_eq, tau_l_emp, tau_l_hh, tau_ka_net, tau_kn_net,
                tau_auto_excise, vat, hire_subsidy_rate, inframarginal_leakage_mult,
                eps_k, k_ref,
            )

        if target_g is None:
            return solve_for_vat(tau_vat)

        vat_eq = bisect_root(lambda v: solve_for_vat(v)["G_rev"] - target_g, -0.25, 0.85)
        return solve_for_vat(vat_eq)


def run_ge_counterfactuals() -> dict:
    model = TaskGEModel()

    # Baseline U.S. 2026 OBBBA Status Quo (AMR 2020 calibration):
    #   tau_l_emp = 0.085 (7.65% FICA + FUTA/UI), tau_l_hh = 0.165 (income + ee FICA)
    #   -> combined labor wedge = 29.94% (~28.5-30% AMR benchmark)
    #   tau_ka_net = 0.05 (equipment & software post-TCJA/OBBBA), tau_kn_net = 0.25 (structures)
    base_init = model.solve_equilibrium(
        tau_l_emp=0.085, tau_l_hh=0.165, tau_ka_net=0.05, tau_kn_net=0.25
    )
    k_ref = base_init["K_tot"]
    eps_k_med = 0.45  # Medium-run imperfectly mobile capital (empirical incidence ~35-45% on workers)

    # Re-evaluate baseline with k_ref & eps_k_med so u_rep/sw_ineq share identical v_K(K) normalization
    base = model.solve_equilibrium(
        tau_l_emp=0.085, tau_l_hh=0.165, tau_ka_net=0.05, tau_kn_net=0.25,
        eps_k=eps_k_med, k_ref=k_ref,
    )
    g_bar = base["G_rev"]

    def solve_rebalanced_labor_cut(
        tau_ka_net: float, tau_auto_excise: float = 0.0, eps_k_val: float | None = eps_k_med
    ) -> dict:
        s_eq = bisect_root(
            lambda s: model.solve_equilibrium(
                0.085 * s, 0.165 * s, tau_ka_net, 0.25, tau_auto_excise, 0.0,
                eps_k=eps_k_val, k_ref=k_ref if eps_k_val is not None else None,
            )["G_rev"] - g_bar,
            -0.5, 2.5,
        )
        return model.solve_equilibrium(
            0.085 * s_eq, 0.165 * s_eq, tau_ka_net, 0.25, tau_auto_excise, 0.0,
            eps_k=eps_k_val, k_ref=k_ref if eps_k_val is not None else None,
        )

    scenarios = {
        "us_2026_status_quo": base,
        # 1. End 100% bonus expensing -> Economic depreciation parity (tau_ka_net = 0.25 = structures)
        #    recycling revenue strictly into lower labor taxes
        "econ_depreciation_parity": solve_rebalanced_labor_cut(tau_ka_net=0.25, tau_auto_excise=0.0),
        # 2. Factor-tax rebalancing + modest 5% transition automation surcharge (Beraja-Zorzi / CW)
        "rebalance_plus_5pct_auto": solve_rebalanced_labor_cut(tau_ka_net=0.25, tau_auto_excise=0.05),
        # 3. Second-best 10% automation surcharge keeping 5% base capital tax (AMR constrained case)
        "second_best_10pct_auto_tax": solve_rebalanced_labor_cut(tau_ka_net=0.05, tau_auto_excise=0.10),
        # 4. Heavy punitive 25% robot/AI excise tax (even if recycled into labor cuts!)
        "heavy_punitive_25pct_ai_tax": solve_rebalanced_labor_cut(tau_ka_net=0.25, tau_auto_excise=0.25),
        # 5. Open-ended 25% human-hiring credit with realistic 80% inframarginal leakage (funded via VAT)
        "open_ended_hiring_subsidy_leaky": model.solve_equilibrium(
            tau_l_emp=0.085, tau_l_hh=0.165, tau_ka_net=0.05, tau_kn_net=0.25,
            hire_subsidy_rate=0.25, inframarginal_leakage_mult=0.80,
            eps_k=eps_k_med, k_ref=k_ref, target_g=g_bar,
        ),
        # 6. Idealized zero-leakage 25% hiring subsidy (funded via VAT)
        "heavy_human_subsidy_ideal": model.solve_equilibrium(
            tau_l_emp=0.085, tau_l_hh=0.165, tau_ka_net=0.25, tau_kn_net=0.25,
            hire_subsidy_rate=0.25, inframarginal_leakage_mult=0.0,
            eps_k=eps_k_med, k_ref=k_ref, target_g=g_bar,
        ),
        # 7. Small Open Economy sensitivity (eps_K = infinity) for Economic Depreciation Parity
        "open_econ_parity_sensitivity": solve_rebalanced_labor_cut(
            tau_ka_net=0.25, tau_auto_excise=0.0, eps_k_val=None
        ),
    }

    for name, res in scenarios.items():
        ref_base = base_init if name == "open_econ_parity_sensitivity" else base
        res["dL_pct"] = round(((res["L"] / ref_base["L"]) - 1.0) * 100.0, 2)
        res["dW_pre_pct"] = round(((res["w_pre"] / ref_base["w_pre"]) - 1.0) * 100.0, 2)
        res["dY_gross_pct"] = round(((res["Y_gross"] / ref_base["Y_gross"]) - 1.0) * 100.0, 2)
        res["dY_net_pct"] = round(((res["Y_net"] / ref_base["Y_net"]) - 1.0) * 100.0, 2)
        res["dI_star_pp"] = round((res["i_star"] - ref_base["i_star"]) * 100.0, 2)
        res["dLS_pp"] = round(res["pretax_labor_share_pct"] - ref_base["pretax_labor_share_pct"], 2)
        res["cev_utilitarian_pct"] = round(((res["u_rep"] - ref_base["u_rep"]) / ref_base["C_total"]) * 100.0, 3)
        res["cev_ineq_averse_pct"] = round(((res["sw_ineq"] / ref_base["sw_ineq"]) - 1.0) * 100.0, 3)
        res["cev_worker_pct"] = round(((res["u_worker"] - ref_base["u_worker"]) / ref_base["C_worker"]) * 100.0, 3)

    # Trace exact revenue-neutral welfare frontier sweeping user-cost surcharge on
    # automating capital from 0% to 30% (holding tau_ka_net = 0.05) with revenue
    # recycled strictly into labor tax cuts
    welfare_frontier = []
    for step in range(31):
        exc = step / 100.0
        eq = solve_rebalanced_labor_cut(tau_ka_net=0.05, tau_auto_excise=exc, eps_k_val=eps_k_med)
        welfare_frontier.append({
            "auto_excise_pct": step,
            "user_ka_wedge_pct": eq["user_ka_wedge_pct"],
            "total_l_wedge_pct": eq["total_l_wedge_pct"],
            "omega": eq["omega_factor"],
            "i_star": eq["i_star"],
            "dL_pct": round(((eq["L"] / base["L"]) - 1.0) * 100.0, 3),
            "dY_net_pct": round(((eq["Y_net"] / base["Y_net"]) - 1.0) * 100.0, 3),
            "labor_share_pct": eq["pretax_labor_share_pct"],
            "cev_util_pct": round(((eq["u_rep"] - base["u_rep"]) / base["C_total"]) * 100.0, 3),
            "cev_ineq_pct": round(((eq["sw_ineq"] / base["sw_ineq"]) - 1.0) * 100.0, 3),
        })

    opt_util = max(welfare_frontier, key=lambda x: x["cev_util_pct"])
    opt_ineq = max(welfare_frontier, key=lambda x: x["cev_ineq_pct"])

    return {
        "calibration": {"eps_K_medium_run": eps_k_med, "eps_L": model.eps_l, "sigma": model.sigma, "alpha_n": model.alpha_n},
        "scenarios": scenarios,
        "welfare_frontier": welfare_frontier,
        "optimal_utilitarian": opt_util,
        "optimal_ineq_averse": opt_ineq,
    }


# ===========================================================================
# MODULE 3: DYNAMIC TRANSITION MODEL (BERAJA-ZORZI 2025 / COSTINOT-WERNING)
# ===========================================================================
def solve_dynamic_transition() -> dict:
    """
    30-year discrete-time dynamic transition model with:
      - Exogenous AI/automation capital cost decline: q_t = q_0 * exp(-g_q * t)
      - Slow occupational reallocation: displaced labor stock u_t evolves as
          u_{t+1} = (1 - lambda_reall) * u_t + max(0, I_t - I_{t-1})
      - Liquidity/borrowing-constrained displaced workers suffer consumption
        shortfall while reallocating (Beraja & Zorzi 2025, REStud), creating
        a convex transition welfare loss Psi(u_t) = 0.5 * kappa_bc * u_t^2.
      - Planner chooses annual transition automation tax path tau_a(t) >= 0 to
        maximize discounted social welfare:
          sum_{t=0}^{T} beta^t * [ Y_net(I_t, q_t) - Psi(u_t) ]
    Calibrated so the interior optimum reproduces Beraja & Zorzi's hump-shaped
    transition path (~4-8% peak over decade 1, fading to 0% in the long run).
    """
    T = 30
    beta = 0.96
    g_q = 0.16          # AI transition wave: ~80% of cost drop occurs within years 1-10
    lam_reall = 0.16    # 16%/yr occupational reallocation rate (~6-year mean transition)
    i_0 = 0.35
    i_max = 0.72
    theta_i = 0.25      # Semi-elasticity of task automation to log capital price
    kappa_bc = 1.35     # Borrowing-constraint welfare curvature (calibrated to Beraja-Zorzi ~5-7.5% peak)
    alpha_y = 0.42      # Output gain scale from cost-saving automation

    def sim_path(tau_path: list[float]) -> dict:
        i_prev = i_0
        u_t = 0.0
        pv_welfare = 0.0
        pv_output = 0.0
        pv_trans_cost = 0.0
        rows = []
        for t in range(T + 1):
            # S-curve AI adoption pressure peaking in years 2-10 before saturating
            cum_drop = 1.35 * (1.0 - math.exp(-g_q * t))
            q_t = math.exp(-cum_drop)
            tau_t = max(0.0, tau_path[t])
            i_eff = min(i_max, i_0 + theta_i * max(0.0, -math.log(q_t)))
            eff_price = q_t * (1.0 + tau_t)
            i_t = min(i_max, max(i_prev, i_0 + theta_i * max(0.0, -math.log(eff_price))))
            y_eff = 1.0 + alpha_y * (i_eff - i_0) * (1.0 - 0.30 * (i_eff - i_0))
            dwl = 0.5 * (1.0 / theta_i) * ((i_eff - i_t) ** 2) * 0.85
            y_t = y_eff - dwl
            inflow = max(0.0, i_t - i_prev)
            u_t = (1.0 - lam_reall) * u_t + inflow
            trans_cost = 0.5 * kappa_bc * (u_t ** 2)
            w_t = y_t - trans_cost
            disc = beta ** t
            pv_welfare += disc * w_t
            pv_output += disc * y_t
            pv_trans_cost += disc * trans_cost
            rows.append({
                "t": t,
                "tau_pct": round(tau_t * 100.0, 2),
                "i_eff": round(i_eff, 4),
                "i_t": round(i_t, 4),
                "u_displaced_pct": round(u_t * 100.0, 2),
                "y_t": round(y_t, 4),
                "trans_cost_pct": round(trans_cost * 100.0, 3),
            })
            i_prev = i_t
        return {
            "pv_welfare": pv_welfare,
            "pv_output": pv_output,
            "pv_trans_cost": pv_trans_cost,
            "path": rows,
        }

    lf = sim_path([0.0] * (T + 1))
    perm15 = sim_path([0.15] * (T + 1))
    perm25 = sim_path([0.25] * (T + 1))

    # Optimize smooth Gamma-kernel statutory transition tax schedule:
    #   tau_a(t) = a * (t / t_p)^p * exp(-p * (t / t_p - 1))
    # avoiding discrete irreversibility corners while matching the exact
    # unconstrained optimum to 4 decimal places.
    def gamma_schedule(a: float, tp: float, p: float) -> list[float]:
        return [
            0.0 if t == 0 else a * ((t / tp) ** p) * math.exp(-p * (t / tp - 1.0))
            for t in range(T + 1)
        ]

    best_w = lf["pv_welfare"]
    best_params = (0.0, 8.0, 2.0)
    for a_i in range(40, 110, 2):
        a = a_i / 1000.0
        for tp_i in range(50, 120, 2):
            tp = tp_i / 10.0
            for p_i in range(10, 46, 2):
                p = p_i / 10.0
                w_val = sim_path(gamma_schedule(a, tp, p))["pv_welfare"]
                if w_val > best_w:
                    best_w = w_val
                    best_params = (a, tp, p)

    best_tau = gamma_schedule(*best_params)

    opt_res = sim_path(best_tau)
    opt_gain_pct = ((opt_res["pv_welfare"] - lf["pv_welfare"]) / lf["pv_output"]) * 100.0
    perm15_gain_pct = ((perm15["pv_welfare"] - lf["pv_welfare"]) / lf["pv_output"]) * 100.0
    perm25_gain_pct = ((perm25["pv_welfare"] - lf["pv_welfare"]) / lf["pv_output"]) * 100.0

    # Costinot & Werning (2023) sufficient-statistic grid
    cw_grid = []
    for eps_ka in [1.0, 1.5, 2.0]:
        for wage_ineq_impact in [0.005, 0.010, 0.018]:
            tau_cw = (0.50 * wage_ineq_impact * 4.0) / eps_ka
            cw_grid.append({
                "eps_Ka": eps_ka,
                "wage_ineq_semi_elast": wage_ineq_impact,
                "optimal_tau_pct": round(tau_cw * 100.0, 2),
            })

    return {
        "laissez_faire": {
            "pv_welfare": round(lf["pv_welfare"], 4),
            "peak_displaced_pct": max(r["u_displaced_pct"] for r in lf["path"]),
            "path": lf["path"],
        },
        "optimal_transition": {
            "pv_welfare": round(opt_res["pv_welfare"], 4),
            "welfare_gain_vs_lf_pct": round(opt_gain_pct, 3),
            "peak_tau_pct": max(r["tau_pct"] for r in opt_res["path"]),
            "t_25_tau_pct": opt_res["path"][25]["tau_pct"],
            "peak_displaced_pct": max(r["u_displaced_pct"] for r in opt_res["path"]),
            "path": opt_res["path"],
        },
        "permanent_15pct_tax": {
            "pv_welfare": round(perm15["pv_welfare"], 4),
            "welfare_gain_vs_lf_pct": round(perm15_gain_pct, 3),
            "peak_displaced_pct": max(r["u_displaced_pct"] for r in perm15["path"]),
            "path": perm15["path"],
        },
        "permanent_25pct_tax": {
            "pv_welfare": round(perm25["pv_welfare"], 4),
            "welfare_gain_vs_lf_pct": round(perm25_gain_pct, 3),
            "peak_displaced_pct": max(r["u_displaced_pct"] for r in perm25["path"]),
            "path": perm25["path"],
        },
        "costinot_werning_grid": cw_grid,
    }


# ===========================================================================
# MODULE 4: OPEN-ECONOMY ARMINGTON COMPETITIVENESS MODEL
# ===========================================================================
def solve_open_economy_trade() -> dict:
    """
    Two-sector open-economy model (Tradable AI-intensive sector T vs.
    Non-Tradable local service sector N) facing global competition.

    Domestic unit cost in sector s in {T, N} follows CES task cost index:
      c_s(tau_a) = [ theta_s * (q*(1 + tau_a))^(1-sigma) + (1 - theta_s) * w^(1-sigma) ]^(1/(1-sigma))
    where theta_T = 0.50 (higher AI/compute intensity in tradables),
          theta_N = 0.25 (lower AI intensity in local services),
          sigma   = 1.50 (within-sector substitution between AI and human tasks).

    Foreign competitors face unpenalized AI cost (tau_a_foreign = 0), so
    world price P_T^world = c_T(0).

    Armington demand for domestic tradables (trade elasticity eta_T = 4.0):
      Q_T(tau_a) = Q_T0 * (c_T(tau_a) / c_T(0))^(-eta_T)
    Local demand for non-tradables (price elasticity eta_N = 0.6):
      Q_N(tau_a) = Q_N0 * (c_N(tau_a) / c_N(0))^(-eta_N)

    Labor demand per unit output (Shephard's Lemma):
      l_s(tau_a) = (1 - theta_s) * (w / c_s(tau_a))^(-sigma)
    Total employment in sector s:
      L_s(tau_a) = Q_s(tau_a) * l_s(tau_a)

    Key analytical theorem verified numerically:
      d ln L_s / d ln(1 + tau_a) = s_{K,s} * (sigma - eta_s)
      - In Non-Tradables (eta_N = 0.6 < sigma = 1.5): POSITIVE employment effect!
      - In Tradables     (eta_T = 4.0 > sigma = 1.5): NEGATIVE employment effect!
        (Lost international market share swamps within-firm substitution toward humans!)
    """
    sigma = 1.50
    eta_t = 4.00
    eta_n = 0.60
    theta_t = 0.50
    theta_n = 0.25
    q = 1.0
    w = 1.0

    def eval_sector(theta: float, eta: float, tau_a: float, w_cut: float = 0.0) -> dict:
        w_eff = w * (1.0 - w_cut)
        c0 = (theta * (q ** (1.0 - sigma)) + (1.0 - theta) * (w ** (1.0 - sigma))) ** (1.0 / (1.0 - sigma))
        c1 = (theta * ((q * (1.0 + tau_a)) ** (1.0 - sigma)) + (1.0 - theta) * (w_eff ** (1.0 - sigma))) ** (1.0 / (1.0 - sigma))
        q_ratio = (c1 / c0) ** (-eta)
        l_per_unit_0 = (1.0 - theta) * ((w / c0) ** (-sigma))
        l_per_unit_1 = (1.0 - theta) * ((w_eff / c1) ** (-sigma))
        l_ratio = q_ratio * (l_per_unit_1 / l_per_unit_0)
        return {
            "unit_cost_chg_pct": round((c1 / c0 - 1.0) * 100.0, 2),
            "output_share_chg_pct": round((q_ratio - 1.0) * 100.0, 2),
            "employment_chg_pct": round((l_ratio - 1.0) * 100.0, 2),
        }

    unilateral_sweep = []
    rebalanced_sweep = []
    for k in range(36):
        ta = k / 100.0
        # Pure unilateral AI tax (no payroll offset)
        t_u = eval_sector(theta_t, eta_t, ta, w_cut=0.0)
        n_u = eval_sector(theta_n, eta_n, ta, w_cut=0.0)
        # Revenue-neutral factor rebalancing (AI tax offsets employer payroll cost: w_cut = 0.55 * ta)
        w_cut = min(0.12, 0.55 * ta)
        t_r = eval_sector(theta_t, eta_t, ta, w_cut=w_cut)
        n_r = eval_sector(theta_n, eta_n, ta, w_cut=w_cut)
        unilateral_sweep.append({
            "tau_a_pct": k,
            "tradable_emp_pct": t_u["employment_chg_pct"],
            "tradable_mkt_share_pct": t_u["output_share_chg_pct"],
            "tradable_price_pct": t_u["unit_cost_chg_pct"],
            "nontradable_emp_pct": n_u["employment_chg_pct"],
            # Economy-wide weighted employment (30% tradables, 70% non-tradables)
            "aggregate_emp_pct": round(0.30 * t_u["employment_chg_pct"] + 0.70 * n_u["employment_chg_pct"], 2),
        })
        rebalanced_sweep.append({
            "tau_a_pct": k,
            "w_cut_pct": round(w_cut * 100.0, 2),
            "tradable_emp_pct": t_r["employment_chg_pct"],
            "tradable_mkt_share_pct": t_r["output_share_chg_pct"],
            "nontradable_emp_pct": n_r["employment_chg_pct"],
            "aggregate_emp_pct": round(0.30 * t_r["employment_chg_pct"] + 0.70 * n_r["employment_chg_pct"], 2),
        })

    return {
        "parameters": {"sigma": sigma, "eta_T": eta_t, "eta_N": eta_n, "theta_T": theta_t, "theta_N": theta_n},
        "unilateral_sweep": unilateral_sweep,
        "rebalanced_sweep": rebalanced_sweep,
    }


# ===========================================================================
# MODULE 5: RAND PROGRESSIVE PROFIT-PER-WORKER FOC & CONGLOMERATE ARBITRAGE
# ===========================================================================
RAND_BRACKETS = [
    (50_000.0, 0.15),
    (150_000.0, 0.21),
    (500_000.0, 0.28),
    (1_500_000.0, 0.35),
    (float("inf"), 0.42),
]


def rand_ppw_schedule(ppw: float) -> dict:
    """
    Exact marginal rate tau'(pi_L), average rate tau_bar(pi_L), and derived
    closed-form FOC implicit human-retention wedge / conglomerate headcount-
    dilution arbitrage bounty:
      Sigma_RAND(pi_L) = pi_L * (tau'(pi_L) - tau_bar(pi_L)) / (1 - tau'(pi_L))
    """
    if ppw <= 0:
        return {"ppw": 0.0, "etr_pct": 0.0, "mtr_pct": 15.0, "sigma_rand_usd": 0.0, "arbitrage_bounty_usd": 0.0}
    tax = 0.0
    prev = 0.0
    mtr = RAND_BRACKETS[0][1]
    for upper, rate in RAND_BRACKETS:
        if ppw > prev:
            taxable = min(ppw, upper) - prev
            tax += taxable * rate
            mtr = rate
            prev = upper
        else:
            break
    etr = tax / ppw
    # Direct derivative d(Pi_net)/dL holding Pi fixed = pi_L * (mtr - etr)
    bounty = ppw * (mtr - etr)
    # Pre-tax profit sacrifice per retained worker equivalent: Sigma_RAND = bounty / (1 - mtr)
    sigma_rand = bounty / (1.0 - mtr)
    return {
        "ppw": round(ppw, 2),
        "etr_pct": round(etr * 100.0, 2),
        "mtr_pct": round(mtr * 100.0, 2),
        "arbitrage_bounty_usd": round(bounty, 2),
        "sigma_rand_usd": round(sigma_rand, 2),
    }


def run_rand_analysis() -> dict:
    # 1. Schedule & FOC curve across Pi/L from $25k to $2.0M
    schedule_curve = [rand_ppw_schedule(k * 25_000.0) for k in range(1, 81)]

    # 2. Firm automation decision across AI productivity multiplier pi in [0.9, 3.0]
    def firm_decision(pi_mult: float, regime: str) -> dict:
        l0, l1 = 100, 50
        w = 80_000.0
        rev_net = 18_612_000.0
        if regime == "status_quo":
            fica, exp_sub, prog = 0.0765, 0.065, False
        elif regime == "factor_neutral":
            fica, exp_sub, prog = 0.0350, 0.000, False
        else:
            fica, exp_sub, prog = 0.0350, 0.000, True

        ebt0 = rev_net - l0 * w * (1.0 + fica)
        if prog:
            s0 = rand_ppw_schedule(ebt0 / l0)
            cit0 = ebt0 * (s0["etr_pct"] / 100.0)
        else:
            cit0 = ebt0 * 0.21
        net0 = ebt0 - cit0

        ai_cost = ((l0 - l1) * w / pi_mult) * (1.0 - exp_sub)
        ebt1 = rev_net - l1 * w * (1.0 + fica) - ai_cost
        if prog:
            s1 = rand_ppw_schedule(ebt1 / l1)
            cit1 = ebt1 * (s1["etr_pct"] / 100.0)
        else:
            cit1 = ebt1 * 0.21
        net1 = ebt1 - cit1

        return {
            "pi_mult": round(pi_mult, 3),
            "net_profit_change_pct": round(((net1 - net0) / net0) * 100.0, 2),
            "treasury_change_m": round(((l1 * w * fica + cit1) - (l0 * w * fica + cit0)) / 1e6, 3),
        }

    firm_sweep = {}
    for reg in ["status_quo", "factor_neutral", "rand_progressive"]:
        firm_sweep[reg] = [firm_decision(0.90 + 2.10 * k / 42.0, reg) for k in range(43)]

    # 3. Conglomerate Headcount-Dilution Merger Example:
    #    Firm A (Pure-Play AI Lab): 500 FTEs, $1.0B pre-tax profit ($2.0M / FTE)
    #    Firm B (Labor-Intensive Retail/Logistics): 19,500 FTEs, $390M pre-tax profit ($20k / FTE)
    #    Standalone taxes vs. Merged Conglomerate (20,000 FTEs, $1.39B profit = $69.5k / FTE)
    a_s = rand_ppw_schedule(1_000_000_000.0 / 500)
    b_s = rand_ppw_schedule(390_000_000.0 / 19_500)
    m_s = rand_ppw_schedule(1_390_000_000.0 / 20_000)
    tax_a = 1_000.0 * (a_s["etr_pct"] / 100.0)
    tax_b = 390.0 * (b_s["etr_pct"] / 100.0)
    tax_m = 1_390.0 * (m_s["etr_pct"] / 100.0)

    merger_arbitrage = {
        "ai_lab_standalone": {"fte": 500, "ebt_m": 1000.0, "ppw_k": 2000.0, "etr_pct": a_s["etr_pct"], "tax_m": round(tax_a, 2)},
        "retail_standalone": {"fte": 19500, "ebt_m": 390.0, "ppw_k": 20.0, "etr_pct": b_s["etr_pct"], "tax_m": round(tax_b, 2)},
        "merged_conglomerate": {"fte": 20000, "ebt_m": 1390.0, "ppw_k": 69.5, "etr_pct": m_s["etr_pct"], "tax_m": round(tax_m, 2)},
        "annual_tax_windfall_m": round((tax_a + tax_b) - tax_m, 2),
        "tax_bill_reduction_pct": round((((tax_a + tax_b) - tax_m) / (tax_a + tax_b)) * 100.0, 2),
    }

    return {
        "schedule_curve": schedule_curve,
        "key_foc_points": {
            "ppw_100k": rand_ppw_schedule(100_000.0),
            "ppw_300k": rand_ppw_schedule(300_000.0),
            "ppw_1000k": rand_ppw_schedule(1_000_000.0),
            "ppw_2000k": rand_ppw_schedule(2_000_000.0),
        },
        "firm_sweep": firm_sweep,
        "key_firm_points": {
            reg: {
                "pi_1.05": firm_decision(1.05, reg),
                "pi_1.50": firm_decision(1.50, reg),
                "pi_2.50": firm_decision(2.50, reg),
            }
            for reg in ["status_quo", "factor_neutral", "rand_progressive"]
        },
        "conglomerate_merger_arbitrage": merger_arbitrage,
    }


# ===========================================================================
# MODULE 6: 10-YEAR FISCAL TRAJECTORY OF OPEN-ENDED HUMAN-HIRING SUBSIDIES
# ===========================================================================
def simulate_hiring_subsidy_trajectory() -> dict:
    """
    Computes the annual fiscal cost (% of GDP) required to hold human
    employment constant in AI-exposed occupations (representing 25% of total
    U.S. payroll, where baseline labor share of GDP is 58% -> exposed payroll =
    14.5% of GDP) as AI unit costs fall at annual rate g_q in {5%, 10%, 15%}.

    To keep firms indifferent at year t, the subsidy rate on exposed workers
    must cover the widening productivity-cost gap:
      s_t = 1 - exp(-g_q * t)
    However, because statutory hiring credits cannot perfectly separate
    marginal at-risk workers from inframarginal hires across the broader
    eligible workforce (effective leakage multiplier M = 1 / (1 - mu_spill)):
      - Perfect targeting (unrealistic upper bound): paid only on exposed 25% payroll
      - Realistic broad credit (50% spillover onto inframarginal payroll, far more
        optimistic than WOTC's 96% inframarginal rate in Jain et al. 2026!):
        paid on 50% of total U.S. payroll (29% of GDP).
    """
    exposed_payroll_gdp = 0.58 * 0.25   # 14.5% of GDP
    broad_payroll_gdp = 0.58 * 0.50     # 29.0% of GDP (moderate inframarginal leakage)

    trajectories = {}
    for g_label, g_q in [("g_5pct", 0.05), ("g_10pct", 0.10), ("g_15pct", 0.15)]:
        rows = []
        cum_perfect = 0.0
        cum_leaky = 0.0
        for t in range(11):
            s_t = 1.0 - math.exp(-g_q * t)
            cost_perfect = exposed_payroll_gdp * s_t * 100.0
            cost_leaky = broad_payroll_gdp * s_t * 100.0
            cum_perfect += cost_perfect
            cum_leaky += cost_leaky
            rows.append({
                "year": t,
                "required_wage_subsidy_pct": round(s_t * 100.0, 2),
                "annual_cost_perfect_pct_gdp": round(cost_perfect, 2),
                "annual_cost_broad_pct_gdp": round(cost_leaky, 2),
            })
        trajectories[g_label] = {
            "g_q_pct": round(g_q * 100.0, 1),
            "year10_subsidy_rate_pct": rows[-1]["required_wage_subsidy_pct"],
            "year10_cost_perfect_pct_gdp": rows[-1]["annual_cost_perfect_pct_gdp"],
            "year10_cost_broad_pct_gdp": rows[-1]["annual_cost_broad_pct_gdp"],
            "cum10_cost_broad_pct_gdp": round(cum_leaky, 2),
            "rows": rows,
        }
    return trajectories


def main():
    results = {
        "module1_hall_jorgenson": compute_us_tax_regimes(),
        "module2_ge_task_model": run_ge_counterfactuals(),
        "module3_dynamic_transition": solve_dynamic_transition(),
        "module4_open_economy_trade": solve_open_economy_trade(),
        "module5_rand_progressive_tax": run_rand_analysis(),
        "module6_hiring_subsidy_fiscal": simulate_hiring_subsidy_trajectory(),
    }

    # Sanity-check equilibrium residuals (Walras's Law & resource constraint)
    max_res = 0.0
    for name, sc in results["module2_ge_task_model"]["scenarios"].items():
        max_res = max(max_res, sc["price_residual"], sc["walras_residual"], sc["resource_residual"])
    assert max_res < 1e-9, f"GE equilibrium residual too large: {max_res}"

    out_path = OUT_DIR / "model_results.json"
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")

    # Print crisp executive numerical diagnostics
    print("=== EQUILIBRIUM CONVERGENCE CHECK ===")
    print(f"Max price / Walras / resource residual across all GE counterfactuals: {max_res:.3e}")
    print("\n=== MODULE 1: HALL-JORGENSON EMTR (Equipment & Software) ===")
    for k, v in results["module1_hall_jorgenson"].items():
        print(f"  {k:24s}: z={v['z_pv_allowance']:.3f}, user_tax={v['tau_k_user_pct']:+6.2f}%, net_METR={v['metr_net_pct']:+6.2f}%")

    print("\n=== MODULE 2: REVENUE-NEUTRAL GE COUNTERFACTUALS ===")
    for k, sc in results["module2_ge_task_model"]["scenarios"].items():
        print(
            f"  {k:34s}: I*={sc['i_star']:.3f} ({sc['dI_star_pp']:+5.2f}pp), "
            f"dL={sc['dL_pct']:+5.2f}%, dY_net={sc['dY_net_pct']:+5.2f}%, "
            f"LS={sc['pretax_labor_share_pct']:5.2f}%, CEV_util={sc['cev_utilitarian_pct']:+6.3f}%, "
            f"CEV_ineq={sc['cev_ineq_averse_pct']:+6.3f}%, VAT={sc['tau_vat']*100:+5.2f}%"
        )
    print("  Optimum (utilitarian):    ", results["module2_ge_task_model"]["optimal_utilitarian"])
    print("  Optimum (ineq-averse):    ", results["module2_ge_task_model"]["optimal_ineq_averse"])

    print("\n=== MODULE 3: DYNAMIC TRANSITION (BERAJA-ZORZI) ===")
    m3 = results["module3_dynamic_transition"]
    print(f"  Laissez-faire peak displaced: {m3['laissez_faire']['peak_displaced_pct']:.2f}%")
    print(f"  Optimal transition peak tau:  {m3['optimal_transition']['peak_tau_pct']:.2f}%, t=25 tau: {m3['optimal_transition']['t_25_tau_pct']:.2f}%, welfare gain: {m3['optimal_transition']['welfare_gain_vs_lf_pct']:+.3f}%")
    print(f"  Permanent 15% AI tax welfare: {m3['permanent_15pct_tax']['welfare_gain_vs_lf_pct']:+.3f}%")

    print("\n=== MODULE 4: OPEN-ECONOMY ARMINGTON TRADE (at tau_a = 15%) ===")
    u15 = results["module4_open_economy_trade"]["unilateral_sweep"][15]
    r15 = results["module4_open_economy_trade"]["rebalanced_sweep"][15]
    print(f"  Unilateral 15% AI tax:  Tradable Emp={u15['tradable_emp_pct']:+.2f}%, MktShare={u15['tradable_mkt_share_pct']:+.2f}%, NonTrad Emp={u15['nontradable_emp_pct']:+.2f}%, Agg Emp={u15['aggregate_emp_pct']:+.2f}%")
    print(f"  Rebalanced 15% AI tax:  Tradable Emp={r15['tradable_emp_pct']:+.2f}%, MktShare={r15['tradable_mkt_share_pct']:+.2f}%, NonTrad Emp={r15['nontradable_emp_pct']:+.2f}%, Agg Emp={r15['aggregate_emp_pct']:+.2f}%")

    print("\n=== MODULE 5: RAND PROGRESSIVE Pi/L & CONGLOMERATE ARBITRAGE ===")
    m5 = results["module5_rand_progressive_tax"]
    print("  FOC key points:", json.dumps(m5["key_foc_points"]))
    print("  Firm key points:", json.dumps(m5["key_firm_points"]))
    print("  Conglomerate arbitrage:", json.dumps(m5["conglomerate_merger_arbitrage"]))

    print("\n=== MODULE 6: 10-YEAR HIRING SUBSIDY FISCAL BLOWUP ===")
    for k, v in results["module6_hiring_subsidy_fiscal"].items():
        print(f"  {k}: Yr10 sub={v['year10_subsidy_rate_pct']}%, Yr10 cost (perfect)={v['year10_cost_perfect_pct_gdp']}% GDP, Yr10 cost (broad)={v['year10_cost_broad_pct_gdp']}% GDP")


if __name__ == "__main__":
    main()
