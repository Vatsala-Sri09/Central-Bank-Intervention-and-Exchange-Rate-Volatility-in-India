# Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016–2023)

Replication package for the M.Sc. Economics dissertation investigating whether the Reserve Bank of India's (RBI) March 2018 regulatory restriction on bank proprietary trading in currency futures induced a structural break in USD/INR volatility, whether GARCH volatility persistence and leverage asymmetry shifted across policy regimes, whether direct RBI spot market interventions effectively reduced exchange rate volatility across dynamic horizons, and whether domestic policy constraints or global macroeconomic shocks govern transitions between calm and turbulent volatility regimes over the period November 2016 to December 2023.

---

## 📌 Main Findings & Econometric Overview

Using $1,736$ daily observations ($N = 1,736$) across $86$ calendar months ($N_m = 86$) from November 1, 2016 to December 29, 2023, this study evaluates four core research questions concerning central bank intervention and exchange rate dynamics in India:

* **No Structural Break in Volatility (RQ1)**: The March 2018 RBI regulatory restriction on bank proprietary position-taking in currency futures failed to induce a statistically significant structural break in USD/INR realized volatility ($F = 0.808$, $p = 0.4491$). Endogenous break searches using dynamic programming under Bayesian Information Criterion (BIC) penalty confirm no structural shift at the enforcement date.
* **Constancy of Volatility Persistence and Symmetry (RQ2)**: Full-sample EGARCH(1,1) estimates demonstrate strictly symmetric shock responses ($\gamma = 0.010$, $p = 0.611$) and high volatility persistence ($eta = 0.973$, $p < 0.001$). A Likelihood Ratio (LR) test confirms joint parameter constancy across pre- and post-restriction subsamples ($LR = 11.192$, $p = 0.0826$).
* **Ineffectiveness of Direct Spot Interventions (RQ3)**: Jordà (2005) Local Projection (LP) impulse responses with Newey-West HAC standard errors demonstrate that direct RBI spot market intervention shocks exert no statistically significant or lasting stabilizing impact on exchange rate volatility across $1$- to $12$-month horizons (all $p > 0.16$). Interaction models confirm no statistical attenuation of intervention effectiveness post-2018.
* **Exogenous Drivers of Regime Transitions (RQ4)**: A two-regime Markov-Switching model isolates a persistent **Low-Volatility (Calm) regime** ($\mu_1 = 0.243$, expected duration $8.99$ months, $69.7\%$ sample share) and an episodic **High-Volatility (Turbulent) regime** ($\mu_2 = 0.429$, expected duration $3.80$ months, $30.3\%$ sample share across 6 stress episodes). Time-Varying Transition Probability (TVTP) logit regressions prove regime switching is driven significantly by global risk appetite (**Global VIX**, $p = 0.0162$) and **crude oil volatility** ($p = 0.0510$), while the domestic regulatory dummy remains statistically insignificant ($p = 0.2045$).

> **Core Implications**: Domestic currency futures trading restrictions and central bank spot market interventions do not alter the underlying volatility regime of the Indian Rupee. USD/INR exchange rate dynamics remain predominantly governed by global macroeconomic shocks and international financial spillovers.

---

## 📁 Repository Structure

```text
.
├── code/
│   ├── 01_data_construction.py              # Raw rates to daily log returns & monthly realized vol
│   ├── 02_stationarity_diagnostics.py       # ADF and KPSS unit root stationarity tests
│   ├── 03_chow_policy_break_test.py         # Linear Chow test for March 2018 policy break
│   ├── 04_endogenous_break_search.py        # Dynamic programming & BIC variance break search
│   ├── 05_baseline_egarch_model.py          # Full-sample EGARCH(1,1) model with Student's t errors
│   ├── 06_subsample_egarch_estimation.py    # Subsample EGARCH estimation (Pre vs Post March 2018)
│   ├── 07_asymmetry_persistence_tests.py    # Parameter z-tests for asymmetry (gamma=0) & persistence (beta=1)
│   ├── 08_likelihood_ratio_stability_test.py# Likelihood Ratio (LR) joint parameter constancy test
│   ├── 09_lp_dataset_construction.py        # Local Projections lead matrix (h=1..12) & macro controls
│   ├── 10_lp_interaction_regressions.py     # Jordà (2005) LPs with HAC standard errors & policy interactions
│   ├── 11_lp_baseline_irf.py                # Full-sample baseline LP impulse response functions
│   ├── 12_lp_subsample_comparison.py        # Subsample LP IRF estimation & Z-test horizon differences
│   ├── 13_ms_garch_daily_estimation.py      # Daily 2-Regime MS-GARCH(1,1) model estimation
│   ├── 14_ms_monthly_regime_persistence.py  # Monthly 2-Regime MS model, transition matrix & durations
│   ├── 15_regime_timeline_classification.py # High-volatility episode classification & event mapping
│   └── 16_policy_shift_regime_dynamics.py   # TVTP logit regressions for policy vs global macro drivers
├── data/
│   ├── README.md                            # Data codebook, variable specifications, & licensing
│   ├── raw/                                 # Raw Excel exports (Bloomberg, FRED, RBI DBIE)
│   └── processed/                           # Calculated daily returns, monthly vol, & LP matrices
├── outputs/                                 # Tables (CSV) and figures (PNG) for each analysis stage
├── paper/                                   # Dissertation draft text and exhibit listings
├── requirements.txt                         # Python package dependencies
├── CITATION.cff                             # Citation metadata
├── LICENSE                                  # Code and documentation licenses
└── README.md                                # Master repository documentation
```

---

## 📊 Mapping: Code Files to Dissertation Results

The table below maps each script in the `code/` folder to its primary econometric methodology and corresponding exhibit in the dissertation paper:

| Stage / Code File | Econometric Methodology | Dissertation Exhibit / Result |
| :--- | :--- | :--- |
| `01_data_construction.py`<br>*(stage1_data construction.py)* | USD/INR rate cleaning, daily log returns ($R_t$), monthly realized volatility ($\sigma_m$) | **Table 1.1 & Figure 1.1**: Descriptive Statistics & USD/INR Time Series |
| `02_stationarity_diagnostics.py`<br>*(stage11_stationarity tests.py)* | Augmented Dickey-Fuller (ADF) & KPSS stationarity tests | **Table 1.2 & Figure 1.2**: Unit Root Diagnostics |
| `03_chow_policy_break_test.py`<br>*(stage12_Chow test.py)* | Linear Chow test for policy structural break ($F = 0.808$, $p = 0.4491$) | **Table 1.3 & Figure 1.3**: Chow Break Test Regressions |
| `04_endogenous_break_search.py`<br>*(stage13_search for unknown breaks.py)* | Dynamic programming & BIC-penalized endogenous variance break search | **Figure 1.4**: Endogenous Variance Break Search |
| `05_baseline_egarch_model.py`<br>*(stage21_baseline EGARCH(1,1).py)* | Full-sample EGARCH(1,1) with Student's $t$ distributed innovations | **Table 2.1 & Figure 2.1**: Baseline EGARCH Parameters & News Impact Curve |
| `06_subsample_egarch_estimation.py`<br>*(stage22_subsample estimation.py)* | Subsample EGARCH(1,1) estimation (Pre- vs. Post-March 2018 policy break) | **Table 2.2 & Figure 2.2**: Subsample EGARCH Comparison |
| `07_asymmetry_persistence_tests.py`<br>*(stage23_Parameter tests.py)* | Hypothesis testing for leverage asymmetry ($\gamma = 0$) & persistence ($eta = 1$) | **Figure 2.3**: Subsample Parameter Point Estimates & 95% CIs |
| `08_likelihood_ratio_stability_test.py`<br>*(stage24_Likelihood Ratio test.py)* | Likelihood Ratio ($LR$) joint parameter stability test ($LR = 11.192$, $p = 0.0826$) | **Table 2.3 & Figure 2.4**: Log-Likelihood Curves & Stability Test |
| `09_lp_dataset_construction.py`<br>*(stage31_local-projection dataset.py)* | Macro control integration & lead matrix construction ($h = 1 \dots 12$) | **Table 3.1 & Figure 3.1**: Local Projection Data Matrix |
| `10_lp_interaction_regressions.py`<br>*(stage32_Local-projection regressions.py)* | Jordà (2005) LPs with Newey-West HAC errors & policy interaction terms | **Table 3.2 & Figures 3.2–3.4**: Policy Interaction LP Estimates |
| `11_lp_baseline_irf.py`<br>*(stage33_lp_baseline.py)* | Full-sample baseline Local Projection impulse response functions | **Table 3.3**: Full-Sample Baseline IRF Coefficients |
| `12_lp_subsample_comparison.py`<br>*(stage34_lp_subsample.py)* | Subsample LP IRF comparison & asymptotic $Z$-test differential statistics | **Table 3.4 & Figure 3.5**: Subsample LP IRFs & Differential $Z$-tests |
| `13_ms_garch_daily_estimation.py`<br>*(stage41_lp_subsample.py)* | Daily 2-Regime Markov-Switching GARCH(1,1) model estimation | **Table 4.1 & Figure 4.1**: Daily MS-GARCH Parameter Estimates & Probabilities |
| `14_ms_monthly_regime_persistence.py`<br>*(stage42_regime_persistence.py)* | Monthly 2-Regime MS model, transition matrix ($P$), & expected durations ($d_i$) | **Table 4.2 & Figure 4.2**: Monthly Transition Heatmap & Regime Durations |
| `15_regime_timeline_classification.py`<br>*(stage43_regime_timeline.py)* | High-volatility episode classification ($\hat{P}(S_t = \text{High}) > 0.5$) & event mapping | **Table 4.3 & Figure 4.3**: High-Volatility Stress Episode Timeline |
| `16_policy_shift_regime_dynamics.py`<br>*(stage44_policy_shift.py)* | Policy-dependent Time-Varying Transition Probability (TVTP) logit regressions | **Table 4.4 & Figure 4.4**: TVTP Logit Estimates & Macro Control Drivers |

---

## 📈 Identified High-Volatility Crisis Episodes (2016–2023)

The two-regime Markov-switching model isolates six distinct high-volatility market stress episodes ($\hat{P}(S_t = \text{High}) > 0.5$):

| Episode | Period | Duration | Avg. $\hat{P}(\text{High})$ | Peak Volatility | Major Real-World Economic Trigger |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | May 2018 – May 2019 | 13 months | 0.910 | 0.655 | Emerging market currency sell-off, crude oil surge & US Fed rate hikes |
| **2** | Aug 2019 – Sep 2019 | 2 months | 0.999 | 0.531 | Escalating US-China trade tensions & domestic corporate tax cuts |
| **3** | Mar 2020 – Apr 2020 | 2 months | 1.000 | 0.625 | Global COVID-19 pandemic onset & financial market sell-off |
| **4** | Feb 2021 – Apr 2021 | 3 months | 0.811 | 0.515 | India second COVID-19 wave & US Treasury yield spike |
| **5** | Feb 2022 – Mar 2022 | 2 months | 0.843 | 0.465 | Geopolitical conflict outbreak & global energy price shock |
| **6** | Sep 2022 – Nov 2022 | 3 months | 0.649 | 0.421 | Aggressive 75 bps US Federal Reserve monetary tightening cycle |

---

## 🗄️ Data & Data Availability

All financial market data utilized in this study were obtained from public financial databases and institutional terminals:

* **USD/INR Spot Exchange Rates**: Daily closing exchange rates (`PX_LAST`) sourced from the Bloomberg Terminal.
* **Global & Domestic Risk Proxies**: CBOE Volatility Index (Global VIX from FRED/Bloomberg), Brent Crude Oil futures price (`DCRUD`), Net Foreign Institutional Investor flows (`NETT_FII_FLOWS`), and 91-day T-bill vs. US 10-Year Treasury Yield differentials (`macro_data1.xls`).
* **Intervention & Policy Indicators**: RBI monthly direct spot market intervention dummy and March 2018 Currency Futures Policy Restriction Dummy ($PD_{2018}$).

> **Licensing Notice**: Raw Bloomberg and commercial database files (`usd_inr_daily.xlsx`, `macro_data1.xls`) cannot be publicly redistributed in this repository due to third-party data vendor licensing constraints. See `data/README.md` for variable specifications, data schema, and formatting instructions to run the replication pipeline on self-provided raw data.

---

## ⚙️ Getting Started & Replication Pipeline

### Prerequisites

* Python 3.10 or newer
* Core dependencies listed in `requirements.txt`: `numpy`, `pandas`, `scipy`, `statsmodels`, `arch`, `matplotlib`, `openpyxl`

### Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/<your-username>/USD-INR-Exchange-Rate-Volatility-India.git
   cd USD-INR-Exchange-Rate-Volatility-India
   ```

2. **Install Required Packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Populate Raw Data Directory**
   Place your raw data files (`usd_inr_daily.xlsx` and `macro_data1.xls`) into the `data/raw/` folder as instructed in `data/README.md`.

4. **Execute Analysis Pipeline Sequentially**
   Run the scripts in numerical order to reproduce all results, tables, and figures:
   ```bash
   # Stage 1: Data Construction & Structural Break Tests (RQ1)
   python code/01_data_construction.py
   python code/02_stationarity_diagnostics.py
   python code/03_chow_policy_break_test.py
   python code/04_endogenous_break_search.py

   # Stage 2: EGARCH Asymmetry & Persistence Modeling (RQ2)
   python code/05_baseline_egarch_model.py
   python code/06_subsample_egarch_estimation.py
   python code/07_asymmetry_persistence_tests.py
   python code/08_likelihood_ratio_stability_test.py

   # Stage 3: Local Projections & Dynamic Impulse Responses (RQ3)
   python code/09_lp_dataset_construction.py
   python code/10_lp_interaction_regressions.py
   python code/11_lp_baseline_irf.py
   python code/12_lp_subsample_comparison.py

   # Stage 4: Markov-Switching GARCH & Regime Transition Dynamics (RQ4)
   python code/13_ms_garch_daily_estimation.py
   python code/14_ms_monthly_regime_persistence.py
   python code/15_regime_timeline_classification.py
   python code/16_policy_shift_regime_dynamics.py
   ```

---

## 👤 Author & Academic Supervision

* **Author**: Vatsala Srivastava
  * **Degree**: M.Sc. Economics (Batch 2025–2027)
  * **Roll Number**: ME25005
  * **Institution**: School of Economics, XIM University, Bhubaneswar, Odisha, India
* **Academic Supervisor**: Prof. Golaka C. Nath
  * **Designation**: Dean, School of Economics, XIM University, Bhubaneswar, Odisha, India

---

## 📄 Citation

If you reference this codebase or empirical findings in your research, please cite the dissertation as follows:

```bibtex
@mastersthesis{Srivastava2026Dissertation,
  author       = {Vatsala Srivastava},
  title        = {Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016--2023)},
  school       = {School of Economics, XIM University},
  year         = {2026},
  type         = {M.Sc. Economics Dissertation},
  address      = {Bhubaneswar, India},
  note         = {Supervised by Prof. Golaka C. Nath}
}
```

---

## 📜 License

* **Code (`code/`)**: Licensed under the [MIT License](LICENSE).
* **Paper & Outputs (`paper/`, `outputs/`)**: Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
* **Data**: Raw third-party data series remain subject to the terms and conditions of their respective data providers (Bloomberg Terminal, Federal Reserve Bank of St. Louis FRED, Reserve Bank of India DBIE).
