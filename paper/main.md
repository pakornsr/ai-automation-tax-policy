# Factor Taxation in the Age of Artificial Intelligence: Tax-Code Neutrality, Automation Levies, Progressive Per-Worker Corporate Taxes, and the Limits of Hiring Subsidies

**Working Paper** · December 2026  
**JEL Classification:** H21, H25, J23, J24, O33, E24  
**Keywords:** automation taxation, artificial intelligence, factor tax wedge, task-based general equilibrium, bonus depreciation, profit-per-worker corporate tax, hiring credits, open-economy competitiveness

---

## Abstract

Federal tax policy in the United States operates under a widening structural contradiction. Individual income and payroll taxes supplied 84.1 percent of federal receipts in fiscal year 2025 (roughly two-thirds directly tied to labor income), while corporate income taxes fell from 8.6 percent of receipts in FY2025 toward roughly 7.0–7.5 percent in FY2026 estimates. Yet the One Big Beautiful Bill Act of July 2025 permanently restored 100 percent first-year bonus depreciation under IRC § 168(k) and immediate expensing of domestic software development and R&D under IRC § 174A, locking in a zero-to-negative marginal effective tax rate on equipment and software alongside a labor tax wedge exceeding 28.5 percent.

This paper evaluates whether altering the relative tax treatment of human labor and automated capital can yield a fiscally and competitively sustainable equilibrium. Combining a review of peer-reviewed empirical studies (through late 2026) with six integrated quantitative modules (a Hall–Jorgenson effective marginal tax calculator, a revenue-neutral general equilibrium CES task model under dual capital-mobility closures, a 30-year dynamic transition optimizer, a two-sector Armington trade model, a continuous-optimization analysis of progressive profit-per-worker corporate taxation, and a dynamic hiring-subsidy fiscal model), we obtain four main findings. First, eliminating the existing anti-labor tax bias by restoring economic depreciation and recycling revenues into lower labor taxes raises medium-run employment by 2.03 percent, net output by 0.61 percent, and utilitarian consumption-equivalent welfare by 0.28 percent (2.43 percent under inequality aversion); however, under infinitely mobile capital, unilateral capital taxation backfires, reducing net output by 5.38 percent and employment by 1.08 percent. Second, optimal automation surcharges are small and temporary: our dynamic transition path peaks at 7.79 percent in year 10 and decays smoothly below 1 percent by year 30, whereas a permanent 15 percent levy lowers discounted welfare. Third, a RAND-style progressive corporate tax on profit per worker creates a closed-form implicit retention wedge $\Sigma_{\text{RAND}}(\pi_L) = \pi_L(\tau'(\pi_L) - \bar{\tau}(\pi_L))/(1 - \tau'(\pi_L))$ that deters marginal displacement while preserving adoption of high-productivity AI, yet generates an identical arbitrage bounty for conglomerate headcount dilution, cutting combined taxes by 42.3 percent in a calibrated AI-lab and retail merger without creating a single job. Fourth, open-ended human-hiring subsidies fail empirically and fiscally: empirical leakage reaches 96 percent in the Work Opportunity Tax Credit, and offsetting a 10 percent annual fall in AI costs would require annual outlays of 9.2 to 18.3 percent of GDP within a decade.

---

## 1. Introduction

Public finance in high-income economies rests on an implicit bet that labor will remain the dominant taxable factor of production. In fiscal year 2025, the United States Treasury collected \$5.24 trillion (17.2 percent of GDP). Individual income taxes accounted for \$2.66 trillion (50.7 percent of receipts) and social insurance payroll taxes for \$1.75 trillion (33.4 percent), totaling 84.1 percent of federal revenue (Congressional Budget Office, 2026). Stripping out non-wage personal income such as capital gains and dividends leaves roughly two-thirds of the federal budget resting directly on human earnings (Price & Wenger, 2026). Corporate income taxes contributed \$452 billion (8.6 percent of receipts, or 1.5 percent of GDP) in FY2025 and fell to roughly \$381–\$404 billion (7.0–7.5 percent of receipts, or 1.2–1.3 percent of GDP) in FY2026 baseline estimates.

At the exact moment generative artificial intelligence entered routine white-collar workflows, federal tax legislation widened the gap between the taxation of human workers and the taxation of software and machines. Employers face a statutory 7.65 percent FICA payroll tax on wages up to the 2026 Social Security taxable maximum of \$184,500 (6.2 percent OASDI plus an uncapped 1.45 percent Medicare tax), matched by another 7.65 percent on the employee side, alongside federal and state unemployment insurance and progressive personal income taxes. Acemoglu, Manera, and Restrepo (2020) estimate the resulting effective tax rate on U.S. labor at over 28.5 percent, and roughly 33.5 percent once implicit marginal rates from benefit phase-outs are included. By contrast, on July 4, 2025, the One Big Beautiful Bill Act (OBBBA, Public Law 119-21) permanently restored 100 percent first-year bonus depreciation under IRC § 168(k) for qualified equipment and off-the-shelf software placed in service on or after January 19, 2025, and enacted IRC § 174A restoring immediate expensing for domestic research, experimentation, and software development for tax years beginning after December 31, 2024. Under standard Hall–Jorgenson (1967) user-cost arithmetic, 100 percent expensing pushes the marginal effective tax rate on equity-financed equipment and software to 0.0 percent and, when paired with partial debt-interest deductibility, into negative territory (a net marginal subsidy of -4.38 percent under a 20 percent debt share; Figure 1).

![Figure 1: Asymmetric U.S. Factor Taxation and Labor-Dependent Federal Revenues](../figures/fig1_us_tax_wedge_and_revenue.svg)

This asymmetry raises a central question for public finance and industrial organization: *when firms can substitute artificial intelligence and robotics for human labor, which tax and subsidy reforms improve economic welfare without undermining corporate profitability, product quality, innovation, or international competitiveness?*

Popular debate tends to collapse this question into a false binary between laissez-faire technological acceleration and punitive "robot taxes" or sweeping subsidies for keeping workers on payroll. Modern public finance theory and recent microeconometric evidence point to a much sharper conclusion. Whether fiscal intervention is economically sustainable depends on three measurable parameters: the pre-tax productivity differential between automated capital and human labor on the marginal task, the international mobility of capital and tradable output, and the fiscal incidence of whichever tax instrument finances the intervention.

We test this thesis by integrating six quantitative models (implemented in `analysis/ge_automation_model.py`, with equilibrium residuals verified below $3.7 \times 10^{-12}$) alongside empirical findings through late 2026:

1. **Hall–Jorgenson Effective Marginal Tax Calculator (Section 2.1):** Tracks the statutory shift in capital user costs across U.S. tax regimes from 2000 through OBBBA (2025–2026) and South Korea's 2017–2018 automation credit reduction.
2. **Revenue-Neutral General Equilibrium CES Task Model (Sections 2.2 and 7.1):** Extends Acemoglu, Manera, and Restrepo (2020) with complementary non-automating capital, endogenous labor supply, and dual capital-supply closures (imperfectly mobile medium-run capital at $\varepsilon_K = 0.45$ versus infinitely mobile small-open-economy capital at $\varepsilon_K \to \infty$), evaluating Hicksian consumption-equivalent welfare (CEV) under both utilitarian and inequality-averse objectives.
3. **Optimal Automation Tax and 30-Year Dynamic Transition Solvers (Sections 2.3 and 7.2):** Reproduces the sufficient-statistic predistribution range of Costinot and Werning (2023) and solves numerically for the optimal time-varying transition tax path under borrowing constraints and slow occupational reallocation (Beraja & Zorzi, 2025; Guerreiro, Rebelo, & Teles, 2022).
4. **Open-Economy Two-Sector Armington Trade Model (Sections 5.2 and 7.3):** Proves analytically and numerically why unilateral automation levies shrink domestic tradable employment whenever the trade elasticity exceeds the within-firm capital-labor substitution elasticity ($\eta_T > \sigma$), and shows how recycling revenues into payroll-tax relief reverses that sign.
5. **Continuous-Optimization Model of Progressive Profit-per-Worker Corporate Taxation (Sections 4.3 and 7.4):** Formalizes the RAND proposal (Price & Wenger, August 2026), deriving the exact first-order condition that governs both its self-screening advantage on marginal AI and a previously underappreciated vulnerability to conglomerate headcount-dilution mergers.
6. **Dynamic Hiring-Subsidy Fiscal Trajectory Model (Sections 4.4 and 7.5):** Combines empirical inframarginal leakage from the Work Opportunity Tax Credit (Jain, Mommaerts, & Weaver, May 2026) and the Employee Retention Credit with exponential AI unit-cost declines to show why permanent human-hiring deductions become fiscally insolvent within a decade.

The remainder of the paper is organized as follows. Section 2 develops the formal theoretical framework. Section 3 synthesizes empirical evidence on industrial robots, capital expensing, South Korea's quasi-robot tax, and early-stage generative AI labor impacts. Section 4 evaluates five competing tax-policy architectures. Section 5 examines tax incidence, corporate margins, and open-economy competitiveness. Section 6 analyzes product prices, innovation, and aggregate demand feedbacks. Section 7 reports our full quantitative calibrations and counterfactual tables. Section 8 synthesizes policy implications and concludes.

---

## 2. Theoretical Framework

### 2.1 Hall–Jorgenson User Cost of Capital and the Factor Tax Wedge

Following Hall and Jorgenson (1967), consider a firm evaluating a marginal dollar of investment in automation equipment or software with economic depreciation rate $\delta$, facing a real return requirement $r$, a statutory corporate income tax rate $\tau_c$, an investment tax credit rate $\kappa_{\text{ITC}}$, a first-year bonus depreciation fraction $b \in [0, 1]$, and an optional explicit automation surcharge $\tau_a$. Let $z_{\text{std}} = \frac{2/L_m}{r + 2/L_m}$ approximate the present value of standard declining-balance MACRS depreciation allowances over tax life $L_m$. Under bonus depreciation $b$, the present value of tax depreciation allowances is

$$z(b) = b + (1 - b) z_{\text{std}}.$$

When a fraction $\beta_d \in [0, 1]$ of marginal investment is debt-financed with deductible nominal/real interest, the after-tax financing cost is $r_{\text{eff}} = (1 - \beta_d) r + \beta_d r(1 - \tau_c)$. The after-tax user cost of automating capital is then

$$R_a^{\text{after}} = \frac{(r_{\text{eff}} + \delta)\big(1 - \tau_c z(b) - \kappa_{\text{ITC}}\big)}{1 - \tau_c}(1 + \tau_a).$$

Comparing $R_a^{\text{after}}$ with the frictionless pre-tax rental rate $R_a^{\text{pre}} = r + \delta$ yields both the gross user-cost tax wedge $\tau_K^{\text{user}} = (R_a^{\text{after}} - R_a^{\text{pre}})/R_a^{\text{pre}}$ and the standard public-finance marginal effective tax rate on net returns:

$$\text{METR}_{\text{net}} = \frac{(R_a^{\text{after}} - \delta) - r}{R_a^{\text{after}} - \delta}.$$

Two statutory properties follow immediately from this expression. First, under 100 percent immediate expensing ($b = 1 \Rightarrow z(1) = 1$) with zero investment credit and zero automation surcharge, an equity-financed investment ($\beta_d = 0$) faces $R_a^{\text{after}} = r + \delta$ and $\text{METR}_{\text{net}} = 0.00$ percent regardless of the statutory corporate rate $\tau_c$. Second, combining 100 percent expensing with interest deductibility ($\beta_d > 0$) turns the corporate income tax into a *marginal investment subsidy*. Table 1 reports exact evaluations across U.S. tax regimes from 2000 through OBBBA (2025–2026) and South Korea's 2017–2018 reform (at benchmark parameters $r = 0.05$, $\delta = 0.15$, 5-year MACRS, $\beta_d = 0.20$).

| Tax Regime | Statutory CIT ($\tau_c$) | Bonus Expensing ($b$) | ITC ($\kappa_{\text{ITC}}$) | PV Allowance ($z$) | User-Cost Wedge ($\tau_K^{\text{user}}$) | Net Return METR |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| U.S. 2000 Baseline | 35.0% | 0% | 0% | 0.889 | +4.13% | +14.17% |
| U.S. 2010–2016 (Pre-TCJA) | 35.0% | 50% | 0% | 0.944 | +1.19% | +4.54% |
| U.S. 2018–2022 (TCJA) | 21.0% | 100% | 0% | 1.000 | -1.05% | -4.38% |
| U.S. 2024 (60% Phase-Down) | 21.0% | 60% | 0% | 0.956 | +0.12% | +0.47% |
| **U.S. 2025–2026 (OBBBA, 20% debt)** | **21.0%** | **100%** | **0%** | **1.000** | **-1.05%** | **-4.38%** |
| U.S. 2025–2026 (OBBBA, pure equity) | 21.0% | 100% | 0% | 1.000 | 0.00% | 0.00% |
| Economic Depreciation Parity (equity) | 21.0% | 0% (econ.) | 0% | 0.750 | +6.64% | +21.00% |
| South Korea 2017 (Large Firms) | 25.0% | 0% | 3% | 0.889 | -1.54% | -6.58% |
| South Korea 2018 (Large Firms) | 25.0% | 0% | 1% | 0.889 | +1.09% | +4.18% |

*Source: Author's calculations via `analysis/ge_automation_model.py` (`module1_hall_jorgenson`). Economic depreciation parity sets tax depreciation equal to true geometric decay ($\delta = 0.15 \Rightarrow z = \delta/(r+\delta) = 0.750$).*

Meanwhile, labor bears employer payroll taxes ($\tau_L^{\text{emp}}$), employee payroll and income taxes ($\tau_L^{\text{hh}}$), and consumption taxes ($\tau_{\text{vat}}$), forming a combined labor wedge:

$$1 + \tau_L^{\text{tot}} = \frac{(1 + \tau_L^{\text{emp}})(1 + \tau_{\text{vat}})}{1 - \tau_L^{\text{hh}}}.$$

In our U.S. 2026 baseline ($\tau_L^{\text{emp}} = 8.5\%$ reflecting 7.65% employer FICA plus unemployment insurance, $\tau_L^{\text{hh}} = 16.5\%$ reflecting effective federal income tax and employee FICA), $\tau_L^{\text{tot}} = 29.94$ percent, matching Acemoglu, Manera, and Restrepo's (2020) effective labor tax benchmark of above 28.5 percent.

### 2.2 General Equilibrium Task-Based Production and "So-So Automation"

To connect statutory tax wedges to equilibrium employment, wages, and aggregate welfare, we embed the task framework of Acemoglu and Restrepo (2018, 2019) and Acemoglu, Manera, and Restrepo (2020) into a revenue-neutral general equilibrium model. Final output $Y$ (numeraire, $P_Y = 1$) combines non-automating complementary capital $K_n$ (structures and plant capacity, share $\alpha_n = 0.18$) with a Constant Elasticity of Substitution (CES) composite $Z$ over a unit continuum of tasks $i \in [0, 1]$:

$$Y = A K_n^{\alpha_n} Z^{1 - \alpha_n}, \qquad Z = \left( \int_0^1 y(i)^{\frac{\sigma - 1}{\sigma}} \, di \right)^{\frac{\sigma}{\sigma - 1}}, \qquad \sigma = 0.80.$$

Each task $i$ can be performed by labor $l(i)$ with productivity $\psi_L(i) = 1$, or (for technologically automatable tasks $i \le I_{\max}$) by automating capital $k_a(i)$ with comparative advantage schedule $\psi_K(i) = \gamma_0 e^{-\eta i}$ ($\eta > 0$). Under competitive pricing, firms automate all tasks $i \in [0, I^*]$ where the after-tax unit cost of capital beats the after-tax employer unit cost of labor:

$$\frac{R_a^{\text{after}}}{\psi_K(i)} < W_{\text{cost}} \equiv W (1 + \tau_L^{\text{emp}} - s_{\text{marg}}),$$

where $R_a^{\text{after}} = \left(\frac{r}{1 - \tau_{K_a}^{\text{net}}} + \delta_a\right)(1 + \tau_a)$ taxes only the net return to automating capital (plus any explicit excise $\tau_a$, avoiding the modeling error of taxing economic depreciation $\delta_a$), and $s_{\text{marg}}$ is the effective marginal labor cost reduction of any hiring subsidy. The interior equilibrium automation cutoff $I^*$ and pre-tax equilibrium wage $W$ are determined jointly by cutoff indifference and the outer/inner zero-profit condition:

$$W_{\text{cost}} = \frac{R_a^{\text{after}}}{\psi_K(I^*)}, \qquad \left(R_a^{\text{after}}\right)^{1 - \sigma} \Gamma_K(I^*) + W_{\text{cost}}^{1 - \sigma} \Gamma_L(I^*) = P_Z^{1 - \sigma},$$

where $\Gamma_L(I^*) = 1 - I^*$ and $\Gamma_K(I^*) = \int_0^{I^*} \psi_K(i)^{\sigma - 1} di = \frac{\gamma_0^{\sigma - 1}}{\eta(1 - \sigma)}\left(e^{\eta(1-\sigma)I^*} - 1\right)$ admit exact closed forms.

Define the pre-tax productivity advantage of capital over labor on task $i$ as $\pi(i) \equiv \frac{\psi_K(i) / R_a^{\text{pre}}}{1 / W}$. A social planner minimizing pre-tax resource cost would automate task $i$ if and only if $\pi(i) > 1$. Private firms instead automate whenever

$$\pi(i) > \frac{1 + \tau_K^{\text{user}}}{1 + \tau_L^{\text{emp}} - s_{\text{marg}}}.$$

Whenever the labor wedge exceeds the capital wedge, firms automate tasks with $\pi(i) < 1$, replacing workers even where the machine produces *less* per pre-tax dollar than the worker it displaces. Acemoglu and Restrepo (2019) term these marginal deployments **"so-so automation"**: they reduce the labor share and erode payroll tax receipts without delivering meaningful total factor productivity (TFP) gains.

To close the general equilibrium cleanly, households exhibit Greenwood–Hercowitz–Huffman (GHH) preferences over consumption $C$, labor supply $L$ (Frisch elasticity $\varepsilon_L = 0.60$, consistent with Chetty et al., 2011), and capital provision $K = K_a + K_n$:

$$U_{\text{rep}} = C - \frac{\chi L^{1 + 1/\varepsilon_L}}{1 + 1/\varepsilon_L} - \frac{r_0 K_{\text{ref}}}{1 + 1/\varepsilon_K}\left(\frac{K}{K_{\text{ref}}}\right)^{1 + 1/\varepsilon_K}.$$

Maximizing $U_{\text{rep}}$ gives exact labor supply $L = (W_{\text{net}} / \chi)^{\varepsilon_L}$ and capital supply $r / (1 + \tau_{\text{vat}}) = r_0 (K / K_{\text{ref}})^{1/\varepsilon_K}$, while guaranteeing that our Hicksian consumption-equivalent welfare metric satisfies the Envelope Theorem for both factors. Real government spending $G = \bar{G}$ is held strictly fixed across all counterfactuals via revenue-neutral adjustments to labor taxes or a broad consumption VAT.

Crucially, the model highlights why capital mobility splits the academic literature. Under a **medium-run, imperfectly mobile capital closure** ($\varepsilon_K = 0.45$, matching empirical corporate-tax incidence estimates where workers bear 30–50 percent of corporate taxes rather than 100 percent; Suárez Serrato & Zidar, 2016; Fuest, Peichl, & Siegloch, 2018), raising taxes on automating capital lowers the equilibrium pre-tax return $r$, absorbs part of the burden onto capital owners, and allows meaningful labor-tax cuts that expand $L$ and $Y_{\text{net}}$. Under an **infinitely elastic small-open-economy closure** ($\varepsilon_K \to \infty$, fixing $r = r_0$), the Chamley–Judd (1985, 1986) and Harberger zero-profit frontier forces $s_L \hat{W}_{\text{cost}} + s_{K_a} \hat{R}_a = 0$: domestic workers absorb 100 percent of unilateral capital taxes through lower equilibrium wages and capital flight. Section 7 quantifies both closures directly.

### 2.3 Optimal Automation Taxation in Public Finance Theory

Why does optimal taxation theory treat permanent, punitive robot or AI taxes with skepticism? The baseline benchmark is the **Diamond–Mirrlees (1971) production efficiency theorem**: when a government has access to unrestricted nonlinear labor income taxation and taxes all pure economic rents, intermediate production inputs (including robots, GPUs, and enterprise software) should not be taxed at all, because distorting the production frontier shrinks the pie available for redistribution.

Five recent contributions establish the exact margins on which Diamond–Mirrlees breaks down, and every one of them yields *modest* or *temporary* optimal levies rather than permanent prohibitive penalties:

1. **Pre-existing Factor Tax Distortions (Acemoglu, Manera, & Restrepo, 2020):** Because U.S. law already taxes labor above 28.5 percent and software/equipment near 5 percent (or below zero under OBBBA), production efficiency is *already violated in the opposite direction*. Under unconstrained factor-tax optimization, removing capital subsidies and cutting labor taxes raises U.S. employment by **4.02 percent** (up to 5.85 percent in alternate calibrations) and labor's income share by **0.78 percentage points** without requiring a separate punitive robot tax. A targeted automation tax becomes optimal only as a second-best substitute when broad factor-tax rebalancing is politically blocked, raising employment by 1.14 to 1.96 percent.
2. **Sufficient-Statistic Predistribution (Costinot & Werning, 2023):** Even with an optimal nonlinear labor income tax, incentive-compatibility constraints make income redistribution costly. If automation depresses the wages of low-skilled workers relative to high-skilled workers, taxing automating capital compresses pre-tax wage dispersion and relaxes Mirrleesian incentive constraints. Their sufficient-statistic formula links the optimal tax directly to observable micro-parameters:
   $$\tau_a^* = \frac{\operatorname{Cov}\!\left(1 - g(w), \, \frac{\partial \ln w}{\partial \ln K_a}\right) \cdot \frac{WL}{R K_a}}{\varepsilon_{K_a}},$$
   where $g(w)$ is the marginal social welfare weight at wage $w$ and $\varepsilon_{K_a}$ is the demand elasticity of automating capital. Calibrated to U.S. industrial robot estimates, Costinot and Werning obtain a modest optimal robot tax of **1.0 to 3.7 percent**. Notably, if generative AI substitutes relatively more for mid-to-upper-middle white-collar earners than for minimum-wage manual service workers, the covariance term shrinks further, pushing $\tau_a^*$ closer to zero.
3. **Generational Rigidity (Guerreiro, Rebelo, & Teles, 2022):** In a dynamic model with endogenous occupational choice, incumbent routine workers cannot costlessly retrain. Taxing robots is optimal only while currently trapped routine cohorts remain in the workforce; once future generations sort into non-routine occupations, the optimal robot tax converges strictly to **0 percent**.
4. **Borrowing Constraints and Pure Efficiency (Beraja & Zorzi, 2025):** Even a utilitarian planner with *zero* taste for redistribution finds it optimal to slow rapid automation when displaced workers reallocate slowly across occupations and face liquidity constraints. Because private firms ignore the pecuniary consumption-smoothing losses imposed on credit-constrained workers, laissez-faire adoption proceeds inefficiently fast. In their quantitative baseline, the optimal automation tax starts near **5 percent**, rises to roughly **7 percent** over a decade, and fades to **0 percent** once reallocation completes, delivering roughly **4 percent** consumption-equivalent welfare gains.
5. **Minimal Distinct Gains from Narrow Robot Taxes (Thuemmel, 2023) and Post-Labor Tax Bases (Korinek & Lockwood, 2026):** Thuemmel (2023) finds that differentiating robot tax rates from standard capital taxes produces small optimal wedges and negligible welfare gains beyond optimal nonlinear labor taxation. Looking further ahead, Korinek and Lockwood (2026, NBER WP 34873) show that if transformative AI erodes labor's share of income dramatically, fiscal policy transitions through two regimes: first from labor taxation toward broad consumption taxation, and only in an autonomous AGI-dominated regime (where machine reinvestment bypasses human consumption) toward direct optimal-harvesting taxes on autonomous capital or compute.

---

## 3. Empirical Evidence: Robots, Capital Expensing, and Early-Stage AI

Sound tax policy cannot rest on theory alone. Over the past decade, administrative matched employer-employee datasets and tax-reform natural experiments have produced a much clearer, and less uniform, empirical record than early automation debates assumed.

### 3.1 Industrial Robots: Industry Contraction, Firm Expansion, and Worker Scarring

Empirical studies of industrial robots reveal a striking divergence depending on the unit of observation:

* **Local Labor Markets vs. Cross-Country Industries:** Using U.S. commuting-zone variation from 1990 to 2007, Acemoglu and Restrepo (2020) estimate that one additional industrial robot per 1,000 workers lowers the local employment-to-population ratio by **0.2 percentage points** and reduces wages by **0.42 percent**. By contrast, Graetz and Michaels (2018), studying 17 countries from 1993 to 2007, find that robot densification substantially raised labor productivity and TFP, lowered output prices, and reduced the employment share of low-skilled workers without reducing aggregate total employment.
* **Firm-Level Business Stealing:** Administrative firm panels resolve much of this tension. Acemoglu, Lelarge, and Restrepo (2020) (France, 2010–2015), Koch, Manuylov, and Smolka (2021) (Spain), and Humlum (2021) (Denmark) all find the same microeconomic pattern: firms that adopt robots expand output (by roughly 20–25 percent in Spanish manufacturing), cut unit costs and prices, reduce their labor cost share, and *increase* headcount inside the adopting firm, shifting toward technicians and engineers while shedding routine production roles. Aggregate manufacturing employment declines because non-adopting domestic rivals lose market share and contract.
* **Incumbent Worker Scarring:** Matching Dutch firm-level automation spending to individual worker histories, Bessen, Goos, Salomons, and van den Berge (2025) document that automation spikes sharply raise the probability that incumbent employees separate from the firm, producing persistent non-employment spells and cumulative earnings losses concentrated among older and middle-educated workers, and measurably harsher than routine IT investments.

The policy lesson is direct: automation simultaneously creates real consumer surplus (lower prices, higher output) and concentrated adjustment losses for displaced incumbents. Tax policy that ignores consumer and firm-level expansion overstates the benefits of blocking technology; policy that ignores incumbent worker scarring understates the transition externality.

### 3.2 Capital Expensing Is Not Purely Labor-Displacing: U.S. Bonus Depreciation vs. South Korea's Quasi-Robot Tax

A common shortcut in policy writing treats all capital-tax reductions as equivalent to subsidizing labor replacement. Empirical evidence refutes that equivalence. Zwick and Mahon (2017) show that U.S. bonus depreciation triggered large investment responses, especially among liquidity-constrained firms. Crucially, Curtis, Garrett, Ohrn, Roberts, and Suárez Serrato (2021) link bonus depreciation exposure to U.S. Census manufacturing plant records and find that lower capital costs expanded *both* capital investment *and* production-worker employment (complementing local labor-market findings in Garrett, Ohrn, & Suárez Serrato, 2020). When tax depreciation accelerates purchases of general machinery that expands plant scale, capital and labor act as complements.

South Korea provides the closest real-world natural experiment in the opposite direction. In 2017–2018, South Korea (which maintains the world's highest industrial robot density) scaled back its investment tax credit for productivity-enhancing and automation facilities, cutting the credit from 3 percent to 1 percent for large corporations and from 5 percent to 3 percent for mid-sized enterprises while leaving small firms unchanged at 7 percent. As Table 1 confirms, that 2-percentage-point cut shifted large firms' Hall–Jorgenson net METR from -6.58 percent to +4.18 percent. Two independent empirical evaluations examine this "quasi-robot tax":

* **Holtmann, Braun, Cho, Koch, and Langenmayr (2025)** document a clear drop in robot installations in exposed industries alongside firm-level increases in employment. Crucially, however, firm responses split along financial lines: unconstrained firms substituted back toward labor and shifted capital toward higher-quality investments, whereas **financially constrained firms cut overall investment**.
* **Kang, Lee, and Quach (2024)**, using Korean National Tax Service administrative filings and size-based credit discontinuities, confirm that scaling back the automation credit trimmed automation investment, boosted firm employment, and compressed wage inequality by moderating wage growth in the upper half of the distribution.

Taken together, the U.S. and Korean evidence establishes a sharp design constraint: removing excess tax subsidies specifically for labor-substituting automation lifts employment, whereas blunt across-the-board taxes on business investment risk starving liquidity-constrained firms of complementary, job-creating capacity.

### 3.3 Early-Stage Generative AI Evidence (2023–2026)

Empirical data on generative AI remain early-stage, and two major divergences directly govern fiscal design:

1. **Micro Gains vs. Macro TFP Uncertainty:** In a landmark field study of over 5,000 customer-support agents, Brynjolfsson, Li, and Raymond (2025) find that access to a generative AI assistant raised resolved issues per hour by **15 percent** on average, with gains reaching **34–35 percent** among novice and lower-skilled workers, compressing within-occupation productivity dispersion. At the macro level, however, forecasts diverge by an order of magnitude. Using Hulten's theorem and task-exposure shares, Acemoglu (2025) calculates an upper-bound cumulative TFP gain of just **0.66 percent over ten years**, and likely **under 0.53 percent** once harder, context-dependent tasks are discounted. By contrast, Aghion and Bunel (2025), incorporating endogenous idea production and historical general-purpose-technology dynamics, project roughly **0.68 percentage points of additional annual TFP growth** over a decade (roughly ten times Acemoglu's cumulative estimate). Because optimal tax design differs dramatically between a slow, incremental technology and a rapid productivity shock, locking in rigid permanent AI tax rates today invites severe policy error.
2. **Entry-Level Career-Ladder Disruption Without Mass Layoffs:** Analyzing high-frequency ADP administrative payroll records through mid-2026, Brynjolfsson, Chandar, and Chen (2026) find no economy-wide layoff wave yet. Instead, they uncover a sharp generational cleavage: employment among **early-career workers aged 22–25** in AI-exposed occupations (software development, customer support, entry-level writing and administration) fell **16 to 19 percent** relative to unexposed peers, driven primarily by reduced entry-level hiring rather than separations, while experienced workers in the exact same fields held steady or expanded. AI appears to automate codifiable junior tasks first while augmenting experienced judgment. Targeted employer payroll-tax relief on entry-level and lower-wage workers therefore addresses the actual margin of early displacement.

---

## 4. Comparative Evaluation of Five Tax-Policy Architectures

We evaluate five concrete fiscal mechanisms proposed across academic and policy circles through 2026.

### 4.1 Factor-Tax Neutrality and Rebalancing

Factor-tax rebalancing addresses the root distortion identified by Acemoglu, Manera, and Restrepo (2020) and IMF Staff Discussion Note SDN/2024/002 (Brollo et al., 2024): it lowers the tax wedge on human labor (principally by reducing employer payroll taxes on entry-level and middle-wage earnings) while rolling back asymmetric capital preferences, replacing OBBBA's permanent 100 percent immediate expensing under IRC §§ 168(k) and 174A for mature deployment hardware and off-the-shelf software with economic depreciation schedules (while preserving targeted credits for genuinely novel, high-spillover R&D).

Economically, rebalancing is the single cleanest intervention because it moves *toward* production efficiency rather than away from it. Firms retain full freedom to adopt high-productivity AI whenever pre-tax cost savings justify it; only tax-arbitraged "so-so automation" loses its artificial subsidy. Administratively, it relies entirely on existing payroll and depreciation schedules, avoiding the impossible legal chore of defining what constitutes an "AI agent" versus ordinary enterprise software. Its primary limitation is open-economy capital mobility: in isolation, raising U.S. capital user costs above competing jurisdictions narrows investment margins unless offset by lower labor costs, which is why recycling the revenue strictly into payroll-tax reductions (rather than general spending) is indispensable.

### 4.2 Modest, Transitional Automation, Compute, or Token Levies

Motivated by Beraja and Zorzi (2025), Costinot and Werning (2023), and congressional debates in 2025–2026, a second family of proposals levies a modest excise on automating capital, data-center compute (FLOPs or electricity), or billed AI inference tokens (Korinek & Lockwood, 2026; Brollo et al., 2024).

Proponents note a genuine administrative advantage for **inference token or cloud-compute excises**: major AI labs and hyperscalers already meter tokens and GPU-hours for commercial billing. Yet three severe economic weaknesses limit this architecture to, at most, a temporary low-single-digit transition instrument:

1. **The Definitional and Open-Weight Arbitrage Problem:** Taxing API tokens from U.S. frontier providers immediately incentivizes firms to run open-weight models on-premise or route inference to offshore cloud clusters, creating massive border-adjustment enforcement problems.
2. **Failure to Distinguish Augmentation from Displacement:** A flat per-token or per-FLOP tax penalizes an AI medical-diagnostics assistant or a novice-uplifting support copilot (Brynjolfsson, Li, & Raymond, 2025) at the exact same rate as a purely labor-displacing call-center bot.
3. **Permanent Deadweight Loss:** As our dynamic solver in Section 7.2 demonstrates, while a modest temporary transition levy (5–8 percent fading to zero) can improve welfare under severe reallocation frictions, a permanent double-digit compute or automation tax turns welfare-negative by compounding output losses long after workers have reallocated.

### 4.3 Progressive Corporate Taxation on Profit per Worker (The RAND Framework)

In August 2026, RAND economists Carter C. Price and Jeffrey B. Wenger proposed replacing the flat 21 percent federal corporate income tax with a **progressive corporate tax schedule based on profit per worker** ($\pi_L \equiv \Pi / L$), paired with cuts in the employer share of payroll taxes.

Formalizing the firm's optimization problem uncovers both the elegance of this proposal and a critical structural flaw overlooked in non-technical summaries. Let a firm choose employment $L$ and automation intensity to generate pre-tax profit $\Pi(L)$, facing a progressive tax per worker $\phi(\pi_L)$ with average rate $\bar{\tau}(\pi_L) = \phi(\pi_L)/\pi_L$ and marginal rate $\tau'(\pi_L) = \phi'(\pi_L) > \bar{\tau}(\pi_L)$ (by strict convexity of progressive brackets). Net after-tax corporate profit is

$$\Pi_{\text{net}}(L) = \Pi(L) - L \cdot \phi\!\left(\frac{\Pi(L)}{L}\right).$$

Differentiating with respect to $L$ via the chain rule yields the exact first-order condition:

$$\frac{d\Pi_{\text{net}}}{dL} = \big(1 - \tau'(\pi_L)\big)\frac{d\Pi}{dL} + \pi_L\big(\tau'(\pi_L) - \bar{\tau}(\pi_L)\big) = 0.$$

Rearranging gives the exact pre-tax profit sacrifice a firm is willing to accept to retain (or add) one full-time worker:

$$-\frac{d\Pi}{dL} = \frac{\pi_L \big(\tau'(\pi_L) - \bar{\tau}(\pi_L)\big)}{1 - \tau'(\pi_L)} \equiv \Sigma_{\text{RAND}}(\pi_L) > 0.$$

This closed-form expression establishes two sharp results:

1. **Self-Screening Advantage:** Because $\Sigma_{\text{RAND}}(\pi_L)$ rises smoothly with profit per worker and remains finite as long as $\tau'(\pi_L) < 1$, the tax automatically scales its human-retention incentive to match the firm's capital intensity. Under our illustrative schedule (marginal brackets from 15 percent up to 42 percent above \$1.5 million/FTE; Section 7.4), a firm earning \$100,000 per worker faces a modest implicit retention wedge of \$3,797/FTE, enough to block tax-driven "so-so AI" ($\pi = 1.05\times$, flipping net profit change from +7.44 percent under status quo to -1.30 percent). Yet if AI delivers a genuinely transformative 2.5x productivity gain, after-tax profit still rises +17.50 percent while Treasury receipts jump by \$0.92 million.
2. **The Conglomerate Headcount-Dilution Arbitrage Flaw:** Policy discussions often worry that firms will outsource workers as independent contractors to game labor regulations. Under a progressive $\Pi/L$ tax, **the arbitrage runs in the exact opposite direction**. Shedding headcount *raises* $\Pi/L$ and pushes the firm into a *higher* tax bracket. Instead, the exact derivative $\frac{\partial \Pi_{\text{net}}}{\partial L}\big|_{\Pi} = \pi_L(\tau' - \bar{\tau})$ creates an enormous tax bounty for **conglomerate mergers that dilute profit per worker**. At $\pi_L = \$2.0\text{ million/FTE}$, each additional low-margin worker brought onto the consolidated payroll lowers the firm's corporate tax bill by **\$153,500 per year** (equivalent to \$264,655 in pre-tax earnings). As quantified in Section 7.4, a pure-play AI lab (500 FTEs, \$1.0 billion EBT) merging with a low-margin retail/logistics chain (19,500 FTEs, \$390 million EBT) drops its effective corporate tax rate from 34.33 percent to 16.68 percent, capturing a **\$169.95 million annual tax windfall (-42.3 percent)** without hiring a single additional person in the economy and giving diversified tech-plus-retail conglomerates an artificial competitive edge over standalone AI labs or capital-intensive semiconductor foundries.

Preventing this distortion would require strict statutory **line-of-business ring-fencing**, **consolidated-group anti-dilution rules**, FTE-hour floors (to block fake part-time headcount padding), and sector-specific tangible-asset adjustments, substantially raising compliance complexity.

### 4.4 Direct Human-Hiring Subsidies and Open-Ended Employment Credits

Intuitively, offering companies large tax deductions or credits simply for keeping humans on payroll seems to protect both corporate profits and employment. Both empirical evidence and fiscal arithmetic show why open-ended hiring subsidies represent the least sustainable policy class:

* **Near-Total Inframarginal Leakage:** Using large-scale U.S. administrative datasets, Jain, Mommaerts, and Weaver (May 2026, NBER WP 35229) evaluate the flagship federal hiring subsidy, the Work Opportunity Tax Credit (WOTC, costing over \$1.5 billion annually across more than two million claimed hires). Across multiple quasi-experimental designs, they find precise null effects on hiring, earnings, and retention, estimating that **96 percent of WOTC-subsidized hires are inframarginal** (workers firms would have hired anyway). The credit functions primarily as a profit transfer to large, high-turnover chains, echoing earlier concerns documented by Hamersma (2008).
* **Administrative Breakdown and Fiscal Escalation:** The pandemic-era Employee Retention Credit (ERC) demonstrates what happens when an employment credit scales without tight marginal baselines. Initially scored by the Joint Committee on Taxation at \$85 billion, promoter-driven claims and self-attestation loopholes pushed reported outlays past **\$230 billion** (2.7x the initial estimate) before the IRS imposed a processing moratorium in September 2023 (U.S. Government Accountability Office, 2024).
* **Narrow Conditions for Effectiveness:** Cahuc, Carcillo, and Le Barbanchon (2019), studying a French recession-era hiring credit, prove that employer hiring credits achieve low deadweight loss *only* when they are **unanticipated, temporary, and tightly targeted** to rigid-wage downturns. Permanent, anticipated subsidies aimed at counteracting a secular decline in AI costs violate every one of those three conditions.
* **Contrast with Broad Payroll-Tax Cuts:** Evaluating Sweden's large employer payroll-tax cut for young workers, Saez, Schoefer, and Seim (2019) find a positive employment response (2–3 percentage points for young workers), zero direct pass-through into young workers' net wages, and broad firm-level expansion in sales, capital, profits, and firm-wide rent-sharing. Broad, automatic payroll-tax rate cuts avoid the screening frictions and gaming of bureaucratic hiring credits. Yet as Section 7.5 proves, even an idealized wage subsidy cannot permanently fight an exponentially widening AI productivity gap without consuming an unsustainable share of GDP.

### 4.5 Broad-Base Fiscal Modernization (Consumption, Capital Gains, and Rent Capture)

Because labor's revenue share is the core fiscal vulnerability (84.1 percent from individual income plus payroll taxes), both the IMF (Brollo et al., 2024), RAND (Price & Wenger, 2026), and Korinek and Lockwood (2026) emphasize diversifying federal revenue bases *without* distorting firm production choices. Key pillars include taxing long-term capital gains at ordinary income rates (eliminating the stepped-up basis and rate arbitrage between labor and capital income), adopting a broad-based federal value-added tax (VAT) paired with progressive rebates, and strengthening taxes on pure economic rents or supernormal AI profits. Unlike production-side automation penalties, destination-based consumption taxes and economic-rent levies preserve the Diamond–Mirrlees production frontier and are border-adjustable, protecting domestic exporters in globally tradable markets.

---

## 5. Corporate Profitability, Tax Incidence, and International Competitiveness

### 5.1 Who Actually Pays Corporate and Capital Taxes?

Policy arguments for heavy corporate or AI taxes frequently assume the tax falls exclusively on shareholders and tech founders. Modern empirical tax-incidence studies show otherwise. Using a 20-year German administrative panel of municipal business tax reforms, Fuest, Peichl, and Siegloch (2018) find that **workers bear roughly 47 to 51 percent of higher corporate taxes through lower wages**, with the wage penalty falling most heavily on low-skilled, young, and female employees. Similarly, studying U.S. state corporate tax changes in a spatial equilibrium model, Suárez Serrato and Zidar (2016) estimate that workers bear **30 to 35 percent** of the burden, firm owners roughly **38 to 50 percent**, and landowners the remainder.

This incidence evidence creates an immediate policy trap: a standalone punitive tax on corporations or capital that is *not* paired with offsetting reductions in labor taxes can depress the very wages it intends to protect. By contrast, shifting the tax mix from payroll taxes onto excess capital expensing lowers the employer cost of labor while capital owners absorb roughly half to two-thirds of the higher capital tax in the medium run.

### 5.2 Open-Economy Competitiveness: The Tradable vs. Non-Tradable Tipping Point

Unilateral domestic policy faces a sharp structural boundary in an open economy. Consider a two-sector economy comprising an AI-intensive **tradable sector** $T$ (software, cloud services, semiconductors, precision manufacturing, financial services) facing global competitors who pay zero automation tax ($\tau_a^{\text{foreign}} = 0$), and a locally bound **non-tradable sector** $N$ (healthcare delivery, retail, construction, local hospitality). Each sector minimizes a CES unit cost index over AI/capital (cost share $s_{K,s}$) and human labor (elasticity of substitution $\sigma = 1.50$), facing output demand price elasticity $\eta_s$ ($\eta_T = 4.0$ Armington trade elasticity; $\eta_N = 0.6$ local service demand elasticity).

Applying Shephard's Lemma to sectoral employment $L_s(\tau_a) = Q_s(c_s(\tau_a)) \cdot \frac{\partial c_s}{\partial W}$ yields an exact elasticity decomposition:

$$\frac{d \ln L_s}{d \ln(1 + \tau_a)} = s_{K,s} \cdot (\sigma - \eta_s).$$

The sign of domestic employment hinges strictly on $\sigma$ versus $\eta_s$:

* **Non-Tradable Services ($\eta_N = 0.6 < \sigma = 1.5$):** Within-firm substitution toward human workers outweighs the small drop in local quantity demanded; employment rises modestly.
* **Globally Tradable Industries ($\eta_T = 4.0 > \sigma = 1.5$):** Higher domestic production costs cause foreign rivals (in China, Europe, or lower-tax hubs) to capture export and domestic market share. The output-contraction effect swamps within-firm labor substitution, **destroying domestic jobs and compressing corporate margins**.

Only when revenues from moderating capital preferences are recycled directly into lower employer payroll costs, holding average domestic unit costs roughly flat, does tradable employment remain positive (Section 7.3; Figure 3B).

### 5.3 Limits of Multilateral Tax Coordination

Can international tax treaties eliminate this competitiveness constraint? Recent history urges caution. Even after a decade of OECD/G20 negotiations to establish a straightforward 15 percent global corporate minimum tax under **Pillar Two**, political and statutory friction forced the G7 and U.S. Treasury in 2025–2026 into a **"Side-by-Side" arrangement** generally excluding U.S.-parented multinational groups from foreign-applied Undertaxed Profits Rules (UTPR) and Income Inclusion Rules (IIR). If major economies cannot enforce a uniform 15 percent corporate floor without carve-outs, negotiating a globally harmonized AI compute, token, or robot tax amid intense geopolitical competition in frontier AI remains unrealistic over the next decade. Domestic fiscal design must therefore be unilaterally sustainable.

---

## 6. Products, Innovation, and Aggregate Demand Feedbacks

Tax policy toward AI does not stop at corporate income statements; it reshapes consumer prices, product quality, R&D compounding, and aggregate purchasing power.

### 6.1 Product Costs, Quality, and Induced Cost Disease

Because competitive prices track marginal production costs, policies that push firms to use higher-cost human labor in tasks where AI holds a decisive advantage act like an artificial **Baumol cost disease** (Baumol, 1967). In firm-level robot studies (Graetz & Michaels, 2018; Acemoglu, Lelarge, & Restrepo, 2020; Koch, Manuylov, & Smolka, 2021), technological adoption expanded product supply and reduced consumer prices. Penalizing transformative AI adoption (for example, in drug discovery, software verification, diagnostic imaging, or real-time translation) taxes consumers directly through higher prices, lower consistency, and slower quality improvement, while choking the internal cash flows that fund follow-on R&D.

Where AI delivers only a thin cost margin over humans ($\pi \in (0.8, 1.2)$, i.e., "so-so automation"), the product-market trade-off nearly vanishes. Removing the existing 23+ percentage-point tax wedge eliminates marginal deployments whose pre-tax consumer price savings are negligible or negative, preserving employment without measurable degradation in product quality or innovation.

### 6.2 Aggregate Demand and Fiscal-Base Feedbacks

A purely supply-side view misses the reverse feedback loop from labor markets back onto corporate revenues. Across OECD economies, labor's share of national income declined secularly prior to generative AI (Karabarbounis & Neiman, 2014; Autor et al., 2020). Because wage earners exhibit substantially higher marginal propensities to consume (MPC) than top-decile capital owners, rapid, unbuffered labor displacement depresses mass-market consumption demand in housing, retail, automotive, and consumer services, shrinking the revenue base of the broader corporate sector. Simultaneously, because federal receipts rely on labor taxes for roughly two-thirds of funding (CBO, 2026; Price & Wenger, 2026), a 10 to 15 percent erosion of aggregate labor hours would widen structural federal deficits while raising unemployment-insurance and safety-net outlays. Those deficits feed back onto firms through higher real interest rates, sovereign debt premiums, or abrupt future corporate tax hikes.

Sustaining broad-based employment through factor-tax neutrality therefore serves as long-run macroeconomic insurance for product markets, whereas attempting to force obsolete production methods via open-ended subsidies undermines both supply efficiency and fiscal solvency.

---

## 7. Quantitative Calibration and Policy Simulations

All quantitative experiments below are generated reproducibly by `analysis/ge_automation_model.py` (outputs archived in `analysis/outputs/model_results.json`). Across all general equilibrium counterfactuals, the maximum price, Walras's Law, and national-income resource residual is $3.63 \times 10^{-12}$.

### 7.1 Revenue-Neutral General Equilibrium Counterfactuals

Table 2 reports steady-state general equilibrium outcomes across seven policy regimes relative to the U.S. 2026 OBBBA baseline ($\tau_L^{\text{emp}} = 8.5\%$, $\tau_L^{\text{hh}} = 16.5\%$, combined labor wedge 29.94%, $\tau_{K_a}^{\text{net}} = 5.0\%$, $\tau_{K_n}^{\text{net}} = 25.0\%$). Real government spending $G = \bar{G}$ is held strictly fixed in every scenario.

| Policy Scenario | Cutoff $\Delta I^*$ (pp) | Employment $\Delta L$ | Net Output $\Delta Y_{\text{net}}$ | Labor Share (%) | Required VAT | Utilitarian CEV ($\rho=0$) | Ineq.-Averse CEV ($\rho=0.75$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U.S. 2026 Status Quo (OBBBA) | 0.00 | 0.00% | 0.00% | 50.36% | 0.00% | 0.000% | 0.000% |
| **Econ. Depreciation Parity ($\tau_{K_a}=25\%$, cut labor tax)** | **-1.92** | **+2.03%** | **+0.61%** | **53.09%** | **0.00%** | **+0.275%** | **+2.428%** |
| **Second-Best 10% Auto Tax (keep $\tau_{K_a}=5\%$, cut labor)** | **-2.90** | **+2.82%** | **+0.65%** | **54.42%** | **0.00%** | **+0.204%** | **+3.197%** |
| Rebalance + 5% Transition Surcharge | -3.30 | +3.11% | +0.61% | 54.96% | 0.00% | +0.137% | +3.431% |
| Heavy Punitive 25% AI Tax (on top of parity) | -8.32 | +4.82% | **-1.75%** | 61.04% | 0.00% | **-2.163%** | +3.041% |
| Open-Ended 25% Hiring Subsidy (80% leaky, VAT-funded) | +0.07 | **-10.20%** | **-10.11%** | 51.49% | **+25.55%** | **-3.625%** | **-14.775%** |
| Idealized 25% Hiring Subsidy (0% leakage, VAT-funded) | -3.18 | +3.94% | +0.64% | 60.23% | +18.70% | +0.053% | +4.178% |
| *Sensitivity: Econ. Parity under Infinitely Mobile Capital ($\varepsilon_K=\infty$)* | *-4.03* | *-1.08%* | *-5.38%* | *54.66%* | *0.00%* | *-1.295%* | *-2.252%* |

*Source: Revenue-neutral steady-state equilibria solved in `analysis/ge_automation_model.py` (`module2_ge_task_model`). Medium-run baseline uses $\varepsilon_K = 0.45$, $\varepsilon_L = 0.60$, $\sigma = 0.80$, $\alpha_n = 0.18$.*

![Figure 2: General Equilibrium Welfare Frontier and Counterfactual Comparison](../figures/fig2_ge_welfare_frontier.svg)

Four quantitative results stand out in Figure 2 and Table 2:

1. **Factor-Tax Rebalancing Delivers a True Efficiency Dividend:** Restoring economic depreciation parity ($\tau_{K_a}^{\text{net}} = 25\%$) and recycling the revenue into lower labor taxes raises employment by **+2.03 percent**, increases net domestic product by **+0.61 percent**, lifts labor's pre-tax share by **+2.73 percentage points**, and improves even *pure utilitarian welfare* (zero redistributive preference) by **+0.275 percent CEV** (+2.428 percent under Atkinson inequality aversion $\rho = 0.75$). Along the revenue-neutral frontier (Figure 2A), utilitarian welfare peaks at a modest **6 percent** automating-capital user-cost surcharge (+1.90% employment, +0.59% net output, +0.275% CEV), while inequality-averse welfare peaks at a **19 percent** surcharge (precisely where the relative factor tax wedge hits exact parity at $\Omega = 0.988 \approx 1.00$), lifting employment by **+4.15 percent** and closely matching Acemoglu, Manera, and Restrepo's (2020) estimate of +4.02 percent.
2. **Punitive AI Taxes Cross the Efficiency Peak:** Pushing past factor parity to a 25 percent punitive excise tax on top of economic depreciation shrinks net output by **-1.75 percent**, slashes utilitarian welfare by **-2.163 percent CEV**, and even pulls inequality-averse welfare *below* its peak.
3. **Leaky Hiring Subsidies Backfire Catastrophically:** Financing an open-ended 25 percent human-hiring credit under 80 percent inframarginal leakage (still substantially *less* leaky than WOTC's empirical 96 percent) requires a **25.55 percent VAT** to stay revenue-neutral. The VAT erodes real after-tax wages so severely that aggregate employment *falls* by **-10.20 percent**, net output drops **-10.11 percent**, and inequality-averse welfare collapses **-14.775 percent**.
4. **Capital Mobility Sets a Hard Bound:** Under the small-open-economy sensitivity ($\varepsilon_K \to \infty$), where capital flees costlessly across borders, unilateral economic-depreciation parity flips to **-1.08 percent employment**, **-5.38 percent net output**, and **-1.295 percent utilitarian CEV**. Policy sustainability therefore requires keeping domestic capital user costs competitive with peer economies.

### 7.2 Dynamic Optimal Transition Path vs. Permanent AI Levies

Solving our 30-year discrete-time dynamic transition problem (`module3_dynamic_transition`, calibrated to Beraja & Zorzi, 2025 with annual discount factor $\beta = 0.96$, occupational reallocation rate $\lambda = 16\%$/year, and convex borrowing-constraint displacement losses) yields the hump-shaped trajectory plotted in Figure 3A:

* Under **laissez-faire**, rapid AI cost declines push the borrowing-constrained displaced worker pool to a peak of **12.98 percent**.
* The **optimal time-varying transition tax** $\tau_a^*(t)$ (solved over smooth Gamma-kernel statutory schedules) rises during the initial adoption surge (reaching 4.10 percent in year 4 and peaking at **7.79 percent in year 10**) before decaying smoothly to **2.16 percent by year 24** and **0.89 percent by year 30** as occupational reallocation completes. It trims peak displacement from 12.98 percent to **11.91 percent** and improves discounted social welfare (**+0.025 percent**).
* By contrast, a **permanent 15 percent AI tax** imposes perpetual deadweight losses long after transition frictions clear, lowering discounted social welfare to **-0.078 percent** relative to laissez-faire.

Our companion calibration of Costinot and Werning's (2023) sufficient-statistic formula across automating-capital demand elasticities $\varepsilon_{K_a} \in [1.0, 2.0]$ and empirical wage-inequality semi-elasticities $[0.005, 0.018]$ confirms a narrow optimal predistribution range of **0.50 to 3.60 percent**.

![Figure 3: Dynamic Optimal Transition Path and Open-Economy Armington Trade Constraints](../figures/fig3_dynamic_transition_and_trade.svg)

### 7.3 Open-Economy Armington Trade Simulation

Figure 3B illustrates the open-economy Armington model (`module4_open_economy_trade`, $\sigma = 1.50$, $\eta_T = 4.0$, $\eta_N = 0.6$, 30/70 tradable/non-tradable employment weights). Under a **unilateral 15 percent automation tax** with no payroll-tax offset (while foreign rivals pay 0 percent):

* **Tradable-sector market share plunges -24.02 percent** and tradable employment falls **-15.77 percent**;
* Non-tradable local service employment rises **+3.11 percent**;
* **Aggregate domestic employment falls -2.55 percent**, directly refuting the assumption that a standalone AI tax protects domestic jobs.

Recycling the revenue into employer payroll-tax relief (cutting employer labor costs by 8.25 percent alongside the 15 percent AI tax) flips the outcome entirely: tradable market-share loss narrows to -9.02 percent, tradable employment turns positive at **+7.26 percent**, non-tradable employment rises **+10.56 percent**, and aggregate employment expands **+9.57 percent**.

### 7.4 Progressive Profit-per-Worker Corporate Tax: Screening vs. Arbitrage

Figure 4 and Table 3 summarize our exact evaluation of the RAND progressive profit-per-worker schedule (`module5_rand_progressive_tax`, marginal brackets: 15% up to \$50k/FTE, 21% from \$50k–\$150k, 28% from \$150k–\$500k, 35% from \$500k–\$1.5M, and 42% above \$1.5M).

| Profit per FTE ($\pi_L$) | Effective Rate ($\bar{\tau}$) | Marginal Rate ($\tau'$) | Direct Tax-Bill Cut per Added FTE ($\pi_L(\tau'-\bar{\tau})$) | Implicit Retention Wedge ($\Sigma_{\text{RAND}}$) |
| :---: | :---: | :---: | :---: | :---: |
| \$100,000 | 18.00% | 21.00% | \$3,000 / yr | \$3,797 / FTE |
| \$300,000 | 23.50% | 28.00% | \$13,500 / yr | \$18,750 / FTE |
| \$1,000,000 | 30.15% | 35.00% | \$48,500 / yr | \$74,615 / FTE |
| \$2,000,000 | 34.33% | 42.00% | \$153,500 / yr | \$264,655 / FTE |

*Source: Closed-form FOC evaluation from `analysis/ge_automation_model.py` (`module5_rand_progressive_tax`).*

![Figure 4: Progressive Profit-per-Worker Taxation: First-Order Condition & Firm Adoption](../figures/fig4_rand_foc_and_arbitrage.svg)

In Panel B, a baseline mid-sized firm (100 FTEs at \$80,000 wage, \$10.0 million pre-tax profit = \$100k/FTE) decides whether to replace 50 workers with AI across pre-tax productivity-to-cost multipliers $\pi \in [0.9, 3.0]$:

* **At $\pi = 1.05\times$ ("so-so AI"):** Under U.S. status quo (21% flat CIT, 7.65% employer FICA, 100% expensing), automating 50 jobs boosts net after-tax profit by **+7.44 percent** while *reducing* Treasury receipts by **-\$0.15 million**, a pure tax-arbitrage gain. Under the RAND progressive $\Pi/L$ schedule paired with 3.5% FICA, net after-tax profit *falls* **-1.30 percent**, deterring low-value displacement.
* **At $\pi = 2.50\times$ (transformative AI):** Under RAND progressive taxation, adopting AI still boosts net after-tax profit by **+17.50 percent** while raising combined corporate and payroll tax payments by **+\$0.92 million**.

Yet Panel A exposes the congenital vulnerability: merging a standalone pure-play AI lab (500 FTEs, \$1.0 billion EBT, paying 34.33% = \$343.30 million) with a labor-intensive retail/logistics chain (19,500 FTEs, \$390 million EBT, paying 15.00% = \$58.50 million) lowers consolidated profit per worker to \$69,500/FTE and effective tax rate to 16.68 percent, slashing their combined tax bill from \$401.80 million to \$231.85 million for an instant **\$169.95 million/year (-42.3 percent) pure tax windfall** with zero net job creation.

### 7.5 Ten-Year Fiscal Blowup of Open-Ended Human-Hiring Subsidies

Finally, Figure 5B models an open-ended wage subsidy $s_t = 1 - e^{-g_q t}$ calibrated to hold human employment constant across AI-exposed roles (25 percent of U.S. payroll = 14.5 percent of GDP) as AI inference and hardware costs fall at annual rate $g_q \in \{5\%, 10\%, 15\%\}$ (`module6_hiring_subsidy_fiscal`).

* Even under **impossible zero-leakage targeting** (0 percent inframarginal spillover), holding employment constant against a **10 percent annual drop in AI costs** requires a **63.21 percent wage subsidy by year 10**, costing **9.17 percent of GDP per year**.
* Under a **moderate 50 percent spillover** onto adjacent payroll (still vastly cleaner than WOTC's empirical 96 percent inframarginality; Jain et al., 2026), annual outlays reach **11.41 percent of GDP** at $g_q = 5\%$, **18.33 percent of GDP** at $g_q = 10\%$ (exceeding the *entire* 17.2 percent of GDP U.S. federal tax base in FY2025), and **22.53 percent of GDP** at $g_q = 15\%$.

![Figure 5: Empirical Hiring-Credit Leakage and 10-Year Fiscal Blowup](../figures/fig5_hiring_subsidy_fiscal_trajectory.svg)

---

## 8. Policy Synthesis and Conclusion

Table 4 synthesizes the five fiscal architectures across profitability, product innovation, employment, fiscal solvency, and international competitiveness.

| Policy Architecture | Corporate Profits & Margins | Product Prices & Innovation | Employment & Wage Impact | Fiscal & Administrative Viability | Open-Economy Competitiveness | Overall Sustainability |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Factor-Tax Neutrality** *(Cut employer payroll taxes; restore economic depreciation on mature equipment/software)* | Neutral to slightly positive for labor-intensive firms; modest user-cost rise for capital-heavy deployers | Minimal drag; removes only marginal "so-so" automation while leaving high-productivity AI intact | **Strongest net gain:** +2.0% to +4.1% employment; +2.7 pp labor share; supports entry-level hiring | **High:** uses existing payroll & depreciation statutes; revenue-neutral; zero definitional arbitrage | **High** when revenue is recycled strictly into domestic payroll-tax cuts | **Most Sustainable (Tier 1 Core)** |
| **2. Broad-Base Fiscal Modernization** *(Capital gains parity, VAT w/ rebates, rent taxes)* | Preserves pre-tax production efficiency; shifts burden toward owners & consumption rents | Preserves full price-reduction and R&D compounding gains | Indirectly supportive by funding safety nets & wage/payroll relief | **High:** stabilizes revenue base independent of labor's GDP share | **Very High:** destination-based VAT is border-adjustable | **Highly Sustainable (Tier 1/2 Fiscal Pillar)** |
| **3. Progressive Profit-per-Worker Corporate Tax** *(RAND framework)* | Shields labor-heavy firms; trims windfall margins at hyper-automated firms without blocking transformative AI | Low distortion for high-$\pi$ AI; deters low-$\pi$ labor shedding | Positive retention incentive scaling automatically with $\Pi/L$ | **Moderate-Low without anti-abuse rules:** acute conglomerate headcount-dilution arbitrage (-42% tax via M&A) | **Moderate:** penalizes standalone pure-play domestic AI labs vs. foreign & conglomerate rivals | **Conditionally Sustainable (Tier 2 Backstop w/ Ring-Fencing)** |
| **4. Modest Transitional Automation / Token Levy** *(1–7%, time-limited)* | Modest short-run margin compression; must fade to zero | Small short-run drag; becomes costly if made permanent | Smooths transition displacement under borrowing constraints | **Low-Moderate:** acute definitional boundary & open-weight/offshore compute evasion | **Weak if unilateral** in tradables unless recycled into payroll cuts | **Tactical Transition Tool Only (Never Permanent)** |
| **5. Open-Ended Human-Hiring Deductions / Credits** *(Permanent wage subsidies)* | Short-run windfall to inframarginal claimants; higher funding taxes hurt economy-wide margins | High risk of induced cost disease, higher prices, and slower R&D | **Empirical failure:** 96% inframarginal in WOTC; VAT funding can *cut* aggregate employment | **Insolvent:** ERC hit >\$230B (2.7×); offsetting 10%/yr AI cost drop requires 9–18% of GDP by yr 10 | **Severe Drag:** subsidizes less-efficient production against foreign adopters | **Unsustainable (Avoid)** |

### Sequenced Policy Recommendations

The theoretical models, microeconometric evidence, and general equilibrium simulations point to a clear three-tier fiscal strategy:

1. **Tier 1 (Immediate, No-Regrets Core): Restore Factor Neutrality.** Eliminate the tax code's self-inflicted subsidy for marginal labor replacement before inventing novel technology taxes. Specifically, scale back OBBBA's permanent 100 percent immediate expensing under IRC §§ 168(k) and 174A for mature deployment hardware and routine software toward economic depreciation (preserving targeted credits for genuinely novel, high-spillover R&D and small, liquidity-constrained firms). Recycle every dollar of resulting revenue directly into lower employer FICA payroll taxes, heavily weighted toward the first \$60,000–\$80,000 of annual wages and early-career workers aged 22–29 to directly counter the entry-level hiring freeze documented by Brynjolfsson, Chandar, and Chen (2026).
2. **Tier 2 (Contingent Fiscal Base Diversification).** Prepare revenue instruments that decouple federal solvency from human payrolls without distorting production technology. Aligning long-term capital gains taxation with ordinary labor income and preparing a progressive, destination-based consumption tax (VAT with household rebates) directly address the CBO's 84.1 percent individual-and-payroll revenue concentration. If AI triggers a steep, sustained collapse in labor's share of GDP and extreme profit concentration in low-headcount monopolies, a RAND-style progressive profit-per-worker surcharge can serve as a targeted rent-capture backstop, provided it is drafted with mandatory line-of-business ring-fencing and consolidated anti-dilution rules.
3. **Tier 3 (Instruments to Reject).** Avoid permanent, open-ended tax deductions or credits aimed at paying firms to retain human labor over substantially superior AI systems, and reject permanent statutory "robot" or "AI model" excise taxes. The former fail through inframarginal leakage and compounding fiscal cost; the latter fail through definitional arbitrage and unilateral tradable-sector market-share loss.

### Concluding Remarks

Genuine empirical uncertainty remains on two fronts: whether AI's ten-year macroeconomic productivity impact resembles Acemoglu's (2025) conservative 0.53 percent cumulative TFP gain or Aghion and Bunel's (2025) 0.68 percentage points per year, and how rapidly entry-level white-collar hiring declines propagate up career ladders. That uncertainty strengthens, rather than weakens, the case for factor-tax neutrality. Rebalancing existing labor and capital wedges delivers positive employment and welfare gains under slow, incremental automation while positioning the tax base to absorb rapid, transformative AI without forcing firms to abandon productive technology.

---

## References

* Acemoglu, D. (2025). The Simple Macroeconomics of AI. *Economic Policy*, 40(121), 13–58.
* Acemoglu, D., Lelarge, C., & Restrepo, P. (2020). Competing with Robots: Firm-Level Evidence from France. *AEA Papers and Proceedings*, 110, 383–388.
* Acemoglu, D., Manera, A., & Restrepo, P. (2020). Does the U.S. Tax Code Favor Automation? *Brookings Papers on Economic Activity*, 2020(1), 231–300.
* Acemoglu, D., & Restrepo, P. (2018). The Race between Man and Machine: Implications of Technology for Growth, Factor Shares, and Employment. *American Economic Review*, 108(6), 1488–1542.
* Acemoglu, D., & Restrepo, P. (2019). Automation and New Tasks: How Technology Displaces and Reinstates Labor. *Journal of Economic Perspectives*, 33(2), 3–30.
* Acemoglu, D., & Restrepo, P. (2020). Robots and Jobs: Evidence from US Labor Markets. *Journal of Political Economy*, 128(6), 2188–2244.
* Aghion, P., & Bunel, S. (2025). AI and Growth: Where Do We Stand? *AEA Papers and Proceedings*, 115.
* Autor, D., Dorn, D., Katz, L. F., Patterson, C., & Van Reenen, J. (2020). The Fall of the Labor Share and the Rise of Superstar Firms. *Quarterly Journal of Economics*, 135(2), 645–709.
* Baumol, W. J. (1967). Macroeconomics of Unbalanced Growth: The Anatomy of Urban Crisis. *American Economic Review*, 57(3), 415–426.
* Beraja, M., & Zorzi, N. (2025). Inefficient Automation. *Review of Economic Studies*.
* Bessen, J., Goos, M., Salomons, A., & van den Berge, W. (2025). Automatic Reaction: What Happens to Workers at Firms That Automate? *Review of Economics and Statistics*.
* Brollo, F., Dabla-Norris, E., de Mooij, R., Garcia-Macia, D., Hanappi, T., Liu, L., & Nguyen, A. D. M. (2024). *Broadening the Gains from Generative AI: The Role of Fiscal Policies*. IMF Staff Discussion Note SDN/2024/002.
* Brynjolfsson, E., Chandar, B., & Chen, R. (2026). *Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence*. Stanford Digital Economy Lab Working Paper.
* Brynjolfsson, E., Li, D., & Raymond, L. R. (2025). Generative AI at Work. *Quarterly Journal of Economics*, 140(2), 889–942.
* Cahuc, P., Carcillo, S., & Le Barbanchon, T. (2019). The Effectiveness of Hiring Credits. *Review of Economic Studies*, 86(2), 593–626.
* Chamley, C. (1986). Optimal Taxation of Capital Income in General Equilibrium with Infinite Lives. *Econometrica*, 54(3), 607–622.
* Chetty, R., Guren, A., Manoli, D., & Weber, A. (2011). Are Micro and Macro Labor Supply Elasticities Consistent? *American Economic Review: Papers and Proceedings*, 101(3), 471–475.
* Congressional Budget Office. (2026). *The Budget and Economic Outlook: 2026 to 2036*. Washington, DC: U.S. Congressional Budget Office.
* Costinot, A., & Werning, I. (2023). Robots, Trade, and Luddism: A Sufficient Statistic Approach to Optimal Technology Regulation. *Review of Economic Studies*, 90(5), 2261–2291.
* Curtis, E. M., Garrett, D. G., Ohrn, E., Roberts, K. A., & Suárez Serrato, J. C. (2021). *Capital Investment and Labor Demand*. NBER Working Paper No. 29699.
* Diamond, P. A., & Mirrlees, J. A. (1971). Optimal Taxation and Public Production I: Production Efficiency. *American Economic Review*, 61(1), 8–27.
* Fuest, C., Peichl, A., & Siegloch, S. (2018). Do Higher Corporate Taxes Reduce Wages? Micro Evidence from Germany. *American Economic Review*, 108(2), 393–418.
* Garrett, D. G., Ohrn, E., & Suárez Serrato, J. C. (2020). Tax Policy and Local Labor Market Behavior. *American Economic Review: Insights*, 2(1), 83–100.
* Graetz, G., & Michaels, G. (2018). Robots at Work. *Review of Economics and Statistics*, 100(5), 753–768.
* Guerreiro, J., Rebelo, S., & Teles, P. (2022). Should Robots Be Taxed? *Review of Economic Studies*, 89(1), 279–311.
* Hall, R. E., & Jorgenson, D. W. (1967). Tax Policy and Investment Behavior. *American Economic Review*, 57(3), 391–414.
* Hamersma, S. (2008). The Effects of an Employer Subsidy on Employment Outcomes: A Study of the Work Opportunity and Welfare-to-Work Tax Credits. *Journal of Policy Analysis and Management*, 27(3), 498–520.
* Holtmann, S., Braun, E., Cho, H., Koch, M., & Langenmayr, N. (2025). *Investment Effects of a Quasi-Robot Tax: Evidence from South Korea*. arqus Discussion Paper.
* Humlum, A. (2021). *Robot Adoption and Labor Market Dynamics*. Working Paper, University of Chicago Booth School of Business.
* Jain, M., Mommaerts, C., & Weaver, J. (2026). *The Limits of Targeted Hiring Subsidies: Evidence from the Work Opportunity Tax Credit*. NBER Working Paper No. 35229 (May 2026).
* Judd, K. L. (1985). Redistributive Taxation in a Simple Perfect Foresight Model. *Journal of Public Economics*, 28(1), 59–83.
* Kang, D., Lee, J. H., & Quach, S. (2024). *The Welfare Effects of a Robot Tax: Evidence from a Tax Credit for Automation Technologies in Korea*. Working Paper.
* Karabarbounis, L., & Neiman, B. (2014). The Global Decline of the Labor Share. *Quarterly Journal of Economics*, 129(1), 61–103.
* Koch, M., Manuylov, I., & Smolka, M. (2021). Robots and Firms. *The Economic Journal*, 131(638), 2553–2584.
* Korinek, A., & Lockwood, L. M. (2026). *Public Finance in the Age of AI: A Primer*. NBER Working Paper No. 34873.
* Price, C. C., & Wenger, J. B. (2026). *Tax Policy Options to Promote Employment and Mitigate Federal Revenue Impacts in the Age of AI*. RAND Corporation (August 2026).
* Saez, E., Schoefer, B., & Seim, D. (2019). Payroll Taxes, Firm Behavior, and Rent Sharing: Evidence from a Young Workers' Tax Cut in Sweden. *American Economic Review*, 109(5), 1717–1763.
* Suárez Serrato, J. C., & Zidar, O. (2016). Who Benefits from State Corporate Tax Cuts? A Local Labor Markets Approach with Heterogeneous Firms. *American Economic Review*, 106(9), 2582–2624.
* Thuemmel, U. (2023). Optimal Taxation of Robots. *Journal of the European Economic Association*, 21(3), 1154–1190.
* U.S. Congress. (2025). *One Big Beautiful Bill Act (OBBBA)*, Public Law 119-21 (enacting IRC § 174A and permanently restoring 100% bonus depreciation under IRC § 168(k)). Signed July 4, 2025.
* U.S. Government Accountability Office. (2024). *Employee Retention Credit: IRS Should Continue to Improve Controls and Compliance Efforts*. Washington, DC: GAO.
* Zwick, E., & Mahon, J. (2017). Tax Policy and Heterogeneous Investment Behavior. *American Economic Review*, 107(1), 217–248.
