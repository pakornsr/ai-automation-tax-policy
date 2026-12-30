#!/usr/bin/env python3
"""
Publication-Grade Vector Figure Generator (SVG)
Reads exact numerical outputs from analysis/outputs/model_results.json
and renders five self-contained, zero-dependency academic SVG figures:

  1. figures/fig1_us_tax_wedge_and_revenue.svg
  2. figures/fig2_ge_welfare_frontier.svg
  3. figures/fig3_dynamic_transition_and_trade.svg
  4. figures/fig4_rand_foc_and_arbitrage.svg
  5. figures/fig5_hiring_subsidy_fiscal_trajectory.svg
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "analysis" / "outputs" / "model_results.json"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# Academic journal color palette (restrained, colorblind-conscious)
C_NAVY = "#1B365D"
C_RED = "#B22222"
C_TEAL = "#2A7B7B"
C_AMBER = "#C67D1B"
C_PURPLE = "#6A3D7D"
C_SLATE = "#5B6770"
C_LIGHT = "#E6E9ED"
C_BG = "#FFFFFF"
C_TEXT = "#1A1E24"
C_SUB = "#4E5865"
FONT_SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
FONT_SERIF = "Georgia, 'Times New Roman', serif"


def esc(text: str) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def svg_open(w: int, h: int, title: str, subtitle: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
        f'<rect width="{w}" height="{h}" fill="{C_BG}"/>',
        f'<text x="36" y="34" font-family="{FONT_SERIF}" font-size="18" font-weight="bold" fill="{C_TEXT}">{esc(title)}</text>',
        f'<text x="36" y="54" font-family="{FONT_SANS}" font-size="11.8" fill="{C_SUB}">{esc(subtitle)}</text>',
        f'<line x1="36" y1="66" x2="{w-36}" y2="66" stroke="{C_LIGHT}" stroke-width="1.5"/>',
    ]


def svg_footer(w: int, h: int, line1: str, line2: str) -> list[str]:
    return [
        f'<line x1="36" y1="{h-46}" x2="{w-36}" y2="{h-46}" stroke="{C_LIGHT}" stroke-width="1"/>',
        f'<text x="36" y="{h-28}" font-family="{FONT_SANS}" font-size="9.8" fill="{C_SUB}">{esc(line1)}</text>',
        f'<text x="36" y="{h-13}" font-family="{FONT_SANS}" font-size="9.8" fill="{C_SUB}">{esc(line2)}</text>',
        "</svg>",
    ]


# ===========================================================================
# FIGURE 1: HALL-JORGENSON METR & LABOR WEDGE (2000-2026) + CBO REVENUE MIX
# ===========================================================================
def build_fig1(data: dict):
    W, H = 1120, 500
    hj = data["module1_hall_jorgenson"]
    s = svg_open(
        W, H,
        "Figure 1. Asymmetric U.S. Factor Taxation and Labor-Dependent Federal Revenues",
        "Left: Effective tax rate on labor vs. Hall-Jorgenson net METR on equipment & software (2000–2026). Right: CBO federal revenue mix (FY2025–FY2026).",
    )

    # Panel A (Left)
    px, py, pw, ph = 82, 122, 445, 276
    s.append(f'<text x="36" y="94" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">A. Effective Tax Rate: Labor vs. Equipment &amp; Software</text>')

    ymin, ymax = -8.0, 36.0
    def sy(v: float) -> float:
        return py + ph - ((v - ymin) / (ymax - ymin)) * ph

    for tick in [-5, 0, 5, 10, 15, 20, 25, 30, 35]:
        ty = sy(tick)
        sw = "1.3" if tick == 0 else "1"
        sc = C_TEXT if tick == 0 else C_LIGHT
        s.append(f'<line x1="{px}" y1="{ty:.1f}" x2="{px+pw}" y2="{ty:.1f}" stroke="{sc}" stroke-width="{sw}"/>')
        s.append(f'<text x="{px-10}" y="{ty+4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="10.5" fill="{C_SUB}">{tick}%</text>')

    # Implicit labor wedge reference line (33.5%)
    y_imp = sy(33.5)
    s.append(f'<line x1="{px}" y1="{y_imp:.1f}" x2="{px+pw}" y2="{y_imp:.1f}" stroke="{C_SLATE}" stroke-width="1.1" stroke-dasharray="5,4"/>')
    s.append(f'<text x="{px+pw}" y="{y_imp-4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.5" fill="{C_SLATE}">Labor incl. implicit phase-outs (~33.5%, AMR 2020)</text>')

    eras = [
        ("2000\nBaseline", 28.5, hj["2000_baseline"]["metr_net_pct"]),
        ("2010–2016\nPre-TCJA", 28.5, hj["2010s_pre_tcja"]["metr_net_pct"]),
        ("2024\n60% Bonus", 28.5, hj["2024_phasedown_sec174"]["metr_net_pct"]),
        ("2025–2026\nOBBBA", 28.5, hj["2025_2026_obbba"]["metr_net_pct"]),
    ]
    gw = pw / len(eras)
    bw = 33
    y0 = sy(0.0)

    for idx, (lbl, lr, cr) in enumerate(eras):
        cx = px + (idx + 0.5) * gw
        # Labor bar
        yl = sy(lr)
        bx_l = cx - bw - 3
        s.append(f'<rect x="{bx_l:.1f}" y="{yl:.1f}" width="{bw}" height="{y0-yl:.1f}" fill="{C_NAVY}" rx="2"/>')
        s.append(f'<text x="{bx_l+bw/2:.1f}" y="{yl-5:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10" font-weight="bold" fill="{C_NAVY}">{lr:.1f}%</text>')

        # Capital METR bar (handles negative subsidy cleanly!)
        yc = sy(cr)
        bx_c = cx + 3
        if cr >= 0:
            s.append(f'<rect x="{bx_c:.1f}" y="{yc:.1f}" width="{bw}" height="{max(2.0, y0-yc):.1f}" fill="{C_RED}" rx="2"/>')
            s.append(f'<text x="{bx_c+bw/2:.1f}" y="{yc-5:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10" font-weight="bold" fill="{C_RED}">+{cr:.1f}%</text>')
        else:
            s.append(f'<rect x="{bx_c:.1f}" y="{y0:.1f}" width="{bw}" height="{yc-y0:.1f}" fill="{C_RED}" rx="2"/>')
            s.append(f'<text x="{bx_c+bw/2:.1f}" y="{yc+12:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10" font-weight="bold" fill="{C_RED}">{cr:.1f}%</text>')

        l1, l2 = lbl.split("\n")
        s.append(f'<text x="{cx:.1f}" y="{py+ph+17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.8" font-weight="bold" fill="{C_TEXT}">{esc(l1)}</text>')
        s.append(f'<text x="{cx:.1f}" y="{py+ph+31}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.8" fill="{C_SUB}">{esc(l2)}</text>')

    # Callout on 2025-2026 OBBBA wedge
    cx_last = px + 3.5 * gw + bw / 2 + 3
    s.append(f'<rect x="{cx_last-58:.1f}" y="{sy(18.5):.1f}" width="112" height="36" fill="#FFF8EC" stroke="{C_AMBER}" stroke-width="1" rx="3"/>')
    s.append(f'<text x="{cx_last-2:.1f}" y="{sy(18.5)+14:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.5" font-weight="bold" fill="{C_AMBER}">100% Expensing</text>')
    s.append(f'<text x="{cx_last-2:.1f}" y="{sy(18.5)+27:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" fill="{C_SUB}">0% equity / -4.4% debt</text>')

    # Legend Panel A
    lx, ly = px, py - 10
    s.append(f'<rect x="{lx}" y="{ly-9}" width="12" height="10" fill="{C_NAVY}" rx="1"/>')
    s.append(f'<text x="{lx+17}" y="{ly}" font-family="{FONT_SANS}" font-size="10.2" fill="{C_TEXT}">Labor effective tax (AMR 2020)</text>')
    s.append(f'<rect x="{lx+192}" y="{ly-9}" width="12" height="10" fill="{C_RED}" rx="1"/>')
    s.append(f'<text x="{lx+209}" y="{ly}" font-family="{FONT_SANS}" font-size="10.2" fill="{C_TEXT}">Equipment/software net METR</text>')

    # Panel B (Right): CBO Federal Revenue Mix
    rx, ry, rw, rh = 590, 122, 492, 276
    s.append(f'<text x="572" y="94" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">B. U.S. Federal Tax Revenue Composition (FY2025–FY2026)</text>')

    s.append(f'<rect x="{rx}" y="{ry-8}" width="{rw}" height="46" fill="#F2F6FA" stroke="#C9D6E4" stroke-width="1" rx="4"/>')
    s.append(f'<text x="{rx+14}" y="{ry+11}" font-family="{FONT_SANS}" font-size="11.2" font-weight="bold" fill="{C_NAVY}">84.1% of FY2025 receipts came from individual income + payroll taxes</text>')
    s.append(f'<text x="{rx+14}" y="{ry+28}" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">Pure labor taxes provide ~two-thirds of revenue (Price &amp; Wenger, 2026); CIT fell toward ~7%.</text>')

    cats = [
        ("Individual Income", 50.7, 50.5, "$2.66T FY25", C_NAVY),
        ("Payroll (FICA/UI)", 33.4, 33.5, "$1.75T FY25", C_TEAL),
        ("Corporate Income", 8.6, 7.2, "$452B → ~$393B", C_RED),
        ("Customs, Excise & Other", 7.3, 8.8, "$378B FY25", C_SLATE),
    ]
    bar_y0 = ry + 64
    row_h = 52
    label_x = rx + 144
    bar_max = 260.0
    xmax = 60.0

    for tick in [0, 15, 30, 45, 60]:
        tx = label_x + (tick / xmax) * bar_max
        s.append(f'<line x1="{tx:.1f}" y1="{bar_y0-6}" x2="{tx:.1f}" y2="{bar_y0 + 4*row_h - 8}" stroke="{C_LIGHT}" stroke-width="1"/>')
        s.append(f'<text x="{tx:.1f}" y="{bar_y0 + 4*row_h + 8}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{C_SUB}">{tick}%</text>')

    for idx, (cname, f25, f26, amt, col) in enumerate(cats):
        by = bar_y0 + idx * row_h
        s.append(f'<text x="{label_x-10}" y="{by+14}" text-anchor="end" font-family="{FONT_SANS}" font-size="10.8" font-weight="bold" fill="{C_TEXT}">{esc(cname)}</text>')
        s.append(f'<text x="{label_x-10}" y="{by+28}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.4" fill="{C_SUB}">{esc(amt)}</text>')

        w25 = (f25 / xmax) * bar_max
        s.append(f'<rect x="{label_x:.1f}" y="{by+2}" width="{w25:.1f}" height="14" fill="{col}" rx="2"/>')
        s.append(f'<text x="{label_x+w25+6:.1f}" y="{by+13}" font-family="{FONT_SANS}" font-size="9.8" font-weight="bold" fill="{col}">{f25:.1f}% (FY25)</text>')

        w26 = (f26 / xmax) * bar_max
        s.append(f'<rect x="{label_x:.1f}" y="{by+19}" width="{w26:.1f}" height="12" fill="{col}" fill-opacity="0.42" rx="2"/>')
        s.append(f'<text x="{label_x+w26+6:.1f}" y="{by+29}" font-family="{FONT_SANS}" font-size="9.4" fill="{C_SUB}">{f26:.1f}% (FY26 est.)</text>')

    s.append(f'<line x1="{label_x:.1f}" y1="{bar_y0-6}" x2="{label_x:.1f}" y2="{bar_y0 + 4*row_h - 8}" stroke="{C_TEXT}" stroke-width="1.2"/>')

    s.extend(svg_footer(
        W, H,
        "Sources: Panel A — Hall-Jorgenson METR (analysis/ge_automation_model.py: 5-yr MACRS, r=5%, δ=15%, 20% debt) under IRC §§ 168(k), 174A (OBBBA 2025); labor rate from Acemoglu et al. (2020).",
        "Panel B — Congressional Budget Office (CBO) FY2025 actual federal receipts ($5.24T total) and FY2026 baseline/Treasury midpoint projections (~$5.5T total).",
    ))
    (FIG_DIR / "fig1_us_tax_wedge_and_revenue.svg").write_text("\n".join(s), encoding="utf-8")


# ===========================================================================
# FIGURE 2: REVENUE-NEUTRAL GENERAL EQUILIBRIUM WELFARE FRONTIER & COUNTERFACTUALS
# ===========================================================================
def build_fig2(data: dict):
    W, H = 1120, 515
    m2 = data["module2_ge_task_model"]
    frontier = m2["welfare_frontier"]
    sc = m2["scenarios"]
    opt_u = m2["optimal_utilitarian"]
    opt_i = m2["optimal_ineq_averse"]

    s = svg_open(
        W, H,
        "Figure 2. General Equilibrium Welfare Frontier and Revenue-Neutral Policy Counterfactuals",
        "CES task GE model (σ=0.80, εL=0.60, εK=0.45; max Walras residual 3.6×10⁻¹²). Left: Revenue-neutral automation surcharge frontier. Right: Scenario comparison.",
    )

    # ---- PANEL A: Revenue-neutral GE Welfare Frontier (auto excise 0% to 30%) ----
    px, py, pw, ph = 82, 118, 448, 290
    s.append(f'<text x="36" y="92" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">A. Revenue-Neutral Welfare &amp; Output Frontier (Recycled to Labor)</text>')

    xmin, xmax = 0.0, 30.0
    ymin, ymax = -4.0, 5.0

    def ax(v: float) -> float:
        return px + ((v - xmin) / (xmax - xmin)) * pw

    def ay(v: float) -> float:
        return py + ph - ((v - ymin) / (ymax - ymin)) * ph

    for tick in [-4, -3, -2, -1, 0, 1, 2, 3, 4, 5]:
        ty = ay(tick)
        sw = "1.3" if tick == 0 else "1"
        scol = C_TEXT if tick == 0 else C_LIGHT
        s.append(f'<line x1="{px}" y1="{ty:.1f}" x2="{px+pw}" y2="{ty:.1f}" stroke="{scol}" stroke-width="{sw}"/>')
        s.append(f'<text x="{px-9}" y="{ty+4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">{tick:+d}%</text>')

    for tick in [0, 5, 10, 15, 20, 25, 30]:
        tx = ax(tick)
        s.append(f'<line x1="{tx:.1f}" y1="{py}" x2="{tx:.1f}" y2="{py+ph}" stroke="{C_LIGHT}" stroke-width="0.8"/>')
        s.append(f'<text x="{tx:.1f}" y="{py+ph+17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{C_SUB}">{tick}%</text>')

    s.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+37}" text-anchor="middle" font-family="{FONT_SANS}" font-size="11" fill="{C_TEXT}">Automating-Capital Surcharge τa (%) — Revenues Recycled to Labor Tax Cut</text>')
    s.append(f'<text x="24" y="{py+ph/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.8" fill="{C_TEXT}" transform="rotate(-90 24 {py+ph/2:.1f})">Change vs. U.S. 2026 Status Quo (%)</text>')

    # Shaded sweet spot (utilitarian positive zone: 0% to 12%)
    pos_x_end = ax(12.0)
    s.append(f'<rect x="{px:.1f}" y="{py}" width="{pos_x_end-px:.1f}" height="{ph}" fill="{C_TEAL}" fill-opacity="0.08"/>')
    s.append(f'<text x="{(px+pos_x_end)/2:.1f}" y="{py+16}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.2" font-weight="bold" fill="{C_TEAL}">Efficiency-improving</text>')
    s.append(f'<text x="{(px+pos_x_end)/2:.1f}" y="{py+28}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" fill="{C_SUB}">(CEV_util &gt; 0)</text>')

    # Curves
    pts_util = " ".join(f"{ax(d['auto_excise_pct']):.1f},{ay(d['cev_util_pct']):.1f}" for d in frontier)
    pts_ineq = " ".join(f"{ax(d['auto_excise_pct']):.1f},{ay(d['cev_ineq_pct']):.1f}" for d in frontier)
    pts_dl = " ".join(f"{ax(d['auto_excise_pct']):.1f},{ay(d['dL_pct']):.1f}" for d in frontier)
    pts_dy = " ".join(f"{ax(d['auto_excise_pct']):.1f},{ay(d['dY_net_pct']):.1f}" for d in frontier)

    s.append(f'<polyline points="{pts_ineq}" fill="none" stroke="{C_NAVY}" stroke-width="2.6"/>')
    s.append(f'<polyline points="{pts_dl}" fill="none" stroke="{C_TEAL}" stroke-width="2.1" stroke-dasharray="6,3"/>')
    s.append(f'<polyline points="{pts_dy}" fill="none" stroke="{C_AMBER}" stroke-width="2.0" stroke-dasharray="3,2"/>')
    s.append(f'<polyline points="{pts_util}" fill="none" stroke="{C_RED}" stroke-width="2.5"/>')

    # Optimal markers
    ux, uy = ax(opt_u["auto_excise_pct"]), ay(opt_u["cev_util_pct"])
    ix, iy = ax(opt_i["auto_excise_pct"]), ay(opt_i["cev_ineq_pct"])
    s.append(f'<circle cx="{ux:.1f}" cy="{uy:.1f}" r="4.8" fill="{C_RED}" stroke="{C_BG}" stroke-width="1.5"/>')
    s.append(f'<text x="{ux+6:.1f}" y="{uy-9:.1f}" font-family="{FONT_SANS}" font-size="9.2" font-weight="bold" fill="{C_RED}">Util. opt: {opt_u["auto_excise_pct"]}% ({opt_u["cev_util_pct"]:+.2f}%)</text>')

    s.append(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="4.8" fill="{C_NAVY}" stroke="{C_BG}" stroke-width="1.5"/>')
    s.append(f'<text x="{ix:.1f}" y="{iy-10:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.2" font-weight="bold" fill="{C_NAVY}">Ineq. opt: {opt_i["auto_excise_pct"]}% (Ω≈0.99)</text>')

    # Legend bottom-left
    lx, ly = px + 10, py + ph - 66
    s.append(f'<rect x="{lx-5}" y="{ly-11}" width="212" height="70" fill="{C_BG}" fill-opacity="0.93" stroke="{C_LIGHT}" stroke-width="1" rx="3"/>')
    for idx, (lbl, col, dash) in enumerate([
        ("Inequality-averse CEV (ρ=0.75)", C_NAVY, "none"),
        ("Employment change ΔL (%)", C_TEAL, "6,3"),
        ("Net output change ΔY_net (%)", C_AMBER, "3,2"),
        ("Utilitarian CEV (ρ=0)", C_RED, "none"),
    ]):
        yy = ly + idx * 16
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<line x1="{lx}" y1="{yy}" x2="{lx+20}" y2="{yy}" stroke="{col}" stroke-width="2.3"{da}/>')
        s.append(f'<text x="{lx+26}" y="{yy+3.5}" font-family="{FONT_SANS}" font-size="9.4" fill="{C_TEXT}">{esc(lbl)}</text>')

    s.append(f'<line x1="{px}" y1="{py}" x2="{px}" y2="{py+ph}" stroke="{C_TEXT}" stroke-width="1.2"/>')

    # ---- PANEL B: Counterfactual Policy Comparison (Horizontal grouped bars) ----
    rx, ry, rw, rh = 720, 118, 360, 290
    s.append(f'<text x="565" y="92" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">B. Counterfactual Comparison (ΔL, ΔY_net, Utilitarian CEV)</text>')

    items = [
        ("Econ. Depreciation Parity", "τKa=25%, cut labor tax", sc["econ_depreciation_parity"]),
        ("Second-Best 10% Auto Tax", "Keep τKa=5%, +10% surcharge", sc["second_best_10pct_auto_tax"]),
        ("Rebalance + 5% Transition", "τKa=25% + 5% surcharge", sc["rebalance_plus_5pct_auto"]),
        ("Heavy 25% Punitive AI Tax", "τKa=25% + 25% surcharge", sc["heavy_punitive_25pct_ai_tax"]),
        ("Open-Economy Parity (εK=∞)", "Unilateral mobile-capital test", sc["open_econ_parity_sensitivity"]),
        ("Leaky 25% Hiring Subsidy", "80% inframarginal + 25.6% VAT", sc["open_ended_hiring_subsidy_leaky"]),
    ]

    bmin, bmax = -12.0, 6.0
    def bx(v: float) -> float:
        return rx + ((v - bmin) / (bmax - bmin)) * rw

    x0 = bx(0.0)
    for tick in [-12, -9, -6, -3, 0, 3, 6]:
        tx = bx(tick)
        sw = "1.3" if tick == 0 else "1"
        scol = C_TEXT if tick == 0 else C_LIGHT
        s.append(f'<line x1="{tx:.1f}" y1="{ry}" x2="{tx:.1f}" y2="{ry+rh}" stroke="{scol}" stroke-width="{sw}"/>')
        s.append(f'<text x="{tx:.1f}" y="{ry+rh+17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">{tick:+d}%</text>')
    s.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+37}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.8" fill="{C_TEXT}">Percentage Change Relative to U.S. 2026 Status Quo</text>')

    row_h = rh / len(items)
    for idx, (name, sub, d) in enumerate(items):
        cy = ry + idx * row_h
        s.append(f'<text x="{rx-10}" y="{cy+18}" text-anchor="end" font-family="{FONT_SANS}" font-size="10.3" font-weight="bold" fill="{C_TEXT}">{esc(name)}</text>')
        s.append(f'<text x="{rx-10}" y="{cy+31}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.9" fill="{C_SUB}">{esc(sub)}</text>')

        vals = [
            (d["dL_pct"], C_TEAL, 5),
            (d["dY_net_pct"], C_AMBER, 17),
            (d["cev_utilitarian_pct"], C_RED, 29),
        ]
        for val, col, dy in vals:
            x_end = bx(max(bmin, min(bmax, val)))
            x_start = min(x0, x_end)
            bw = max(2.0, abs(x_end - x0))
            s.append(f'<rect x="{x_start:.1f}" y="{cy+dy:.1f}" width="{bw:.1f}" height="9.5" fill="{col}" rx="1.5"/>')
            if val >= 0:
                s.append(f'<text x="{x_end+4:.1f}" y="{cy+dy+8:.1f}" font-family="{FONT_SANS}" font-size="8.6" font-weight="bold" fill="{col}">{val:+.1f}%</text>')
            else:
                s.append(f'<text x="{x_end-4:.1f}" y="{cy+dy+8:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="8.6" font-weight="bold" fill="{col}">{val:+.1f}%</text>')

    # Mini legend top of Panel B
    s.append(f'<rect x="{rx}" y="{ry-16}" width="10" height="8" fill="{C_TEAL}" rx="1"/>')
    s.append(f'<text x="{rx+14}" y="{ry-9}" font-family="{FONT_SANS}" font-size="9.5" fill="{C_TEXT}">Employment ΔL</text>')
    s.append(f'<rect x="{rx+106}" y="{ry-16}" width="10" height="8" fill="{C_AMBER}" rx="1"/>')
    s.append(f'<text x="{rx+120}" y="{ry-9}" font-family="{FONT_SANS}" font-size="9.5" fill="{C_TEXT}">Net Output ΔY</text>')
    s.append(f'<rect x="{rx+210}" y="{ry-16}" width="10" height="8" fill="{C_RED}" rx="1"/>')
    s.append(f'<text x="{rx+224}" y="{ry-9}" font-family="{FONT_SANS}" font-size="9.5" fill="{C_TEXT}">Utilitarian CEV</text>')

    s.extend(svg_footer(
        W, H,
        "Notes: Revenue-neutral steady-state GE solutions from analysis/ge_automation_model.py holding real government spending G fixed at the U.S. 2026 baseline.",
        "Utilitarian CEV includes exact GHH labor and capital-supply disutilities (Envelope Theorem); Open-Economy sensitivity sets εK = ∞ (Harberger/Chamley-Judd benchmark).",
    ))
    (FIG_DIR / "fig2_ge_welfare_frontier.svg").write_text("\n".join(s), encoding="utf-8")


# ===========================================================================
# FIGURE 3: DYNAMIC TRANSITION OPTIMAL TAX PATH & OPEN-ECONOMY TRADE TIPPING POINT
# ===========================================================================
def build_fig3(data: dict):
    W, H = 1120, 505
    m3 = data["module3_dynamic_transition"]
    m4 = data["module4_open_economy_trade"]
    s = svg_open(
        W, H,
        "Figure 3. Dynamic Optimal Transition Path and Open-Economy Competitiveness Constraints",
        "Left: 30-year optimal transition automation tax under borrowing constraints (Beraja-Zorzi calibration). Right: Two-sector Armington trade employment response.",
    )

    # ---- PANEL A: 30-year Dynamic Transition Path ----
    px, py, pw, ph = 82, 118, 446, 285
    s.append(f'<text x="36" y="92" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">A. Optimal Time-Varying Automation Tax τa*(t) vs. Displaced Stock</text>')

    def tx(t: float) -> float:
        return px + (t / 30.0) * pw

    # Left axis: Tax rate (0% to 16%); Right axis: Displaced labor stock (0% to 16%) — same clean 0-16% scale!
    ymax = 16.0
    def ty(v: float) -> float:
        return py + ph - (v / ymax) * ph

    for tick in [0, 4, 8, 12, 16]:
        yy = ty(tick)
        s.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="{C_LIGHT}" stroke-width="1"/>')
        s.append(f'<text x="{px-9}" y="{yy+4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">{tick}%</text>')
    for t_tick in [0, 5, 10, 15, 20, 25, 30]:
        xx = tx(t_tick)
        s.append(f'<line x1="{xx:.1f}" y1="{py}" x2="{xx:.1f}" y2="{py+ph}" stroke="{C_LIGHT}" stroke-width="0.8"/>')
        s.append(f'<text x="{xx:.1f}" y="{py+ph+17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{C_SUB}">Yr {t_tick}</text>')

    s.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+37}" text-anchor="middle" font-family="{FONT_SANS}" font-size="11" fill="{C_TEXT}">Years Following AI Cost-Decline Shock (t)</text>')
    s.append(f'<text x="26" y="{py+ph/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.8" fill="{C_TEXT}" transform="rotate(-90 26 {py+ph/2:.1f})">Tax Rate / Displaced Worker Pool (%)</text>')

    opt_path = m3["optimal_transition"]["path"]
    lf_path = m3["laissez_faire"]["path"]

    # Shaded area under optimal tax path
    area_pts = [f"{tx(0):.1f},{ty(0):.1f}"] + [f"{tx(r['t']):.1f},{ty(r['tau_pct']):.1f}" for r in opt_path] + [f"{tx(30):.1f},{ty(0):.1f}"]
    s.append(f'<polygon points="{" ".join(area_pts)}" fill="{C_NAVY}" fill-opacity="0.14"/>')

    pts_tau = " ".join(f"{tx(r['t']):.1f},{ty(r['tau_pct']):.1f}" for r in opt_path)
    pts_ulf = " ".join(f"{tx(r['t']):.1f},{ty(r['u_displaced_pct']):.1f}" for r in lf_path)
    pts_uopt = " ".join(f"{tx(r['t']):.1f},{ty(r['u_displaced_pct']):.1f}" for r in opt_path)

    # Permanent 15% benchmark line
    s.append(f'<line x1="{px}" y1="{ty(15.0):.1f}" x2="{px+pw}" y2="{ty(15.0):.1f}" stroke="{C_RED}" stroke-width="1.3" stroke-dasharray="4,3"/>')
    s.append(f'<text x="{px+pw-4}" y="{ty(15.0)-4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.3" font-weight="bold" fill="{C_RED}">Permanent 15% tax (PV welfare: {m3["permanent_15pct_tax"]["welfare_gain_vs_lf_pct"]:+.3f}%)</text>')

    s.append(f'<polyline points="{pts_ulf}" fill="none" stroke="{C_AMBER}" stroke-width="2.1" stroke-dasharray="6,3"/>')
    s.append(f'<polyline points="{pts_uopt}" fill="none" stroke="{C_TEAL}" stroke-width="2.1"/>')
    s.append(f'<polyline points="{pts_tau}" fill="none" stroke="{C_NAVY}" stroke-width="2.8"/>')

    # Peak annotation (cleanly positioned below peak, zero collision)
    pk = max(opt_path, key=lambda r: r["tau_pct"])
    s.append(f'<circle cx="{tx(pk["t"]):.1f}" cy="{ty(pk["tau_pct"]):.1f}" r="4.5" fill="{C_NAVY}" stroke="{C_BG}" stroke-width="1.5"/>')
    s.append(f'<text x="{tx(pk["t"])+4:.1f}" y="{ty(pk["tau_pct"])+18:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.4" font-weight="bold" fill="{C_NAVY}">Peak τa* = {pk["tau_pct"]:.1f}% (Yr {pk["t"]}) → 0% by Yr 16</text>')

    # Legend Panel A (cleanly in upper-right empty space below 15% line)
    lgx, lgy = px + 196, py + 40
    s.append(f'<rect x="{lgx-6}" y="{lgy-11}" width="250" height="58" fill="{C_BG}" fill-opacity="0.94" stroke="{C_LIGHT}" stroke-width="1" rx="3"/>')
    for idx, (lbl, col, dash) in enumerate([
        (f"Optimal transition tax τa*(t) ({m3['optimal_transition']['welfare_gain_vs_lf_pct']:+.3f}%)", C_NAVY, "none"),
        (f"Displaced stock: Laissez-faire (pk {m3['laissez_faire']['peak_displaced_pct']:.1f}%)", C_AMBER, "6,3"),
        (f"Displaced stock: Optimal tax (pk {m3['optimal_transition']['peak_displaced_pct']:.1f}%)", C_TEAL, "none"),
    ]):
        yy = lgy + idx * 17
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<line x1="{lgx}" y1="{yy}" x2="{lgx+20}" y2="{yy}" stroke="{col}" stroke-width="2.3"{da}/>')
        s.append(f'<text x="{lgx+26}" y="{yy+3.5}" font-family="{FONT_SANS}" font-size="9.2" fill="{C_TEXT}">{esc(lbl)}</text>')

    s.append(f'<line x1="{px}" y1="{py}" x2="{px}" y2="{py+ph}" stroke="{C_TEXT}" stroke-width="1.2"/>')
    s.append(f'<line x1="{px}" y1="{py+ph}" x2="{px+pw}" y2="{py+ph}" stroke="{C_TEXT}" stroke-width="1.2"/>')

    # ---- PANEL B: Open-Economy Armington Trade Competitiveness ----
    rx, ry, rw, rh = 616, 118, 464, 285
    s.append(f'<text x="576" y="92" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">B. Open-Economy Armington Trade: Unilateral vs. Rebalanced Tax</text>')

    u_sw = m4["unilateral_sweep"]
    r_sw = m4["rebalanced_sweep"]
    xmin_b, xmax_b = 0.0, 35.0
    ymin_b, ymax_b = -36.0, 20.0

    def bx(v: float) -> float:
        return rx + ((v - xmin_b) / (xmax_b - xmin_b)) * rw

    def by(v: float) -> float:
        return ry + rh - ((v - ymin_b) / (ymax_b - ymin_b)) * rh

    for tick in [-30, -20, -10, 0, 10, 20]:
        yy = by(tick)
        sw = "1.3" if tick == 0 else "1"
        scol = C_TEXT if tick == 0 else C_LIGHT
        s.append(f'<line x1="{rx}" y1="{yy:.1f}" x2="{rx+rw}" y2="{yy:.1f}" stroke="{scol}" stroke-width="{sw}"/>')
        s.append(f'<text x="{rx-8}" y="{yy+4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">{tick:+d}%</text>')
    for tick in [0, 5, 10, 15, 20, 25, 30, 35]:
        xx = bx(tick)
        s.append(f'<line x1="{xx:.1f}" y1="{ry}" x2="{xx:.1f}" y2="{ry+rh}" stroke="{C_LIGHT}" stroke-width="0.8"/>')
        s.append(f'<text x="{xx:.1f}" y="{ry+rh+17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">{tick}%</text>')

    s.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+37}" text-anchor="middle" font-family="{FONT_SANS}" font-size="11" fill="{C_TEXT}">Domestic Automation / AI Tax Rate τa (%) — Foreign Rate = 0%</text>')
    s.append(f'<text x="568" y="{ry+rh/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{C_TEXT}" transform="rotate(-90 568 {ry+rh/2:.1f})">Domestic Employment Change (%)</text>')

    # Plot 4 clear curves
    pts_ut = " ".join(f"{bx(d['tau_a_pct']):.1f},{by(d['tradable_emp_pct']):.1f}" for d in u_sw)
    pts_un = " ".join(f"{bx(d['tau_a_pct']):.1f},{by(d['nontradable_emp_pct']):.1f}" for d in u_sw)
    pts_ua = " ".join(f"{bx(d['tau_a_pct']):.1f},{by(d['aggregate_emp_pct']):.1f}" for d in u_sw)
    pts_ra = " ".join(f"{bx(d['tau_a_pct']):.1f},{by(d['aggregate_emp_pct']):.1f}" for d in r_sw)
    pts_rt = " ".join(f"{bx(d['tau_a_pct']):.1f},{by(d['tradable_emp_pct']):.1f}" for d in r_sw)

    s.append(f'<polyline points="{pts_ra}" fill="none" stroke="{C_TEAL}" stroke-width="2.6"/>')
    s.append(f'<polyline points="{pts_un}" fill="none" stroke="{C_NAVY}" stroke-width="2.0" stroke-dasharray="6,3"/>')
    s.append(f'<polyline points="{pts_rt}" fill="none" stroke="{C_AMBER}" stroke-width="2.0" stroke-dasharray="3,2"/>')
    s.append(f'<polyline points="{pts_ua}" fill="none" stroke="{C_SLATE}" stroke-width="2.2"/>')
    s.append(f'<polyline points="{pts_ut}" fill="none" stroke="{C_RED}" stroke-width="2.7"/>')

    # Reference callout at tau_a = 15%
    u15 = u_sw[15]
    r15 = r_sw[15]
    s.append(f'<line x1="{bx(15):.1f}" y1="{ry}" x2="{bx(15):.1f}" y2="{ry+rh}" stroke="{C_SLATE}" stroke-width="1" stroke-dasharray="2,2"/>')
    s.append(f'<circle cx="{bx(15):.1f}" cy="{by(u15["tradable_emp_pct"]):.1f}" r="4.2" fill="{C_RED}" stroke="{C_BG}" stroke-width="1.3"/>')
    s.append(f'<text x="{bx(15)+7:.1f}" y="{by(u15["tradable_emp_pct"])-6:.1f}" font-family="{FONT_SANS}" font-size="9.3" font-weight="bold" fill="{C_RED}">Tradable: {u15["tradable_emp_pct"]:+.1f}% (share {u15["tradable_mkt_share_pct"]:+.1f}%)</text>')

    s.append(f'<circle cx="{bx(15):.1f}" cy="{by(r15["aggregate_emp_pct"]):.1f}" r="4.2" fill="{C_TEAL}" stroke="{C_BG}" stroke-width="1.3"/>')
    s.append(f'<text x="{bx(15)+7:.1f}" y="{by(r15["aggregate_emp_pct"])+13:.1f}" font-family="{FONT_SANS}" font-size="9.3" font-weight="bold" fill="{C_TEAL}">Rebalanced agg.: {r15["aggregate_emp_pct"]:+.1f}%</text>')

    # Legend bottom-left of Panel B
    lgx2, lgy2 = rx + 10, ry + rh - 82
    s.append(f'<rect x="{lgx2-5}" y="{lgy2-10}" width="256" height="84" fill="{C_BG}" fill-opacity="0.93" stroke="{C_LIGHT}" stroke-width="1" rx="3"/>')
    for idx, (lbl, col, dash) in enumerate([
        ("Rebalanced (w/ payroll cut): Aggregate", C_TEAL, "none"),
        ("Unilateral tax: Non-tradables (ηN=0.6)", C_NAVY, "6,3"),
        ("Rebalanced (w/ payroll cut): Tradables", C_AMBER, "3,2"),
        ("Unilateral tax: Aggregate (30/70 mix)", C_SLATE, "none"),
        ("Unilateral tax: Tradables (ηT=4.0)", C_RED, "none"),
    ]):
        yy = lgy2 + idx * 15.5
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<line x1="{lgx2}" y1="{yy}" x2="{lgx2+20}" y2="{yy}" stroke="{col}" stroke-width="2.3"{da}/>')
        s.append(f'<text x="{lgx2+26}" y="{yy+3.5}" font-family="{FONT_SANS}" font-size="9.0" fill="{C_TEXT}">{esc(lbl)}</text>')

    s.append(f'<line x1="{rx}" y1="{ry}" x2="{rx}" y2="{ry+rh}" stroke="{C_TEXT}" stroke-width="1.2"/>')

    s.extend(svg_footer(
        W, H,
        "Notes: Panel A solves the 30-year transition problem (β=0.96, reallocation rate λ=16%/yr, borrowing-constraint curvature κ=1.35) via coordinate ascent (Beraja & Zorzi 2025, REStud).",
        "Panel B evaluates d ln L_s / d ln(1+τa) = s_{K,s}·(σ - η_s) with σ=1.50, ηT=4.0, ηN=0.6; unilateral taxes cut tradable jobs when ηT > σ, whereas payroll-offset rebalancing preserves competitiveness.",
    ))
    (FIG_DIR / "fig3_dynamic_transition_and_trade.svg").write_text("\n".join(s), encoding="utf-8")


# ===========================================================================
# FIGURE 4: RAND PROGRESSIVE Pi/L FOC, IMPLICIT WEDGE & CONGLOMERATE ARBITRAGE
# ===========================================================================
def build_fig4(data: dict):
    W, H = 1120, 505
    m5 = data["module5_rand_progressive_tax"]
    curve = m5["schedule_curve"]
    fsw = m5["firm_sweep"]
    kp = m5["key_firm_points"]["rand_progressive"]
    arb = m5["conglomerate_merger_arbitrage"]

    s = svg_open(
        W, H,
        "Figure 4. Progressive Profit-per-Worker Taxation: First-Order Condition & Firm Adoption",
        "RAND framework (Price & Wenger, Aug 2026). Left: Effective/marginal tax & derived implicit retention wedge Σ_RAND(πL). Right: Net profit gain from 50% AI substitution.",
    )

    # ---- PANEL A: ETR, MTR & Derived Implicit Wedge Sigma_RAND(pi_L) ----
    px, py, pw, ph = 82, 118, 428, 285
    s.append(f'<text x="36" y="92" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">A. Progressive Π/L Schedule &amp; Implicit Retention Wedge Σ_RAND</text>')

    xmax_k = 2000.0
    ymax_r = 45.0     # Left axis: tax rate %
    ymax_sig = 300.0  # Right axis: Sigma_RAND in $k per worker

    def ax(k: float) -> float:
        return px + (k / xmax_k) * pw

    def ay_r(r: float) -> float:
        return py + ph - (r / ymax_r) * ph

    def ay_s(sk: float) -> float:
        return py + ph - (sk / ymax_sig) * ph

    for tick in [0, 10, 20, 30, 40]:
        yy = ay_r(tick)
        s.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="{C_LIGHT}" stroke-width="1"/>')
        s.append(f'<text x="{px-9}" y="{yy+4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="10.2" fill="{C_NAVY}">{tick}%</text>')
    for tick in [0, 100, 200, 300]:
        yy = ay_s(tick)
        s.append(f'<text x="{px+pw+8}" y="{yy+4:.1f}" text-anchor="start" font-family="{FONT_SANS}" font-size="10.2" fill="{C_RED}">${tick}k</text>')
    for tick in [0, 500, 1000, 1500, 2000]:
        xx = ax(tick)
        s.append(f'<line x1="{xx:.1f}" y1="{py}" x2="{xx:.1f}" y2="{py+ph}" stroke="{C_LIGHT}" stroke-width="0.8"/>')
        lbl = "$0" if tick == 0 else (f"${tick}k" if tick < 1000 else f"${tick/1000:.1f}M")
        s.append(f'<text x="{xx:.1f}" y="{py+ph+17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">{lbl}</text>')

    s.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+37}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.8" fill="{C_TEXT}">Pre-Tax Profit per Full-Time Equivalent Worker (πL = Π / L)</text>')
    s.append(f'<text x="24" y="{py+ph/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{C_NAVY}" transform="rotate(-90 24 {py+ph/2:.1f})">Corporate Tax Rate (%)</text>')
    s.append(f'<text x="554" y="{py+ph/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.2" fill="{C_RED}" transform="rotate(90 554 {py+ph/2:.1f})">Implicit Retention Wedge Σ_RAND ($k/FTE)</text>')

    # Flat 21% line
    s.append(f'<line x1="{px}" y1="{ay_r(21.0):.1f}" x2="{px+pw}" y2="{ay_r(21.0):.1f}" stroke="{C_SLATE}" stroke-width="1.3" stroke-dasharray="5,3"/>')

    pts_mtr = " ".join(f"{ax(d['ppw']/1000.0):.1f},{ay_r(d['mtr_pct']):.1f}" for d in curve)
    pts_etr = " ".join(f"{ax(d['ppw']/1000.0):.1f},{ay_r(d['etr_pct']):.1f}" for d in curve)
    pts_sig = " ".join(f"{ax(d['ppw']/1000.0):.1f},{ay_s(d['sigma_rand_usd']/1000.0):.1f}" for d in curve)

    s.append(f'<polyline points="{pts_mtr}" fill="none" stroke="{C_TEAL}" stroke-width="1.8" stroke-dasharray="4,2"/>')
    s.append(f'<polyline points="{pts_etr}" fill="none" stroke="{C_NAVY}" stroke-width="2.6"/>')
    s.append(f'<polyline points="{pts_sig}" fill="none" stroke="{C_RED}" stroke-width="2.6"/>')

    # Conglomerate arbitrage callout box
    s.append(f'<rect x="{px+12}" y="{py+10}" width="268" height="58" fill="#FFF4F4" stroke="{C_RED}" stroke-width="1" rx="3"/>')
    s.append(f'<text x="{px+20}" y="{py+25}" font-family="{FONT_SANS}" font-size="9.6" font-weight="bold" fill="{C_RED}">Conglomerate Dilution Arbitrage (FOC Bounty):</text>')
    s.append(f'<text x="{px+20}" y="{py+40}" font-family="{FONT_SANS}" font-size="9.1" fill="{C_TEXT}">AI Lab ($2M/FTE) + Retail ($20k/FTE) merger cuts</text>')
    s.append(f'<text x="{px+20}" y="{py+54}" font-family="{FONT_SANS}" font-size="9.1" fill="{C_TEXT}">combined tax by ${arb["annual_tax_windfall_m"]:.1f}M/yr (-{arb["tax_bill_reduction_pct"]:.1f}%) with 0 new hires.</text>')

    # Legend Panel A (bottom-right)
    lgx, lgy = px + 216, py + ph - 52
    s.append(f'<rect x="{lgx-5}" y="{lgy-10}" width="206" height="54" fill="{C_BG}" fill-opacity="0.93" stroke="{C_LIGHT}" stroke-width="1" rx="3"/>')
    for idx, (lbl, col, dash) in enumerate([
        ("Effective rate τ̄(πL) (left)", C_NAVY, "none"),
        ("Marginal rate τ′(πL) (left)", C_TEAL, "4,2"),
        ("FOC wedge Σ_RAND (right)", C_RED, "none"),
    ]):
        yy = lgy + idx * 15.5
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<line x1="{lgx}" y1="{yy}" x2="{lgx+18}" y2="{yy}" stroke="{col}" stroke-width="2.3"{da}/>')
        s.append(f'<text x="{lgx+24}" y="{yy+3.5}" font-family="{FONT_SANS}" font-size="9.2" fill="{C_TEXT}">{esc(lbl)}</text>')

    s.append(f'<line x1="{px}" y1="{py}" x2="{px}" y2="{py+ph}" stroke="{C_TEXT}" stroke-width="1.2"/>')
    s.append(f'<line x1="{px}" y1="{py+ph}" x2="{px+pw}" y2="{py+ph}" stroke="{C_TEXT}" stroke-width="1.2"/>')

    # ---- PANEL B: Firm After-Tax Profit Change Across AI Productivity Multipliers ----
    rx, ry, rw, rh = 626, 118, 454, 285
    s.append(f'<text x="588" y="92" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">B. After-Tax Profit Gain from 50% AI Substitution (100→50 FTE)</text>')

    p_min, p_max = 0.90, 3.00
    g_min, g_max = -10.0, 34.0

    def bx(pm: float) -> float:
        return rx + ((pm - p_min) / (p_max - p_min)) * rw

    def by(gp: float) -> float:
        return ry + rh - ((gp - g_min) / (g_max - g_min)) * rh

    for tick in [-10, 0, 10, 20, 30]:
        yy = by(tick)
        sw = "1.3" if tick == 0 else "1"
        scol = C_TEXT if tick == 0 else C_LIGHT
        s.append(f'<line x1="{rx}" y1="{yy:.1f}" x2="{rx+rw}" y2="{yy:.1f}" stroke="{scol}" stroke-width="{sw}"/>')
        s.append(f'<text x="{rx-8}" y="{yy+4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">{tick:+d}%</text>')
    for tick in [1.0, 1.5, 2.0, 2.5, 3.0]:
        xx = bx(tick)
        s.append(f'<line x1="{xx:.1f}" y1="{ry}" x2="{xx:.1f}" y2="{ry+rh}" stroke="{C_LIGHT}" stroke-width="0.8"/>')
        s.append(f'<text x="{xx:.1f}" y="{ry+rh+17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">{tick:.1f}×</text>')

    s.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+37}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.8" fill="{C_TEXT}">Pre-Tax AI Productivity-to-Cost Multiplier (π)</text>')
    s.append(f'<text x="582" y="{ry+rh/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{C_TEXT}" transform="rotate(-90 582 {ry+rh/2:.1f})">Change in Net After-Tax Profit (%)</text>')

    # Shaded so-so AI band
    s.append(f'<rect x="{bx(0.90):.1f}" y="{ry}" width="{bx(1.20)-bx(0.90):.1f}" height="{rh}" fill="{C_RED}" fill-opacity="0.08"/>')
    s.append(f'<text x="{bx(1.05):.1f}" y="{ry+16}" text-anchor="middle" font-family="{FONT_SANS}" font-size="9.4" font-weight="bold" fill="{C_RED}">So-so AI</text>')
    s.append(f'<text x="{bx(1.05):.1f}" y="{ry+28}" text-anchor="middle" font-family="{FONT_SANS}" font-size="8.6" fill="{C_SUB}">(π ≤ 1.2×)</text>')

    styles = [
        ("status_quo", "U.S. Status Quo (21% flat, 7.65% FICA, 100% exp.)", C_RED, "none"),
        ("factor_neutral", "Factor-Neutral (21% flat, 3.5% FICA, econ. dep.)", C_TEAL, "6,3"),
        ("rand_progressive", "RAND Progressive Π/L + 3.5% FICA", C_NAVY, "none"),
    ]
    for key, lbl, col, dash in styles:
        pts = " ".join(f"{bx(d['pi_mult']):.1f},{by(d['net_profit_change_pct']):.1f}" for d in fsw[key])
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"{da}/>')

    # Key takeaway callout box
    s.append(f'<rect x="{bx(1.48):.1f}" y="{by(7.5):.1f}" width="318" height="60" fill="#F4F7FA" stroke="#C9D6E4" stroke-width="1" rx="3"/>')
    s.append(f'<text x="{bx(1.48)+10:.1f}" y="{by(7.5)+16:.1f}" font-family="{FONT_SANS}" font-size="9.8" font-weight="bold" fill="{C_NAVY}">Self-Screening Property of Progressive Π/L:</text>')
    s.append(f'<text x="{bx(1.48)+10:.1f}" y="{by(7.5)+32:.1f}" font-family="{FONT_SANS}" font-size="9.3" fill="{C_TEXT}">• At π = 1.05×: deters tax-driven layoffs ({kp["pi_1.05"]["net_profit_change_pct"]:+.1f}% net profit)</text>')
    s.append(f'<text x="{bx(1.48)+10:.1f}" y="{by(7.5)+47:.1f}" font-family="{FONT_SANS}" font-size="9.3" fill="{C_TEXT}">• At π = 2.50×: firms still adopt ({kp["pi_2.50"]["net_profit_change_pct"]:+.1f}% profit, +${kp["pi_2.50"]["treasury_change_m"]:.2f}M tax)</text>')

    # Legend top-right
    lgx2, lgy2 = rx + 114, ry + 14
    s.append(f'<rect x="{lgx2-6}" y="{lgy2-10}" width="338" height="54" fill="{C_BG}" fill-opacity="0.93" stroke="{C_LIGHT}" stroke-width="1" rx="3"/>')
    for idx, (_, lbl, col, dash) in enumerate(styles):
        yy = lgy2 + idx * 16.5
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<line x1="{lgx2}" y1="{yy}" x2="{lgx2+20}" y2="{yy}" stroke="{col}" stroke-width="2.4"{da}/>')
        s.append(f'<text x="{lgx2+26}" y="{yy+3.5}" font-family="{FONT_SANS}" font-size="9.2" fill="{C_TEXT}">{esc(lbl)}</text>')

    s.append(f'<line x1="{rx}" y1="{ry}" x2="{rx}" y2="{ry+rh}" stroke="{C_TEXT}" stroke-width="1.2"/>')

    s.extend(svg_footer(
        W, H,
        "Notes: Exact FOC implicit retention wedge Σ_RAND(πL) = πL·(τ′(πL) − τ̄(πL)) / (1 − τ′(πL)) derived in Section 4.3; marginal brackets 15% (≤$50k), 21%, 28%, 35%, 42% (>$1.5M).",
        "Panel B models a 100-FTE firm ($80k wage, $10M baseline EBT = $100k/FTE) replacing 50% of tasks. Conglomerate arbitrage shows why line-of-business anti-abuse rules are mandatory.",
    ))
    (FIG_DIR / "fig4_rand_foc_and_arbitrage.svg").write_text("\n".join(s), encoding="utf-8")


# ===========================================================================
# FIGURE 5: EMPIRICAL HIRING-CREDIT LEAKAGE & 10-YEAR FISCAL BLOWUP
# ===========================================================================
def build_fig5(data: dict):
    W, H = 1120, 495
    m6 = data["module6_hiring_subsidy_fiscal"]
    s = svg_open(
        W, H,
        "Figure 5. Why Open-Ended Human-Hiring Subsidies Fail: Empirical Leakage and Fiscal Dynamics",
        "Left: Empirical inframarginality in WOTC (96%) and ERC fiscal overrun (2.7×). Right: 10-year annual fiscal cost (% of GDP) to offset falling AI costs.",
    )

    # ---- PANEL A: Empirical WOTC & ERC Evidence ----
    px, py, pw, ph = 42, 118, 480, 280
    s.append(f'<text x="36" y="92" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">A. Empirical Track Record of U.S. Employment Tax Credits</text>')

    # B1: WOTC 96% inframarginal
    s.append(f'<text x="{px}" y="{py+16}" font-family="{FONT_SANS}" font-size="11.2" font-weight="bold" fill="{C_TEXT}">1. Work Opportunity Tax Credit (WOTC): 96% Inframarginal Hires</text>')
    s.append(f'<text x="{px}" y="{py+32}" font-family="{FONT_SANS}" font-size="9.8" fill="{C_SUB}">Jain, Mommaerts &amp; Weaver (May 2026, NBER WP 35229) · &gt;$1.5B/yr, &gt;2M claims/yr</text>')

    by1 = py + 44
    w_inf = pw * 0.96
    w_mar = pw * 0.04
    s.append(f'<rect x="{px}" y="{by1}" width="{w_inf:.1f}" height="34" fill="{C_RED}" rx="3"/>')
    s.append(f'<rect x="{px+w_inf+2:.1f}" y="{by1}" width="{max(14.0, w_mar-2):.1f}" height="34" fill="{C_TEAL}" rx="3"/>')
    s.append(f'<text x="{px+w_inf/2:.1f}" y="{by1+21}" text-anchor="middle" font-family="{FONT_SANS}" font-size="11.5" font-weight="bold" fill="{C_BG}">96% Would Have Been Hired Anyway (Windfall)</text>')
    s.append(f'<text x="{px+pw:.1f}" y="{by1+50}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.8" font-weight="bold" fill="{C_TEAL}">~4% marginal net hires</text>')

    s.append(f'<line x1="{px}" y1="{py+112}" x2="{px+pw}" y2="{py+112}" stroke="{C_LIGHT}" stroke-width="1"/>')

    # B2: ERC $85B -> $230B+
    s.append(f'<text x="{px}" y="{py+136}" font-family="{FONT_SANS}" font-size="11.2" font-weight="bold" fill="{C_TEXT}">2. Employee Retention Credit (ERC): 2.7× Cost Escalation</text>')
    s.append(f'<text x="{px}" y="{py+152}" font-family="{FONT_SANS}" font-size="9.8" fill="{C_SUB}">Initial JCT score vs. reported outlays prior to Sept. 2023 IRS moratorium (GAO/IRS)</text>')

    by2 = py + 168
    erc_max = 265.0
    bw_max = pw - 118
    w_est = (85.0 / erc_max) * bw_max
    w_act = (230.0 / erc_max) * bw_max

    s.append(f'<text x="{px}" y="{by2+16}" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">Initial JCT Score</text>')
    s.append(f'<rect x="{px+108}" y="{by2+2}" width="{w_est:.1f}" height="22" fill="{C_NAVY}" rx="2"/>')
    s.append(f'<text x="{px+114+w_est:.1f}" y="{by2+17}" font-family="{FONT_SANS}" font-size="10.5" font-weight="bold" fill="{C_NAVY}">$85B</text>')

    s.append(f'<text x="{px}" y="{by2+52}" font-family="{FONT_SANS}" font-size="10.2" font-weight="bold" fill="{C_TEXT}">Reported Outlays</text>')
    s.append(f'<rect x="{px+108}" y="{by2+38}" width="{w_act:.1f}" height="22" fill="{C_RED}" rx="2"/>')
    s.append(f'<text x="{px+114+w_act:.1f}" y="{by2+53}" font-family="{FONT_SANS}" font-size="10.5" font-weight="bold" fill="{C_RED}">&gt;$230B</text>')

    s.append(f'<rect x="{px}" y="{by2+76}" width="{pw}" height="34" fill="#F4F7FA" stroke="#C9D6E4" stroke-width="1" rx="3"/>')
    s.append(f'<text x="{px+10}" y="{by2+97}" font-family="{FONT_SANS}" font-size="9.6" fill="{C_TEXT}">Cahuc, Carcillo &amp; Le Barbanchon (2019, REStud): hiring credits avoid heavy deadweight loss only if temporary.</text>')

    # ---- PANEL B: 10-Year Fiscal Blowup under Falling AI Costs ----
    rx, ry, rw, rh = 612, 118, 468, 280
    s.append(f'<text x="576" y="92" font-family="{FONT_SANS}" font-size="13" font-weight="bold" fill="{C_NAVY}">B. Annual Subsidy Cost to Hold Human Employment Flat (% of GDP)</text>')

    ymax_f = 24.0
    def bx(yr: float) -> float:
        return rx + (yr / 10.0) * rw

    def by(pct: float) -> float:
        return ry + rh - (pct / ymax_f) * rh

    for tick in [0, 4, 8, 12, 16, 20, 24]:
        yy = by(tick)
        s.append(f'<line x1="{rx}" y1="{yy:.1f}" x2="{rx+rw}" y2="{yy:.1f}" stroke="{C_LIGHT}" stroke-width="1"/>')
        s.append(f'<text x="{rx-8}" y="{yy+4:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">{tick}%</text>')
    for yr in [0, 2, 4, 6, 8, 10]:
        xx = bx(yr)
        s.append(f'<line x1="{xx:.1f}" y1="{ry}" x2="{xx:.1f}" y2="{ry+rh}" stroke="{C_LIGHT}" stroke-width="0.8"/>')
        s.append(f'<text x="{xx:.1f}" y="{ry+rh+17}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.2" fill="{C_SUB}">Yr {yr}</text>')

    s.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+37}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.8" fill="{C_TEXT}">Years of Sustained AI Unit-Cost Decline (g_q per year)</text>')
    s.append(f'<text x="568" y="{ry+rh/2:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{C_TEXT}" transform="rotate(-90 568 {ry+rh/2:.1f})">Annual Fiscal Outlay (% of U.S. GDP)</text>')

    # Reference line: Entire U.S. Federal Tax Revenue (17.2% of GDP, FY2025 CBO)
    y_fed = by(17.2)
    s.append(f'<line x1="{rx}" y1="{y_fed:.1f}" x2="{rx+rw}" y2="{y_fed:.1f}" stroke="{C_SLATE}" stroke-width="1.5" stroke-dasharray="6,3"/>')
    s.append(f'<text x="{rx+8}" y="{y_fed+13:.1f}" font-family="{FONT_SANS}" font-size="9.3" font-weight="bold" fill="{C_SLATE}">Total U.S. Federal Revenue (17.2% of GDP, FY2025)</text>')

    # Curves: Broad (50% spillover) for 5%, 10%, 15% + Perfect targeting for 10%
    curves = [
        ("g_15pct", "annual_cost_broad_pct_gdp", "15%/yr AI cost drop (broad 50% spillover)", C_RED, "none"),
        ("g_10pct", "annual_cost_broad_pct_gdp", "10%/yr AI cost drop (broad 50% spillover)", C_AMBER, "none"),
        ("g_5pct", "annual_cost_broad_pct_gdp", "5%/yr AI cost drop (broad 50% spillover)", C_NAVY, "none"),
        ("g_10pct", "annual_cost_perfect_pct_gdp", "10%/yr AI cost drop (perfect 0% leakage)", C_TEAL, "6,3"),
    ]
    for gk, field, lbl, col, dash in curves:
        rows = m6[gk]["rows"]
        pts = " ".join(f"{bx(r['year']):.1f},{by(r[field]):.1f}" for r in rows)
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"{da}/>')
        end_v = rows[-1][field]
        s.append(f'<circle cx="{bx(10):.1f}" cy="{by(end_v):.1f}" r="3.8" fill="{col}" stroke="{C_BG}" stroke-width="1.2"/>')
        s.append(f'<text x="{bx(10)-6:.1f}" y="{by(end_v)-6:.1f}" text-anchor="end" font-family="{FONT_SANS}" font-size="9.3" font-weight="bold" fill="{col}">{end_v:.1f}%</text>')

    # Legend cleanly tucked above the 17.2% federal revenue line
    lgx, lgy = rx + 10, ry + 13
    s.append(f'<rect x="{lgx-5}" y="{lgy-10}" width="268" height="66" fill="{C_BG}" fill-opacity="0.94" stroke="{C_LIGHT}" stroke-width="1" rx="3"/>')
    for idx, (_, _, lbl, col, dash) in enumerate(curves):
        yy = lgy + idx * 15.2
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<line x1="{lgx}" y1="{yy}" x2="{lgx+18}" y2="{yy}" stroke="{col}" stroke-width="2.3"{da}/>')
        s.append(f'<text x="{lgx+24}" y="{yy+3.5}" font-family="{FONT_SANS}" font-size="9.0" fill="{C_TEXT}">{esc(lbl)}</text>')

    s.append(f'<line x1="{rx}" y1="{ry}" x2="{rx}" y2="{ry+rh}" stroke="{C_TEXT}" stroke-width="1.2"/>')
    s.append(f'<line x1="{rx}" y1="{ry+rh}" x2="{rx+rw}" y2="{ry+rh}" stroke="{C_TEXT}" stroke-width="1.2"/>')

    s.extend(svg_footer(
        W, H,
        "Sources: Panel A — Jain, Mommaerts & Weaver (May 2026, NBER WP 35229); GAO, IRS & JCT evaluations of the Employee Retention Credit; Cahuc et al. (2019, REStud).",
        "Panel B — Calibrated dynamic subsidy simulation (analysis/ge_automation_model.py): 25% of U.S. payroll AI-exposed (14.5% of GDP); required wage offset s_t = 1 − exp(−g_q·t).",
    ))
    (FIG_DIR / "fig5_hiring_subsidy_fiscal_trajectory.svg").write_text("\n".join(s), encoding="utf-8")


def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    build_fig1(data)
    build_fig2(data)
    build_fig3(data)
    build_fig4(data)
    build_fig5(data)
    print("Generated 5 SVG figures in", FIG_DIR)


if __name__ == "__main__":
    main()
