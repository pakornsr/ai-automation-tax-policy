#!/usr/bin/env python3
"""
Academic Journal Vector Figure Generator (AER / QJE / Econometrica Style)

Reads exact numerical outputs from analysis/outputs/model_results.json
and renders five restrained, publication-grade SVG figures:
  1. figures/fig1_us_tax_wedge_and_revenue.svg
  2. figures/fig2_ge_welfare_frontier.svg
  3. figures/fig3_dynamic_transition_and_trade.svg
  4. figures/fig4_rand_foc_and_arbitrage.svg
  5. figures/fig5_hiring_subsidy_fiscal_trajectory.svg

Design rules:
  - Restrained academic ink palette, pure white canvas, crisp 1px axes with
    outward tick marks, faint horizontal gridlines, square bars (no pill radii).
  - No pastel callout cards, no bulleted takeaway boxes, no boxed legends
    obscuring data series.
  - Proper SVG <tspan> mathematical italics, subscripts, superscripts, and
    true Unicode minus signs (U+2212).
"""

import json
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "analysis" / "outputs" / "model_results.json"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# Restrained academic ink palette (print- and colorblind-safe)
INK = "#1A1D21"         # Primary text, axes, spines
MUTED = "#4B5563"       # Secondary labels, notes
GRID = "#E5E7EB"        # Faint gridlines
NAVY = "#1D3557"        # Primary series (Oxford navy ink)
BRICK = "#932F2F"       # Contrast / distortion series (muted brick)
TEAL = "#2D6A6A"        # Secondary series (muted slate-teal)
OCHRE = "#9A6721"       # Tertiary series (muted ochre)
GRAY = "#6B7280"        # Neutral / reference series
BG = "#FFFFFF"

FONT = "Georgia, 'Times New Roman', Times, serif"
MINUS = "\u2212"


def fmt_num(v: float, decimals: int = 1, signed: bool = False, suffix: str = "") -> str:
    if abs(v) < 0.5 * (10 ** (-decimals)):
        v = 0.0
    if v < 0:
        return f"{MINUS}{abs(v):.{decimals}f}{suffix}"
    if signed and v > 0:
        return f"+{v:.{decimals}f}{suffix}"
    return f"{v:.{decimals}f}{suffix}"


def fmt_int(v: int, signed: bool = False, suffix: str = "") -> str:
    if v < 0:
        return f"{MINUS}{abs(v)}{suffix}"
    if signed and v > 0:
        return f"+{v}{suffix}"
    return f"{v}{suffix}"


def svg_header(w: int, h: int) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
        f'<rect width="{w}" height="{h}" fill="{BG}"/>',
    ]


def svg_notes(w: int, h: int, line1: str, line2: str = "") -> list[str]:
    out = [
        f'<line x1="42" y1="{h-38}" x2="{w-42}" y2="{h-38}" stroke="#D1D5DB" stroke-width="0.7"/>',
        f'<text x="42" y="{h-23}" font-family="{FONT}" font-size="9.3" fill="{MUTED}">{line1}</text>',
    ]
    if line2:
        out.append(f'<text x="42" y="{h-10}" font-family="{FONT}" font-size="9.3" fill="{MUTED}">{line2}</text>')
    out.append("</svg>")
    return out


def draw_axes(
    s: list[str], x: float, y: float, w: float, h: float,
    right_spine: bool = False
) -> None:
    s.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+h}" stroke="{INK}" stroke-width="1.0"/>')
    s.append(f'<line x1="{x}" y1="{y+h}" x2="{x+w}" y2="{y+h}" stroke="{INK}" stroke-width="1.0"/>')
    if right_spine:
        s.append(f'<line x1="{x+w}" y1="{y}" x2="{x+w}" y2="{y+h}" stroke="{INK}" stroke-width="1.0"/>')


def y_tick(s: list[str], x: float, w: float, ty: float, label: str, grid: bool = True, color: str = INK) -> None:
    if grid:
        s.append(f'<line x1="{x}" y1="{ty:.1f}" x2="{x+w}" y2="{ty:.1f}" stroke="{GRID}" stroke-width="0.65"/>')
    s.append(f'<line x1="{x-4}" y1="{ty:.1f}" x2="{x}" y2="{ty:.1f}" stroke="{INK}" stroke-width="0.9"/>')
    s.append(f'<text x="{x-8}" y="{ty+3.5:.1f}" text-anchor="end" font-family="{FONT}" font-size="10.2" fill="{color}">{label}</text>')


def y_tick_right(s: list[str], x_right: float, ty: float, label: str, color: str = INK) -> None:
    s.append(f'<line x1="{x_right}" y1="{ty:.1f}" x2="{x_right+4}" y2="{ty:.1f}" stroke="{INK}" stroke-width="0.9"/>')
    s.append(f'<text x="{x_right+8}" y="{ty+3.5:.1f}" text-anchor="start" font-family="{FONT}" font-size="10.2" fill="{color}">{label}</text>')


def x_tick(s: list[str], tx: float, y_bot: float, label: str, y_top: float | None = None) -> None:
    if y_top is not None:
        s.append(f'<line x1="{tx:.1f}" y1="{y_top}" x2="{tx:.1f}" y2="{y_bot}" stroke="{GRID}" stroke-width="0.5"/>')
    s.append(f'<line x1="{tx:.1f}" y1="{y_bot}" x2="{tx:.1f}" y2="{y_bot+4}" stroke="{INK}" stroke-width="0.9"/>')
    s.append(f'<text x="{tx:.1f}" y="{y_bot+17}" text-anchor="middle" font-family="{FONT}" font-size="10.2" fill="{INK}">{label}</text>')


# ===========================================================================
# FIGURE 1: U.S. FACTOR TAX WEDGE (2000-2026) & FEDERAL REVENUE COMPOSITION
# ===========================================================================
def build_fig1(data: dict) -> None:
    W, H = 1080, 445
    hj = data["module1_hall_jorgenson"]
    s = svg_header(W, H)

    # ---- Panel A: Effective Tax Rates (Left) ----
    px, py, pw, ph = 82, 82, 420, 272
    s.append(f'<text x="{px}" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel A. Effective Tax Rates: Labor vs. Equipment &amp; Software</text>')

    # Clean inline legend above plot
    s.append(f'<rect x="{px}" y="50" width="11" height="9" fill="{NAVY}"/>')
    s.append(f'<text x="{px+16}" y="58.5" font-family="{FONT}" font-size="10" fill="{INK}">Labor effective rate (Acemoglu et al., 2020)</text>')
    s.append(f'<rect x="{px+232}" y="50" width="11" height="9" fill="{BRICK}"/>')
    s.append(f'<text x="{px+248}" y="58.5" font-family="{FONT}" font-size="10" fill="{INK}">Equipment/software net METR</text>')

    ymin, ymax = -8.0, 36.0
    def sy(v: float) -> float:
        return py + ph - ((v - ymin) / (ymax - ymin)) * ph

    for t in [-5, 0, 5, 10, 15, 20, 25, 30, 35]:
        y_tick(s, px, pw, sy(t), fmt_int(t, suffix="%"), grid=(t != 0))
    # Emphasize zero baseline
    y0 = sy(0.0)
    s.append(f'<line x1="{px}" y1="{y0:.1f}" x2="{px+pw}" y2="{y0:.1f}" stroke="{INK}" stroke-width="0.9"/>')

    # Reference dashed line: implicit labor tax wedge (33.5%)
    y_imp = sy(33.5)
    s.append(f'<line x1="{px}" y1="{y_imp:.1f}" x2="{px+pw}" y2="{y_imp:.1f}" stroke="{GRAY}" stroke-width="0.9" stroke-dasharray="4,3"/>')
    s.append(f'<text x="{px+pw}" y="{y_imp-4:.1f}" text-anchor="end" font-family="{FONT}" font-size="9.2" font-style="italic" fill="{MUTED}">Labor incl. benefit phase-outs (33.5%)</text>')

    eras = [
        ("2000", "Baseline", 28.5, hj["2000_baseline"]["metr_net_pct"]),
        ("2010–2016", "Pre-TCJA", 28.5, hj["2010s_pre_tcja"]["metr_net_pct"]),
        ("2024", "60% bonus", 28.5, hj["2024_phasedown_sec174"]["metr_net_pct"]),
        ("2025–2026", "OBBBA", 28.5, hj["2025_2026_obbba"]["metr_net_pct"]),
    ]
    gw = pw / len(eras)
    bw = 30
    for idx, (yr, sub, lr, cr) in enumerate(eras):
        cx = px + (idx + 0.5) * gw
        # Labor bar (square corners)
        yl = sy(lr)
        xl = cx - bw - 2
        s.append(f'<rect x="{xl:.1f}" y="{yl:.1f}" width="{bw}" height="{y0-yl:.1f}" fill="{NAVY}"/>')
        s.append(f'<text x="{xl+bw/2:.1f}" y="{yl-5:.1f}" text-anchor="middle" font-family="{FONT}" font-size="9.5" fill="{NAVY}">{lr:.1f}%</text>')

        # Capital bar
        yc = sy(cr)
        xc = cx + 2
        if cr >= 0:
            s.append(f'<rect x="{xc:.1f}" y="{yc:.1f}" width="{bw}" height="{max(1.5, y0-yc):.1f}" fill="{BRICK}"/>')
            s.append(f'<text x="{xc+bw/2:.1f}" y="{yc-5:.1f}" text-anchor="middle" font-family="{FONT}" font-size="9.5" fill="{BRICK}">{fmt_num(cr, 1, True, "%")}</text>')
        else:
            s.append(f'<rect x="{xc:.1f}" y="{y0:.1f}" width="{bw}" height="{yc-y0:.1f}" fill="{BRICK}"/>')
            s.append(f'<text x="{xc+bw/2:.1f}" y="{yc+12:.1f}" text-anchor="middle" font-family="{FONT}" font-size="9.5" fill="{BRICK}">{fmt_num(cr, 1, False, "%")}</text>')

        s.append(f'<line x1="{cx:.1f}" y1="{py+ph}" x2="{cx:.1f}" y2="{py+ph+4}" stroke="{INK}" stroke-width="0.9"/>')
        s.append(f'<text x="{cx:.1f}" y="{py+ph+17}" text-anchor="middle" font-family="{FONT}" font-size="10.2" fill="{INK}">{yr}</text>')
        s.append(f'<text x="{cx:.1f}" y="{py+ph+30}" text-anchor="middle" font-family="{FONT}" font-size="9.2" font-style="italic" fill="{MUTED}">{sub}</text>')

    draw_axes(s, px, py, pw, ph)
    s.append(f'<text x="26" y="{py+ph/2:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.8" fill="{INK}" transform="rotate(-90 26 {py+ph/2:.1f})">Effective Tax Rate (%)</text>')

    # ---- Panel B: Federal Tax Revenue Composition (Right) ----
    rx, ry, rw, rh = 682, 82, 345, 272
    s.append(f'<text x="556" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel B. U.S. Federal Tax Receipts by Source</text>')

    # Inline legend above Panel B
    s.append(f'<rect x="{rx}" y="50" width="11" height="9" fill="{NAVY}"/>')
    s.append(f'<text x="{rx+16}" y="58.5" font-family="{FONT}" font-size="10" fill="{INK}">FY2025 Actual ($5.24T)</text>')
    s.append(f'<rect x="{rx+152}" y="50" width="11" height="9" fill="#94A3B8"/>')
    s.append(f'<text x="{rx+168}" y="58.5" font-family="{FONT}" font-size="10" fill="{INK}">FY2026 Estimate (~$5.5T)</text>')

    xmax = 60.0
    for t in [0, 15, 30, 45, 60]:
        tx = rx + (t / xmax) * rw
        x_tick(s, tx, ry + rh, f"{t}%", y_top=ry)

    cats = [
        ("Individual income", "$2.66T", 50.7, 50.5, NAVY),
        ("Payroll (FICA &amp; UI)", "$1.75T", 33.4, 33.5, TEAL),
        ("Corporate income", "$452B", 8.6, 7.2, BRICK),
        ("Customs, excise &amp; other", "$378B", 7.3, 8.8, GRAY),
    ]
    row_h = rh / len(cats)
    for idx, (lbl, amt, v25, v26, col) in enumerate(cats):
        cy = ry + (idx + 0.5) * row_h
        s.append(f'<text x="{rx-10}" y="{cy-2:.1f}" text-anchor="end" font-family="{FONT}" font-size="10.4" fill="{INK}">{lbl}</text>')
        s.append(f'<text x="{rx-10}" y="{cy+11:.1f}" text-anchor="end" font-family="{FONT}" font-size="9.0" font-style="italic" fill="{MUTED}">{amt} (FY25)</text>')

        w25 = (v25 / xmax) * rw
        w26 = (v26 / xmax) * rw
        s.append(f'<rect x="{rx}" y="{cy-14:.1f}" width="{w25:.1f}" height="12" fill="{col}"/>')
        s.append(f'<text x="{rx+w25+5:.1f}" y="{cy-4.5:.1f}" font-family="{FONT}" font-size="9.5" fill="{col}">{v25:.1f}%</text>')

        s.append(f'<rect x="{rx}" y="{cy+1:.1f}" width="{w26:.1f}" height="11" fill="{col}" fill-opacity="0.38"/>')
        s.append(f'<text x="{rx+w26+5:.1f}" y="{cy+10:.1f}" font-family="{FONT}" font-size="9.2" fill="{MUTED}">{v26:.1f}%</text>')

    # Clean understated bracket annotation linking Individual + Payroll = 84.1%
    bx_br = rx + rw + 8
    y_top_b = ry + 0.5 * row_h - 10
    y_bot_b = ry + 1.5 * row_h + 10
    s.append(f'<path d="M {bx_br-6:.1f} {y_top_b:.1f} L {bx_br:.1f} {y_top_b:.1f} L {bx_br:.1f} {y_bot_b:.1f} L {bx_br-6:.1f} {y_bot_b:.1f}" fill="none" stroke="{MUTED}" stroke-width="0.9"/>')
    s.append(f'<text x="{bx_br+5:.1f}" y="{(y_top_b+y_bot_b)/2 - 3:.1f}" font-family="{FONT}" font-size="9.5" font-weight="bold" fill="{INK}">84.1%</text>')
    s.append(f'<text x="{bx_br+5:.1f}" y="{(y_top_b+y_bot_b)/2 + 9:.1f}" font-family="{FONT}" font-size="8.6" font-style="italic" fill="{MUTED}">(FY25)</text>')

    draw_axes(s, rx, ry, rw, rh)
    s.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+36}" text-anchor="middle" font-family="{FONT}" font-size="10.8" fill="{INK}">Share of Total Federal Receipts (%)</text>')

    s.extend(svg_notes(
        W, H,
        'Notes: Panel A reports Hall–Jorgenson (1967) net marginal effective tax rates (5-yr MACRS, <tspan font-style="italic">r</tspan> = 5%, <tspan font-style="italic">δ</tspan> = 15%, 20% debt finance) under IRC §§ 168(k), 174A (OBBBA 2025; pure-equity METR = 0.0%).',
        'Panel B reports Congressional Budget Office (2026) FY2025 actuals and FY2026 baseline/Treasury midpoint estimates. Pure labor taxes account for roughly two-thirds of total revenue (Price &amp; Wenger, 2026).',
    ))
    (FIG_DIR / "fig1_us_tax_wedge_and_revenue.svg").write_text("\n".join(s), encoding="utf-8")


# ===========================================================================
# FIGURE 2: GE WELFARE FRONTIER & REVENUE-NEUTRAL COUNTERFACTUALS
# ===========================================================================
def build_fig2(data: dict) -> None:
    W, H = 1080, 465
    m2 = data["module2_ge_task_model"]
    frontier = m2["welfare_frontier"]
    sc = m2["scenarios"]
    opt_u = m2["optimal_utilitarian"]
    opt_i = m2["optimal_ineq_averse"]
    s = svg_header(W, H)

    # ---- Panel A: Welfare Frontier (Left) ----
    px, py, pw, ph = 80, 92, 424, 280
    s.append(f'<text x="{px}" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel A. Revenue-Neutral General Equilibrium Frontier</text>')

    # Clean 2-row inline legend in whitespace above plot (ZERO box over curves)
    s.append(f'<line x1="{px}" y1="53" x2="{px+20}" y2="53" stroke="{NAVY}" stroke-width="2.2"/>')
    s.append(f'<text x="{px+25}" y="56.5" font-family="{FONT}" font-size="9.6" fill="{INK}">Inequality-averse CEV (<tspan font-style="italic">ρ</tspan> = 0.75)</text>')
    s.append(f'<line x1="{px+214}" y1="53" x2="{px+234}" y2="53" stroke="{TEAL}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    s.append(f'<text x="{px+239}" y="56.5" font-family="{FONT}" font-size="9.6" fill="{INK}">Employment Δ<tspan font-style="italic">L</tspan></text>')

    s.append(f'<line x1="{px}" y1="71" x2="{px+20}" y2="71" stroke="{BRICK}" stroke-width="2.2"/>')
    s.append(f'<text x="{px+25}" y="74.5" font-family="{FONT}" font-size="9.6" fill="{INK}">Utilitarian CEV (<tspan font-style="italic">ρ</tspan> = 0)</text>')
    s.append(f'<line x1="{px+214}" y1="71" x2="{px+234}" y2="71" stroke="{OCHRE}" stroke-width="1.7" stroke-dasharray="2,2"/>')
    s.append(f'<text x="{px+239}" y="74.5" font-family="{FONT}" font-size="9.6" fill="{INK}">Net output Δ<tspan font-style="italic">Y</tspan><tspan baseline-shift="sub" font-size="72%">net</tspan></text>')

    xmin, xmax = 0.0, 30.0
    ymin, ymax = -3.0, 5.5

    def ax(v: float) -> float:
        return px + ((v - xmin) / (xmax - xmin)) * pw

    def ay(v: float) -> float:
        return py + ph - ((v - ymin) / (ymax - ymin)) * ph

    for t in [-3, -2, -1, 0, 1, 2, 3, 4, 5]:
        y_tick(s, px, pw, ay(t), fmt_int(t, signed=(t != 0), suffix="%"), grid=(t != 0))
    s.append(f'<line x1="{px}" y1="{ay(0):.1f}" x2="{px+pw}" y2="{ay(0):.1f}" stroke="{INK}" stroke-width="0.85"/>')

    for t in [0, 5, 10, 15, 20, 25, 30]:
        x_tick(s, ax(t), py + ph, f"{t}%")

    # Very subtle grayscale shading for positive utilitarian CEV band (0% to 12%)
    s.append(f'<rect x="{px:.1f}" y="{py}" width="{ax(12)-px:.1f}" height="{ph}" fill="#1D3557" fill-opacity="0.045"/>')

    pts_ineq = " ".join(f"{ax(d['auto_excise_pct']):.1f},{ay(d['cev_ineq_pct']):.1f}" for d in frontier)
    pts_dl = " ".join(f"{ax(d['auto_excise_pct']):.1f},{ay(d['dL_pct']):.1f}" for d in frontier)
    pts_dy = " ".join(f"{ax(d['auto_excise_pct']):.1f},{ay(d['dY_net_pct']):.1f}" for d in frontier)
    pts_util = " ".join(f"{ax(d['auto_excise_pct']):.1f},{ay(d['cev_util_pct']):.1f}" for d in frontier)

    s.append(f'<polyline points="{pts_ineq}" fill="none" stroke="{NAVY}" stroke-width="2.2"/>')
    s.append(f'<polyline points="{pts_dl}" fill="none" stroke="{TEAL}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    s.append(f'<polyline points="{pts_dy}" fill="none" stroke="{OCHRE}" stroke-width="1.7" stroke-dasharray="2,2"/>')
    s.append(f'<polyline points="{pts_util}" fill="none" stroke="{BRICK}" stroke-width="2.2"/>')

    # Clean pointer annotations placed strictly in open whitespace (ZERO curve crossing!)
    ux, uy = ax(opt_u["auto_excise_pct"]), ay(opt_u["cev_util_pct"])
    s.append(f'<circle cx="{ux:.1f}" cy="{uy:.1f}" r="3.6" fill="{BRICK}" stroke="{BG}" stroke-width="1.2"/>')
    # Point DOWN into open negative-y empty whitespace!
    s.append(f'<line x1="{ux:.1f}" y1="{uy+5:.1f}" x2="{ux+16:.1f}" y2="{ay(-1.35):.1f}" stroke="{BRICK}" stroke-width="0.8"/>')
    s.append(f'<text x="{ux+18:.1f}" y="{ay(-1.45):.1f}" font-family="{FONT}" font-size="9.2" fill="{BRICK}">Utilitarian opt.: 6% (+0.28%)</text>')

    ix, iy = ax(opt_i["auto_excise_pct"]), ay(opt_i["cev_ineq_pct"])
    s.append(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="3.6" fill="{NAVY}" stroke="{BG}" stroke-width="1.2"/>')
    # Point DOWN-RIGHT into the wide empty gap between navy curve (y~3.8) and ochre curve (y~0.0)!
    s.append(f'<line x1="{ix:.1f}" y1="{iy+5:.1f}" x2="{ix+8:.1f}" y2="{ay(2.25):.1f}" stroke="{NAVY}" stroke-width="0.8"/>')
    s.append(f'<text x="{ix+10:.1f}" y="{ay(2.15):.1f}" font-family="{FONT}" font-size="9.2" fill="{NAVY}">Ineq.-averse opt.: 19% (<tspan font-style="italic">Ω</tspan> = 0.99)</text>')

    draw_axes(s, px, py, pw, ph)
    s.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+38}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}">Automating-Capital Surcharge <tspan font-style="italic">τ</tspan><tspan baseline-shift="sub" font-size="72%">a</tspan> (%) Recycled into Labor Tax Cuts</text>')
    s.append(f'<text x="24" y="{py+ph/2:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}" transform="rotate(-90 24 {py+ph/2:.1f})">Change Relative to U.S. 2026 Baseline (%)</text>')

    # ---- Panel B: Scenario Comparison (Right) ----
    rx, ry, rw, rh = 708, 92, 326, 280
    s.append(f'<text x="556" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel B. Counterfactual Policy Outcomes</text>')

    # Inline legend above Panel B
    s.append(f'<rect x="{rx}" y="62" width="10" height="8" fill="{TEAL}"/>')
    s.append(f'<text x="{rx+14}" y="69.5" font-family="{FONT}" font-size="9.5" fill="{INK}">Employment Δ<tspan font-style="italic">L</tspan></text>')
    s.append(f'<rect x="{rx+104}" y="62" width="10" height="8" fill="{OCHRE}"/>')
    s.append(f'<text x="{rx+118}" y="69.5" font-family="{FONT}" font-size="9.5" fill="{INK}">Net output Δ<tspan font-style="italic">Y</tspan><tspan baseline-shift="sub" font-size="72%">net</tspan></text>')
    s.append(f'<rect x="{rx+214}" y="62" width="10" height="8" fill="{BRICK}"/>')
    s.append(f'<text x="{rx+228}" y="69.5" font-family="{FONT}" font-size="9.5" fill="{INK}">Utilitarian CEV</text>')

    bmin, bmax = -12.0, 6.0
    def bx(v: float) -> float:
        return rx + ((v - bmin) / (bmax - bmin)) * rw

    x0 = bx(0.0)
    for t in [-12, -9, -6, -3, 0, 3, 6]:
        tx = bx(t)
        s.append(f'<line x1="{tx:.1f}" y1="{ry}" x2="{tx:.1f}" y2="{ry+rh}" stroke="{INK if t == 0 else GRID}" stroke-width="{0.9 if t == 0 else 0.65}"/>')
        s.append(f'<line x1="{tx:.1f}" y1="{ry+rh}" x2="{tx:.1f}" y2="{ry+rh+4}" stroke="{INK}" stroke-width="0.9"/>')
        s.append(f'<text x="{tx:.1f}" y="{ry+rh+17}" text-anchor="middle" font-family="{FONT}" font-size="10.0" fill="{INK}">{fmt_int(t, signed=(t != 0), suffix="%")}</text>')

    items = [
        ("Econ. depreciation parity", "τKa = 25%, cut labor tax", sc["econ_depreciation_parity"]),
        ("Second-best 10% auto tax", "Keep τKa = 5%, +10% levy", sc["second_best_10pct_auto_tax"]),
        ("Rebalance + 5% transition", "τKa = 25% + 5% levy", sc["rebalance_plus_5pct_auto"]),
        ("Punitive 25% AI levy", "τKa = 25% + 25% levy", sc["heavy_punitive_25pct_ai_tax"]),
        ("Open-economy parity", "Unilateral (εK = ∞)", sc["open_econ_parity_sensitivity"]),
        ("Leaky 25% hiring credit", "80% leakage, 25.6% VAT", sc["open_ended_hiring_subsidy_leaky"]),
    ]

    row_h = rh / len(items)
    for idx, (name, sub, d) in enumerate(items):
        cy = ry + idx * row_h
        if idx > 0:
            s.append(f'<line x1="{rx}" y1="{cy:.1f}" x2="{rx+rw}" y2="{cy:.1f}" stroke="#F3F4F6" stroke-width="0.8"/>')
        s.append(f'<text x="{rx-10}" y="{cy+19}" text-anchor="end" font-family="{FONT}" font-size="10.0" fill="{INK}">{name}</text>')
        # Clean typographic sub-label
        sub_svg = (
            sub.replace("τKa", '<tspan font-style="italic">τ</tspan><tspan baseline-shift="sub" font-size="72%">Ka</tspan>')
               .replace("εK", '<tspan font-style="italic">ε</tspan><tspan baseline-shift="sub" font-size="72%">K</tspan>')
        )
        s.append(f'<text x="{rx-10}" y="{cy+32}" text-anchor="end" font-family="{FONT}" font-size="8.7" font-style="italic" fill="{MUTED}">{sub_svg}</text>')

        for val, col, dy in [
            (d["dL_pct"], TEAL, 6),
            (d["dY_net_pct"], OCHRE, 18),
            (d["cev_utilitarian_pct"], BRICK, 30),
        ]:
            xe = bx(max(bmin, min(bmax, val)))
            xs = min(x0, xe)
            bw = max(1.5, abs(xe - x0))
            s.append(f'<rect x="{xs:.1f}" y="{cy+dy:.1f}" width="{bw:.1f}" height="9" fill="{col}"/>')
            lbl_v = fmt_num(val, 1, True, "%")
            if val >= 0:
                s.append(f'<text x="{xe+4:.1f}" y="{cy+dy+7.8:.1f}" font-family="{FONT}" font-size="8.4" fill="{col}">{lbl_v}</text>')
            else:
                s.append(f'<text x="{xe-4:.1f}" y="{cy+dy+7.8:.1f}" text-anchor="end" font-family="{FONT}" font-size="8.4" fill="{col}">{lbl_v}</text>')

    s.append(f'<line x1="{rx}" y1="{ry+rh}" x2="{rx+rw}" y2="{ry+rh}" stroke="{INK}" stroke-width="1.0"/>')
    s.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+38}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}">Change Relative to U.S. 2026 Baseline (%)</text>')

    s.extend(svg_notes(
        W, H,
        'Notes: Revenue-neutral steady-state equilibria from analysis/ge_automation_model.py (<tspan font-style="italic">σ</tspan> = 0.80, <tspan font-style="italic">ε</tspan><tspan baseline-shift="sub" font-size="72%">L</tspan> = 0.60, <tspan font-style="italic">ε</tspan><tspan baseline-shift="sub" font-size="72%">K</tspan> = 0.45; max residual 3.6×10<tspan baseline-shift="super" font-size="72%">−12</tspan>).',
        'Shaded band in Panel A indicates positive utilitarian CEV. Open-economy sensitivity sets <tspan font-style="italic">ε</tspan><tspan baseline-shift="sub" font-size="72%">K</tspan> = ∞ (Chamley–Judd/Harberger benchmark).',
    ))
    (FIG_DIR / "fig2_ge_welfare_frontier.svg").write_text("\n".join(s), encoding="utf-8")


# ===========================================================================
# FIGURE 3: DYNAMIC TRANSITION PATH & OPEN-ECONOMY ARMINGTON COMPETITIVENESS
# ===========================================================================
def build_fig3(data: dict) -> None:
    W, H = 1080, 465
    m3 = data["module3_dynamic_transition"]
    m4 = data["module4_open_economy_trade"]
    s = svg_header(W, H)

    # ---- Panel A: 30-Year Smooth Dynamic Transition Path ----
    px, py, pw, ph = 78, 94, 426, 278
    s.append(f'<text x="{px}" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel A. Optimal Dynamic Transition Tax vs. Displaced Labor</text>')

    # Clean 2-row inline legend ABOVE Panel A
    s.append(f'<line x1="{px}" y1="53" x2="{px+20}" y2="53" stroke="{NAVY}" stroke-width="2.3"/>')
    s.append(f'<text x="{px+25}" y="56.5" font-family="{FONT}" font-size="9.5" fill="{INK}">Optimal tax <tspan font-style="italic">τ</tspan><tspan baseline-shift="sub" font-size="72%">a</tspan>*(<tspan font-style="italic">t</tspan>) (+0.025% PV)</text>')
    s.append(f'<line x1="{px+210}" y1="53" x2="{px+230}" y2="53" stroke="{BRICK}" stroke-width="1.3" stroke-dasharray="4,3"/>')
    s.append(f'<text x="{px+235}" y="56.5" font-family="{FONT}" font-size="9.5" fill="{INK}">Permanent 15% tax ({MINUS}0.078% PV)</text>')

    s.append(f'<line x1="{px}" y1="71" x2="{px+20}" y2="71" stroke="{OCHRE}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    s.append(f'<text x="{px+25}" y="74.5" font-family="{FONT}" font-size="9.5" fill="{INK}">Displaced pool: laissez-faire</text>')
    s.append(f'<line x1="{px+210}" y1="71" x2="{px+230}" y2="71" stroke="{TEAL}" stroke-width="1.8"/>')
    s.append(f'<text x="{px+235}" y="74.5" font-family="{FONT}" font-size="9.5" fill="{INK}">Displaced pool: optimal tax</text>')

    def tx(t: float) -> float:
        return px + (t / 30.0) * pw

    ymax = 16.0
    def ty(v: float) -> float:
        return py + ph - (v / ymax) * ph

    for tick in [0, 4, 8, 12, 16]:
        y_tick(s, px, pw, ty(tick), f"{tick}%", grid=(tick != 0))
    for tick in [0, 5, 10, 15, 20, 25, 30]:
        x_tick(s, tx(tick), py + ph, str(tick))

    opt_path = m3["optimal_transition"]["path"]
    lf_path = m3["laissez_faire"]["path"]

    # Subtle fill under optimal transition tax
    area_pts = [f"{tx(0):.1f},{ty(0):.1f}"] + [f"{tx(r['t']):.1f},{ty(r['tau_pct']):.1f}" for r in opt_path] + [f"{tx(30):.1f},{ty(0):.1f}"]
    s.append(f'<polygon points="{" ".join(area_pts)}" fill="{NAVY}" fill-opacity="0.09"/>')

    # Permanent 15% benchmark dashed line
    s.append(f'<line x1="{px}" y1="{ty(15.0):.1f}" x2="{px+pw}" y2="{ty(15.0):.1f}" stroke="{BRICK}" stroke-width="1.2" stroke-dasharray="4,3"/>')

    pts_ulf = " ".join(f"{tx(r['t']):.1f},{ty(r['u_displaced_pct']):.1f}" for r in lf_path)
    pts_uopt = " ".join(f"{tx(r['t']):.1f},{ty(r['u_displaced_pct']):.1f}" for r in opt_path)
    pts_tau = " ".join(f"{tx(r['t']):.1f},{ty(r['tau_pct']):.1f}" for r in opt_path)

    s.append(f'<polyline points="{pts_ulf}" fill="none" stroke="{OCHRE}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    s.append(f'<polyline points="{pts_uopt}" fill="none" stroke="{TEAL}" stroke-width="1.8"/>')
    s.append(f'<polyline points="{pts_tau}" fill="none" stroke="{NAVY}" stroke-width="2.4"/>')

    # Clean pointer annotations strictly in open whitespace!
    pk_t = max(opt_path, key=lambda r: r["tau_pct"])
    s.append(f'<circle cx="{tx(pk_t["t"]):.1f}" cy="{ty(pk_t["tau_pct"]):.1f}" r="3.6" fill="{NAVY}" stroke="{BG}" stroke-width="1.2"/>')
    # Pointer going UP-RIGHT into open upper-right whitespace (x=15..29, y=10..14)!
    s.append(f'<line x1="{tx(pk_t["t"])+4:.1f}" y1="{ty(pk_t["tau_pct"])-4:.1f}" x2="{tx(16.0):.1f}" y2="{ty(11.3):.1f}" stroke="{NAVY}" stroke-width="0.8"/>')
    s.append(f'<text x="{tx(16.3):.1f}" y="{ty(11.1):.1f}" font-family="{FONT}" font-size="9.3" fill="{NAVY}">Peak <tspan font-style="italic">τ</tspan><tspan baseline-shift="sub" font-size="72%">a</tspan>* = {pk_t["tau_pct"]:.1f}% (<tspan font-style="italic">t</tspan> = {pk_t["t"]})</text>')
    s.append(f'<text x="{tx(16.3):.1f}" y="{ty(10.0):.1f}" font-family="{FONT}" font-size="8.7" font-style="italic" fill="{MUTED}">decays to {opt_path[-1]["tau_pct"]:.1f}% by yr 30</text>')

    # Laissez-faire peak displacement callout in top-right open space? No, right above t=6 peak (y=13.0 -> label at y=13.8 to right)!
    pk_u = max(lf_path, key=lambda r: r["u_displaced_pct"])
    s.append(f'<text x="{tx(pk_u["t"])+38:.1f}" y="{ty(13.5):.1f}" font-family="{FONT}" font-size="9.0" fill="{OCHRE}">Peak displaced: {pk_u["u_displaced_pct"]:.1f}% → {m3["optimal_transition"]["peak_displaced_pct"]:.1f}%</text>')
    s.append(f'<line x1="{tx(pk_u["t"])+3:.1f}" y1="{ty(pk_u["u_displaced_pct"])-1:.1f}" x2="{tx(pk_u["t"])+35:.1f}" y2="{ty(13.5)-3:.1f}" stroke="{OCHRE}" stroke-width="0.75"/>')

    draw_axes(s, px, py, pw, ph)
    s.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+38}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}">Years After AI Cost Shock (<tspan font-style="italic">t</tspan>)</text>')
    s.append(f'<text x="24" y="{py+ph/2:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}" transform="rotate(-90 24 {py+ph/2:.1f})">Tax Rate / Displaced Share (%)</text>')

    # ---- Panel B: Open-Economy Armington Trade (Right) ----
    rx, ry, rw, rh = 592, 94, 345, 278  # Extra 140px right margin for direct end-of-line labels!
    s.append(f'<text x="556" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel B. Open-Economy Employment: Unilateral vs. Rebalanced</text>')
    s.append(f'<text x="556" y="54" font-family="{FONT}" font-size="9.5" font-style="italic" fill="{MUTED}">Two-sector Armington model (foreign automation tax = 0%; σ = 1.5, η<tspan baseline-shift="sub" font-size="72%">T</tspan> = 4.0, η<tspan baseline-shift="sub" font-size="72%">N</tspan> = 0.6)</text>')

    u_sw = m4["unilateral_sweep"]
    r_sw = m4["rebalanced_sweep"]
    ymin_b, ymax_b = -34.0, 18.0

    def bx(v: float) -> float:
        return rx + (v / 35.0) * rw

    def by(v: float) -> float:
        return ry + rh - ((v - ymin_b) / (ymax_b - ymin_b)) * rh

    for tick in [-30, -20, -10, 0, 10]:
        y_tick(s, rx, rw, by(tick), fmt_int(tick, signed=(tick != 0), suffix="%"), grid=(tick != 0))
    s.append(f'<line x1="{rx}" y1="{by(0):.1f}" x2="{rx+rw}" y2="{by(0):.1f}" stroke="{INK}" stroke-width="0.9"/>')
    for tick in [0, 5, 10, 15, 20, 25, 30, 35]:
        x_tick(s, bx(tick), ry + rh, f"{tick}%")

    # Subtle vertical reference at 15%
    s.append(f'<line x1="{bx(15):.1f}" y1="{ry}" x2="{bx(15):.1f}" y2="{ry+rh}" stroke="#D1D5DB" stroke-width="0.9" stroke-dasharray="3,3"/>')

    series_b = [
        (r_sw, "aggregate_emp_pct", TEAL, "2.3", "none", "Rebalanced: Aggregate"),
        (u_sw, "nontradable_emp_pct", NAVY, "1.7", "5,3", "Unilateral: Non-tradables"),
        (r_sw, "tradable_emp_pct", OCHRE, "1.7", "2,2", "Rebalanced: Tradables"),
        (u_sw, "aggregate_emp_pct", GRAY, "1.9", "none", "Unilateral: Aggregate"),
        (u_sw, "tradable_emp_pct", BRICK, "2.4", "none", "Unilateral: Tradables"),
    ]
    # Direct end-of-line labels cleanly stacked on the right margin (ZERO legend box over lines!)
    end_y_overrides = [
        by(r_sw[-1]["aggregate_emp_pct"]) + 3,
        by(u_sw[-1]["nontradable_emp_pct"]) + 2,
        by(r_sw[-1]["tradable_emp_pct"]) + 3,
        by(u_sw[-1]["aggregate_emp_pct"]) + 5,
        by(u_sw[-1]["tradable_emp_pct"]) + 3,
    ]
    for (sw, field, col, swid, dash, lbl), ey in zip(series_b, end_y_overrides):
        pts = " ".join(f"{bx(d['tau_a_pct']):.1f},{by(d[field]):.1f}" for d in sw)
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{swid}"{da}/>')
        s.append(f'<text x="{rx+rw+7:.1f}" y="{ey:.1f}" font-family="{FONT}" font-size="9.1" fill="{col}">{lbl}</text>')

    # Two crisp dot markers at 15% with non-overlapping labels
    u15 = u_sw[15]
    r15 = r_sw[15]
    s.append(f'<circle cx="{bx(15):.1f}" cy="{by(r15["aggregate_emp_pct"]):.1f}" r="3.4" fill="{TEAL}" stroke="{BG}" stroke-width="1.1"/>')
    s.append(f'<text x="{bx(15)-5:.1f}" y="{by(r15["aggregate_emp_pct"])-9:.1f}" text-anchor="end" font-family="{FONT}" font-size="9.0" fill="{TEAL}">+9.6%</text>')

    s.append(f'<circle cx="{bx(15):.1f}" cy="{by(u15["tradable_emp_pct"]):.1f}" r="3.4" fill="{BRICK}" stroke="{BG}" stroke-width="1.1"/>')
    s.append(f'<text x="{bx(15)-6:.1f}" y="{by(u15["tradable_emp_pct"])+15:.1f}" text-anchor="end" font-family="{FONT}" font-size="9.0" fill="{BRICK}">{MINUS}15.8%</text>')

    draw_axes(s, rx, ry, rw, rh)
    s.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+38}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}">Domestic Automation Tax Rate <tspan font-style="italic">τ</tspan><tspan baseline-shift="sub" font-size="72%">a</tspan> (%)</text>')
    s.append(f'<text x="540" y="{ry+rh/2:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}" transform="rotate(-90 540 {ry+rh/2:.1f})">Domestic Employment Change (%)</text>')

    s.extend(svg_notes(
        W, H,
        'Notes: Panel A solves the 30-year transition problem (<tspan font-style="italic">β</tspan> = 0.96, reallocation rate <tspan font-style="italic">λ</tspan> = 16%/yr, borrowing-constraint curvature <tspan font-style="italic">κ</tspan> = 1.35) over smooth Gamma-kernel schedules (Beraja &amp; Zorzi, 2025).',
        'Panel B evaluates <tspan font-style="italic">d</tspan> ln <tspan font-style="italic">L</tspan><tspan baseline-shift="sub" font-size="72%">s</tspan>/<tspan font-style="italic">d</tspan> ln(1+<tspan font-style="italic">τ</tspan><tspan baseline-shift="sub" font-size="72%">a</tspan>) = <tspan font-style="italic">s</tspan><tspan baseline-shift="sub" font-size="72%">K,s</tspan>(<tspan font-style="italic">σ</tspan> − <tspan font-style="italic">η</tspan><tspan baseline-shift="sub" font-size="72%">s</tspan>); rebalanced curves recycle revenues into employer payroll-tax cuts.',
    ))
    (FIG_DIR / "fig3_dynamic_transition_and_trade.svg").write_text("\n".join(s), encoding="utf-8")


# ===========================================================================
# FIGURE 4: RAND PROGRESSIVE Pi/L FOC & FIRM AUTOMATION ADOPTION
# ===========================================================================
def build_fig4(data: dict) -> None:
    W, H = 1080, 465
    m5 = data["module5_rand_progressive_tax"]
    curve = m5["schedule_curve"]
    fsw = m5["firm_sweep"]
    kp = m5["key_firm_points"]["rand_progressive"]
    s = svg_header(W, H)

    # ---- Panel A: ETR, MTR & FOC Implicit Retention Wedge ----
    px, py, pw, ph = 78, 94, 396, 278
    s.append(f'<text x="{px}" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel A. Progressive <tspan font-style="italic">Π</tspan>/<tspan font-style="italic">L</tspan> Tax &amp; Implicit Retention Wedge</text>')

    # Clean 2-row inline legend above Panel A
    s.append(f'<line x1="{px}" y1="53" x2="{px+18}" y2="53" stroke="{NAVY}" stroke-width="2.2"/>')
    s.append(f'<text x="{px+23}" y="56.5" font-family="{FONT}" font-size="9.4" fill="{INK}">Effective rate <tspan font-style="italic">τ̄</tspan>(<tspan font-style="italic">π</tspan><tspan baseline-shift="sub" font-size="72%">L</tspan>) (left)</text>')
    s.append(f'<line x1="{px+186}" y1="53" x2="{px+204}" y2="53" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="4,2"/>')
    s.append(f'<text x="{px+209}" y="56.5" font-family="{FONT}" font-size="9.4" fill="{INK}">Marginal rate <tspan font-style="italic">τ′</tspan>(<tspan font-style="italic">π</tspan><tspan baseline-shift="sub" font-size="72%">L</tspan>) (left)</text>')

    s.append(f'<line x1="{px}" y1="71" x2="{px+18}" y2="71" stroke="{BRICK}" stroke-width="2.2"/>')
    s.append(f'<text x="{px+23}" y="74.5" font-family="{FONT}" font-size="9.4" fill="{INK}">FOC wedge <tspan font-style="italic">Σ</tspan><tspan baseline-shift="sub" font-size="72%">RAND</tspan>(<tspan font-style="italic">π</tspan><tspan baseline-shift="sub" font-size="72%">L</tspan>) (right)</text>')
    s.append(f'<line x1="{px+186}" y1="71" x2="{px+204}" y2="71" stroke="{GRAY}" stroke-width="1.2" stroke-dasharray="3,3"/>')
    s.append(f'<text x="{px+209}" y="74.5" font-family="{FONT}" font-size="9.4" fill="{INK}">Current flat CIT (21%)</text>')

    xmax_k = 2000.0
    ymax_r = 45.0
    ymax_s = 300.0

    def ax(k: float) -> float:
        return px + (k / xmax_k) * pw

    def ay_r(r: float) -> float:
        return py + ph - (r / ymax_r) * ph

    def ay_s(sk: float) -> float:
        return py + ph - (sk / ymax_s) * ph

    for tick in [0, 10, 20, 30, 40]:
        y_tick(s, px, pw, ay_r(tick), f"{tick}%", grid=(tick != 0), color=NAVY)
    for tick in [0, 100, 200, 300]:
        y_tick_right(s, px + pw, ay_s(tick), f"${tick}k", color=BRICK)
    for tick in [0, 500, 1000, 1500, 2000]:
        lbl = "$0" if tick == 0 else (f"${tick}k" if tick < 1000 else f"${tick/1000:.1f}M")
        x_tick(s, ax(tick), py + ph, lbl)

    s.append(f'<line x1="{px}" y1="{ay_r(21.0):.1f}" x2="{px+pw}" y2="{ay_r(21.0):.1f}" stroke="{GRAY}" stroke-width="1.0" stroke-dasharray="3,3"/>')

    pts_mtr = " ".join(f"{ax(d['ppw']/1000.0):.1f},{ay_r(d['mtr_pct']):.1f}" for d in curve)
    pts_etr = " ".join(f"{ax(d['ppw']/1000.0):.1f},{ay_r(d['etr_pct']):.1f}" for d in curve)
    pts_sig = " ".join(f"{ax(d['ppw']/1000.0):.1f},{ay_s(d['sigma_rand_usd']/1000.0):.1f}" for d in curve)

    s.append(f'<polyline points="{pts_mtr}" fill="none" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="4,2"/>')
    s.append(f'<polyline points="{pts_etr}" fill="none" stroke="{NAVY}" stroke-width="2.2"/>')
    s.append(f'<polyline points="{pts_sig}" fill="none" stroke="{BRICK}" stroke-width="2.2"/>')

    # Single crisp pointer annotation in open whitespace cleanly below the red line
    x_2m, y_2m = ax(1950), ay_s(264.6)
    s.append(f'<circle cx="{ax(2000):.1f}" cy="{y_2m:.1f}" r="3.4" fill="{BRICK}" stroke="{BG}" stroke-width="1.1"/>')
    s.append(f'<text x="{ax(1980):.1f}" y="{y_2m+14:.1f}" text-anchor="end" font-family="{FONT}" font-size="9.0" fill="{BRICK}">$264.7k/FTE</text>')

    draw_axes(s, px, py, pw, ph, right_spine=True)
    s.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+38}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}">Pre-Tax Profit per Full-Time Worker (<tspan font-style="italic">π</tspan><tspan baseline-shift="sub" font-size="72%">L</tspan> = <tspan font-style="italic">Π</tspan>/<tspan font-style="italic">L</tspan>)</text>')
    s.append(f'<text x="24" y="{py+ph/2:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.4" fill="{NAVY}" transform="rotate(-90 24 {py+ph/2:.1f})">Corporate Tax Rate (%)</text>')
    s.append(f'<text x="528" y="{py+ph/2:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.4" fill="{BRICK}" transform="rotate(90 528 {py+ph/2:.1f})">Implicit Wedge <tspan font-style="italic">Σ</tspan><tspan baseline-shift="sub" font-size="72%">RAND</tspan> ($k/FTE)</text>')

    # ---- Panel B: Firm Adoption Across AI Productivity Multipliers ----
    rx, ry, rw, rh = 610, 94, 424, 278
    s.append(f'<text x="{rx}" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel B. Net Profit Gain from 50% AI Substitution</text>')

    # Clean 2-row inline legend ABOVE Panel B (ZERO overlap with curves!)
    s.append(f'<line x1="{rx}" y1="53" x2="{rx+18}" y2="53" stroke="{BRICK}" stroke-width="2.2"/>')
    s.append(f'<text x="{rx+23}" y="56.5" font-family="{FONT}" font-size="9.4" fill="{INK}">Status quo (21% flat, 7.65% FICA, 100% exp.)</text>')
    s.append(f'<line x1="{rx}" y1="71" x2="{rx+18}" y2="71" stroke="{TEAL}" stroke-width="1.8" stroke-dasharray="5,3"/>')
    s.append(f'<text x="{rx+23}" y="74.5" font-family="{FONT}" font-size="9.4" fill="{INK}">Factor-neutral (3.5% FICA)</text>')
    s.append(f'<line x1="{rx+186}" y1="71" x2="{rx+204}" y2="71" stroke="{NAVY}" stroke-width="2.2"/>')
    s.append(f'<text x="{rx+209}" y="74.5" font-family="{FONT}" font-size="9.4" fill="{INK}">RAND progressive <tspan font-style="italic">Π</tspan>/<tspan font-style="italic">L</tspan> + 3.5% FICA</text>')

    p_min, p_max = 0.90, 3.00
    g_min, g_max = -10.0, 34.0

    def bx(pm: float) -> float:
        return rx + ((pm - p_min) / (p_max - p_min)) * rw

    def by(gp: float) -> float:
        return ry + rh - ((gp - g_min) / (g_max - g_min)) * rh

    for tick in [-10, 0, 10, 20, 30]:
        y_tick(s, rx, rw, by(tick), fmt_int(tick, signed=(tick != 0), suffix="%"), grid=(tick != 0))
    s.append(f'<line x1="{rx}" y1="{by(0):.1f}" x2="{rx+rw}" y2="{by(0):.1f}" stroke="{INK}" stroke-width="0.9"/>')
    for tick in [1.0, 1.5, 2.0, 2.5, 3.0]:
        x_tick(s, bx(tick), ry + rh, f"{tick:.1f}×")

    # Subtle grayscale band for marginal ("so-so") AI (pi <= 1.2)
    s.append(f'<rect x="{bx(0.90):.1f}" y="{ry}" width="{bx(1.20)-bx(0.90):.1f}" height="{rh}" fill="#932F2F" fill-opacity="0.06"/>')
    s.append(f'<text x="{bx(1.05):.1f}" y="{ry+15}" text-anchor="middle" font-family="{FONT}" font-size="8.8" font-style="italic" fill="{BRICK}">So-so AI</text>')

    for key, col, dash, swid in [
        ("status_quo", BRICK, "none", "2.2"),
        ("factor_neutral", TEAL, "5,3", "1.8"),
        ("rand_progressive", NAVY, "none", "2.3"),
    ]:
        pts = " ".join(f"{bx(d['pi_mult']):.1f},{by(d['net_profit_change_pct']):.1f}" for d in fsw[key])
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{swid}"{da}/>')

    # Clean, minimal point callouts strictly in empty whitespace below the navy curve!
    p105_y = kp["pi_1.05"]["net_profit_change_pct"]
    p250_y = kp["pi_2.50"]["net_profit_change_pct"]
    s.append(f'<circle cx="{bx(1.05):.1f}" cy="{by(p105_y):.1f}" r="3.4" fill="{NAVY}" stroke="{BG}" stroke-width="1.1"/>')
    s.append(f'<line x1="{bx(1.05)+3:.1f}" y1="{by(p105_y)+3:.1f}" x2="{bx(1.26):.1f}" y2="{by(-6.0):.1f}" stroke="{NAVY}" stroke-width="0.8"/>')
    s.append(f'<text x="{bx(1.29):.1f}" y="{by(-6.3):.1f}" font-family="{FONT}" font-size="9.1" fill="{NAVY}"><tspan font-style="italic">π</tspan> = 1.05×: {fmt_num(p105_y, 1, False, "%")} (displacement deterred)</text>')

    s.append(f'<circle cx="{bx(2.50):.1f}" cy="{by(p250_y):.1f}" r="3.4" fill="{NAVY}" stroke="{BG}" stroke-width="1.1"/>')
    s.append(f'<line x1="{bx(2.50):.1f}" y1="{by(p250_y)+4:.1f}" x2="{bx(2.50):.1f}" y2="{by(6.5):.1f}" stroke="{NAVY}" stroke-width="0.8"/>')
    s.append(f'<text x="{bx(2.50):.1f}" y="{by(4.5):.1f}" text-anchor="middle" font-family="{FONT}" font-size="9.1" fill="{NAVY}"><tspan font-style="italic">π</tspan> = 2.50×: +17.5% (+$0.92M tax)</text>')

    draw_axes(s, rx, ry, rw, rh)
    s.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+38}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}">Pre-Tax AI Productivity-to-Cost Multiplier (<tspan font-style="italic">π</tspan>)</text>')
    s.append(f'<text x="560" y="{ry+rh/2:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}" transform="rotate(-90 560 {ry+rh/2:.1f})">Change in Net After-Tax Profit (%)</text>')

    s.extend(svg_notes(
        W, H,
        'Notes: Closed-form FOC implicit wedge <tspan font-style="italic">Σ</tspan><tspan baseline-shift="sub" font-size="72%">RAND</tspan>(<tspan font-style="italic">π</tspan><tspan baseline-shift="sub" font-size="72%">L</tspan>) = <tspan font-style="italic">π</tspan><tspan baseline-shift="sub" font-size="72%">L</tspan>(<tspan font-style="italic">τ′</tspan> − <tspan font-style="italic">τ̄</tspan>)/(1 − <tspan font-style="italic">τ′</tspan>); brackets 15% (≤$50k) to 42% (&gt;$1.5M) modeled on Price &amp; Wenger (2026).',
        'Panel B models a 100-FTE firm ($80k wage, $10M baseline EBT) automating 50% of tasks. Merging a 500-FTE AI lab ($2M/FTE) with a 19,500-FTE retailer cuts combined tax by $170.0M/yr (−42.3%).',
    ))
    (FIG_DIR / "fig4_rand_foc_and_arbitrage.svg").write_text("\n".join(s), encoding="utf-8")


# ===========================================================================
# FIGURE 5: EMPIRICAL HIRING-CREDIT RECORD & 10-YEAR FISCAL TRAJECTORY
# ===========================================================================
def build_fig5(data: dict) -> None:
    W, H = 1080, 455
    m6 = data["module6_hiring_subsidy_fiscal"]
    s = svg_header(W, H)

    # ---- Panel A: Clean Two-Part Statistical Graphic (NO Canva pill cards!) ----
    px, py, pw = 80, 82, 396
    s.append(f'<text x="42" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel A. Empirical Evidence on U.S. Employment Tax Credits</text>')

    # Sub-chart A1: WOTC Marginal vs. Inframarginal Share (clean hairline axis 0-100%)
    s.append(f'<text x="{px}" y="66" font-family="{FONT}" font-size="10.4" font-weight="bold" fill="{INK}">1. Work Opportunity Tax Credit (WOTC) Share of Subsidized Hires</text>')
    s.append(f'<text x="{px}" y="81" font-family="{FONT}" font-size="9.2" font-style="italic" fill="{MUTED}">Jain, Mommaerts &amp; Weaver (May 2026, NBER WP 35229); &gt;$1.5B/yr JCT cost</text>')

    y_bar1 = 106
    h_bar1 = 26
    w_inf = pw * 0.96
    w_mar = pw * 0.04
    # Square-corner stacked bar with clean ticks underneath (0%, 25%, 50%, 75%, 100%)
    s.append(f'<rect x="{px}" y="{y_bar1}" width="{w_inf:.1f}" height="{h_bar1}" fill="{BRICK}" fill-opacity="0.88"/>')
    s.append(f'<rect x="{px+w_inf:.1f}" y="{y_bar1}" width="{w_mar:.1f}" height="{h_bar1}" fill="{TEAL}"/>')
    s.append(f'<rect x="{px}" y="{y_bar1}" width="{pw}" height="{h_bar1}" fill="none" stroke="{INK}" stroke-width="0.9"/>')

    # Clean direct labels ABOVE and BELOW bar (no text jammed inside narrow bars)
    s.append(f'<text x="{px+w_inf/2:.1f}" y="{y_bar1-7}" text-anchor="middle" font-family="{FONT}" font-size="9.8" fill="{BRICK}">96% inframarginal hires (hired regardless of credit)</text>')
    s.append(f'<line x1="{px+w_inf+w_mar/2:.1f}" y1="{y_bar1+h_bar1+2}" x2="{px+w_inf+w_mar/2:.1f}" y2="{y_bar1+h_bar1+18}" stroke="{TEAL}" stroke-width="0.85"/>')
    s.append(f'<text x="{px+pw:.1f}" y="{y_bar1+h_bar1+30}" text-anchor="end" font-family="{FONT}" font-size="9.5" fill="{TEAL}">4% net marginal hires</text>')

    for tick in [0, 25, 50, 75, 100]:
        tx = px + (tick / 100.0) * pw
        s.append(f'<line x1="{tx:.1f}" y1="{y_bar1+h_bar1}" x2="{tx:.1f}" y2="{y_bar1+h_bar1+4}" stroke="{INK}" stroke-width="0.85"/>')
        if tick != 100:
            s.append(f'<text x="{tx:.1f}" y="{y_bar1+h_bar1+16}" text-anchor="middle" font-family="{FONT}" font-size="9.2" fill="{MUTED}">{tick}%</text>')

    # Sub-chart A2: Employee Retention Credit (ERC) Fiscal Escalation with proper axis ($0–$250B)
    y_a2_title = 200
    s.append(f'<text x="{px}" y="{y_a2_title}" font-family="{FONT}" font-size="10.4" font-weight="bold" fill="{INK}">2. Employee Retention Credit (ERC) Outlays vs. Initial Score</text>')
    s.append(f'<text x="{px}" y="{y_a2_title+15}" font-family="{FONT}" font-size="9.2" font-style="italic" fill="{MUTED}">Joint Committee on Taxation initial score vs. GAO/IRS pre-moratorium outlays</text>')

    ax2_x, ax2_y, ax2_w, ax2_h = px + 92, y_a2_title + 32, pw - 110, 114
    erc_max = 260.0
    for tick in [0, 50, 100, 150, 200, 250]:
        tx = ax2_x + (tick / erc_max) * ax2_w
        x_tick(s, tx, ax2_y + ax2_h, f"${tick}B", y_top=ax2_y)

    erc_rows = [
        ("Initial JCT score", 85.0, NAVY, "$85B"),
        ("Actual outlays", 230.0, BRICK, "&gt;$230B (2.7×)"),
    ]
    for idx, (lbl, val, col, tag) in enumerate(erc_rows):
        cy = ax2_y + (idx + 0.5) * (ax2_h / 2.0)
        bw = (val / erc_max) * ax2_w
        s.append(f'<text x="{ax2_x-10}" y="{cy+4:.1f}" text-anchor="end" font-family="{FONT}" font-size="10.0" fill="{INK}">{lbl}</text>')
        s.append(f'<rect x="{ax2_x}" y="{cy-11:.1f}" width="{bw:.1f}" height="22" fill="{col}"/>')
        s.append(f'<text x="{ax2_x+bw+6:.1f}" y="{cy+4:.1f}" font-family="{FONT}" font-size="9.6" fill="{col}">{tag}</text>')

    draw_axes(s, ax2_x, ax2_y, ax2_w, ax2_h)
    s.append(f'<text x="{ax2_x+ax2_w/2:.1f}" y="{ax2_y+ax2_h+36}" text-anchor="middle" font-family="{FONT}" font-size="10.4" fill="{INK}">Cumulative Federal Fiscal Cost ($ Billions)</text>')

    # ---- Panel B: 10-Year Dynamic Fiscal Outlays (% of GDP) ----
    rx, ry, rw, rh = 586, 86, 355, 278  # Extra right margin for clean direct end-of-line labels!
    s.append(f'<text x="546" y="34" font-family="{FONT}" font-size="13" font-weight="bold" fill="{INK}">Panel B. Annual Subsidy Cost to Hold Employment Flat</text>')
    s.append(f'<text x="546" y="54" font-family="{FONT}" font-size="9.5" font-style="italic" fill="{MUTED}">Required annual fiscal outlay (% of GDP) under AI unit-cost decline rate <tspan font-style="italic">g</tspan><tspan baseline-shift="sub" font-size="72%">q</tspan></text>')

    ymax_f = 24.0
    def bx(yr: float) -> float:
        return rx + (yr / 10.0) * rw

    def by(pct: float) -> float:
        return ry + rh - (pct / ymax_f) * rh

    for tick in [0, 4, 8, 12, 16, 20, 24]:
        y_tick(s, rx, rw, by(tick), f"{tick}%", grid=(tick != 0))
    for yr in [0, 2, 4, 6, 8, 10]:
        x_tick(s, bx(yr), ry + rh, str(yr))

    # Reference dashed line: total FY2025 U.S. federal tax revenue (17.2% of GDP)
    y_fed = by(17.2)
    s.append(f'<line x1="{rx}" y1="{y_fed:.1f}" x2="{rx+rw}" y2="{y_fed:.1f}" stroke="{GRAY}" stroke-width="1.1" stroke-dasharray="5,3"/>')
    s.append(f'<text x="{rx+6}" y="{y_fed-5:.1f}" font-family="{FONT}" font-size="9.0" font-style="italic" fill="{MUTED}">Total U.S. federal revenue (17.2% of GDP, FY2025)</text>')

    curves = [
        ("g_15pct", "annual_cost_broad_pct_gdp", BRICK, "none", '15%/yr (broad): 22.5%'),
        ("g_10pct", "annual_cost_broad_pct_gdp", OCHRE, "none", '10%/yr (broad): 18.3%'),
        ("g_5pct", "annual_cost_broad_pct_gdp", NAVY, "none", '5%/yr (broad): 11.4%'),
        ("g_10pct", "annual_cost_perfect_pct_gdp", TEAL, "5,3", '10%/yr (0% leak): 9.2%'),
    ]
    for gk, field, col, dash, lbl in curves:
        rows = m6[gk]["rows"]
        pts = " ".join(f"{bx(r['year']):.1f},{by(r[field]):.1f}" for r in rows)
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2"{da}/>')
        end_v = rows[-1][field]
        s.append(f'<circle cx="{bx(10):.1f}" cy="{by(end_v):.1f}" r="3.0" fill="{col}" stroke="{BG}" stroke-width="1.0"/>')
        s.append(f'<text x="{rx+rw+7:.1f}" y="{by(end_v)+3.5:.1f}" font-family="{FONT}" font-size="9.2" fill="{col}">{lbl}</text>')

    draw_axes(s, rx, ry, rw, rh)
    s.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+36}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}">Years of Sustained AI Unit-Cost Decline (<tspan font-style="italic">t</tspan>)</text>')
    s.append(f'<text x="538" y="{ry+rh/2:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.6" fill="{INK}" transform="rotate(-90 538 {ry+rh/2:.1f})">Annual Fiscal Cost (% of U.S. GDP)</text>')

    s.extend(svg_notes(
        W, H,
        'Notes: Panel A synthesizes Jain, Mommaerts &amp; Weaver (2026, NBER WP 35229), GAO (2024), and Cahuc, Carcillo &amp; Le Barbanchon (2019, REStud), who find hiring credits work only if temporary and unanticipated.',
        'Panel B computes annual wage subsidy <tspan font-style="italic">s</tspan><tspan baseline-shift="sub" font-size="72%">t</tspan> = 1 − exp(−<tspan font-style="italic">g</tspan><tspan baseline-shift="sub" font-size="72%">q</tspan><tspan font-style="italic">t</tspan>) across 25% AI-exposed payroll (14.5% of GDP) under 0% leakage vs. moderate 50% spillover (29% of GDP).',
    ))
    (FIG_DIR / "fig5_hiring_subsidy_fiscal_trajectory.svg").write_text("\n".join(s), encoding="utf-8")


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    build_fig1(data)
    build_fig2(data)
    build_fig3(data)
    build_fig4(data)
    build_fig5(data)

    # Enforce strict XML well-formedness on every generated SVG
    svgs = sorted(FIG_DIR.glob("*.svg"))
    for svg_path in svgs:
        ET.parse(svg_path)
    print(f"Generated and XML-validated {len(svgs)} journal-style SVG figures in {FIG_DIR}")

    # Optional: rasterize 2x Retina PNG copies for universal GitHub/mobile rendering
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(device_scale_factor=2)
            for svg_path in svgs:
                page.goto(svg_path.as_uri())
                page.locator("svg").screenshot(path=str(svg_path.with_suffix(".png")))
            browser.close()
        print(f"Rasterized {len(svgs)} 2x Retina PNG figures in {FIG_DIR}")
    except ImportError:
        pass


if __name__ == "__main__":
    main()
