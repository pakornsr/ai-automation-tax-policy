# Factor Taxation in the Age of Artificial Intelligence

**Working Paper & Reproducible Quantitative Replication Package** (December 2026)

> **Full Paper:** [`paper/main.md`](paper/main.md)  
> **BibTeX References:** [`references/references.bib`](references/references.bib)  
> **Replication Code:** [`analysis/ge_automation_model.py`](analysis/ge_automation_model.py) · [`analysis/generate_figures.py`](analysis/generate_figures.py)

---

## Overview

In fiscal year 2025, individual income and social insurance payroll taxes generated **84.1 percent** of U.S. federal revenues (roughly two-thirds tied directly to human labor income), while corporate income taxes supplied **8.6 percent** and fell toward **7.0–7.5 percent** in FY2026 baseline estimates (CBO, 2026). Yet the One Big Beautiful Bill Act of July 2025 permanently restored 100 percent first-year bonus depreciation under IRC § 168(k) and immediate domestic software and R&D expensing under IRC § 174A, locking in a **0.00 percent** marginal effective tax rate on equity-financed equipment and software (**-4.38 percent** with 20 percent debt financing) alongside a labor tax wedge exceeding **28.5 percent**.

This working paper evaluates five competing tax-policy architectures (factor-tax neutrality, modest transitional automation or token levies, RAND-style progressive corporate taxation on profit per worker, open-ended human-hiring subsidies, and broad-base revenue modernization) through a synthesis of empirical microdata through late 2026 and six integrated quantitative models solved in zero-dependency Python.

---

## Headline Quantitative Findings

| Quantitative Module | Benchmark / Policy Experiment | Core Numerical Result |
| :--- | :--- | :--- |
| **1. Hall–Jorgenson EMTR** | U.S. 2025–2026 OBBBA (100% expensing, 20% debt) vs. economic depreciation parity | Net METR = **-4.38%** under OBBBA (**0.00%** pure equity) vs. **+21.00%** under economic depreciation parity; South Korea's 2018 credit cut swung large-firm METR from **-6.58%** to **+4.18%**. |
| **2. Revenue-Neutral GE Task Model** *(max residual $3.63 \times 10^{-12}$)* | Restore economic depreciation parity ($\tau_{K_a}^{\text{net}} = 25\%$) and recycle revenue into labor-tax cuts | Medium-run ($\varepsilon_K = 0.45$): Employment **+2.03%**, net output **+0.61%**, labor share **+2.73 pp**, utilitarian CEV **+0.275%**, inequality-averse CEV **+2.428%**. Under infinitely mobile capital ($\varepsilon_K = \infty$), unilateral action flips to **-1.08%** employment and **-5.38%** net output. |
| **3. 30-Year Dynamic Transition** *(Beraja–Zorzi calibration)* | Time-varying transition automation tax vs. permanent 15% AI tax under borrowing constraints | Optimal tax peaks at **7.79%** (year 10) and decays smoothly to **0.89%** by year 30 (**+0.025%** PV welfare gain); a permanent 15% levy yields **-0.078%** welfare loss. |
| **4. Open-Economy Armington Trade** | Unilateral 15% AI tax vs. payroll-recycled rebalancing ($\sigma = 1.50, \eta_T = 4.0, \eta_N = 0.6$) | Unilateral tax cuts tradable market share **-24.02%**, tradable jobs **-15.77%**, and aggregate jobs **-2.55%**. Recycling into payroll relief reverses aggregate employment to **+9.57%**. |
| **5. RAND Progressive $\Pi/L$ Tax** | Closed-form FOC $\Sigma_{\text{RAND}}(\pi_L) = \pi_L(\tau' - \bar{\tau})/(1 - \tau')$ & conglomerate arbitrage | Deters "so-so AI" ($\pi = 1.05\times$: **-1.30%** net profit) while preserving transformative AI ($\pi = 2.50\times$: **+17.50%** profit, **+\$0.92M** tax). Without ring-fencing, merging a 500-FTE AI lab (\$2M/FTE) with a 19,500-FTE retailer (\$20k/FTE) cuts combined taxes by **\$169.95M/yr (-42.3%)** with zero new hires. |
| **6. Hiring-Subsidy Fiscal Path** | Empirical WOTC/ERC record + 10-year cost to offset 10%/yr AI cost decline | WOTC suffers **96% inframarginal leakage** (Jain et al., May 2026); ERC escalated from **\$85B** to **>\$230B**. Offsetting a 10%/yr AI cost drop requires **9.17%–18.33% of GDP/yr** by year 10. |

---

## Figures

| Figure | Description |
| :--- | :--- |
| ![Figure 1](figures/fig1_us_tax_wedge_and_revenue.png) | **Figure 1.** Asymmetric U.S. factor tax rates (2000–2026 OBBBA) and CBO federal revenue reliance on individual income and payroll taxes (FY2025–FY2026). ([SVG](figures/fig1_us_tax_wedge_and_revenue.svg)) |
| ![Figure 2](figures/fig2_ge_welfare_frontier.png) | **Figure 2.** Revenue-neutral general equilibrium welfare frontier (utilitarian vs. inequality-averse CEV) and counterfactual comparison across six policy designs. ([SVG](figures/fig2_ge_welfare_frontier.svg)) |
| ![Figure 3](figures/fig3_dynamic_transition_and_trade.png) | **Figure 3.** 30-year optimal dynamic transition tax path $\tau_a^*(t)$ under borrowing constraints (left) and open-economy Armington tradable-sector employment response (right). ([SVG](figures/fig3_dynamic_transition_and_trade.svg)) |
| ![Figure 4](figures/fig4_rand_foc_and_arbitrage.png) | **Figure 4.** RAND progressive profit-per-worker schedule, exact FOC implicit retention wedge $\Sigma_{\text{RAND}}(\pi_L)$, conglomerate dilution arbitrage, and firm adoption across $\pi \in [0.9, 3.0]$. ([SVG](figures/fig4_rand_foc_and_arbitrage.svg)) |
| ![Figure 5](figures/fig5_hiring_subsidy_fiscal_trajectory.png) | **Figure 5.** Empirical hiring-credit leakage (WOTC 96%, ERC >\$230B) and 10-year annual fiscal outlays (% of GDP) under sustained AI cost declines. ([SVG](figures/fig5_hiring_subsidy_fiscal_trajectory.svg)) |

---

## Repository Structure

```text
ai-automation-tax-policy/
├── README.md                                 # Executive summary, headline table, figure gallery
├── LICENSE                                   # Dual license: CC BY 4.0 (text/figures), MIT (code)
├── paper/
│   └── main.md                               # Full academic working paper (Sections 1–8 + References)
├── references/
│   └── references.bib                        # Complete verified BibTeX bibliography (42 entries)
├── analysis/
│   ├── ge_automation_model.py                # 6-module quantitative solver (Python 3 stdlib only)
│   ├── generate_figures.py                   # Vector SVG figure generator from model_results.json
│   └── outputs/
│       └── model_results.json                # Archived equilibrium outputs and convergence diagnostics
└── figures/
    ├── fig1_us_tax_wedge_and_revenue.svg
    ├── fig2_ge_welfare_frontier.svg
    ├── fig3_dynamic_transition_and_trade.svg
    ├── fig4_rand_foc_and_arbitrage.svg
    └── fig5_hiring_subsidy_fiscal_trajectory.svg
```

---

## Reproducing All Calculations and Figures

The modeling suite uses only the Python 3 standard library; no third-party packages are required:

```bash
python3 analysis/ge_automation_model.py
python3 analysis/generate_figures.py
```

Running `ge_automation_model.py` verifies all equilibrium price, Walras's Law, and national-income resource residuals (asserting residuals $< 10^{-9}$) and rewrites `analysis/outputs/model_results.json`. Running `generate_figures.py` regenerates all five vector SVG figures directly from the JSON output.

---

## Citation

```bibtex
@unpublished{sriraksa2026factortaxation,
  author = {Sriraksa, Pakorn},
  title  = {Factor Taxation in the Age of Artificial Intelligence: Tax-Code Neutrality, Automation Levies, Progressive Per-Worker Corporate Taxes, and the Limits of Hiring Subsidies},
  year   = {2026},
  month  = {December},
  note   = {Working Paper and Replication Package, GitHub: pakornsr/ai-automation-tax-policy}
}
```
