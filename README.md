# Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016–2023)

Replication package for the M.Sc. Economics dissertation analyzing whether the Reserve Bank of India's (RBI) March 2018 regulatory restriction on proprietary bank trading in currency futures induced a structural break in USD/INR volatility, whether GARCH volatility persistence and leverage effects shifted across policy regimes, whether direct RBI spot market interventions effectively reduced exchange rate volatility across dynamic horizons, and whether global macro shocks or domestic policy restrictions govern transitions between calm and turbulent volatility regimes over November 2016 to December 2023.

---

## 📌 Executive Summary & Main Findings

Using 1,736 daily observations (N = 1,736) across 86 calendar months (Nₘ = 86) from November 1, 2016 to December 29, 2023, this project evaluates four core research questions:

1. **No Policy-Induced Structural Break (RQ1):** The March 2018 RBI regulatory restriction on bank proprietary trading in currency futures failed to induce a statistically significant structural break in USD/INR exchange rate volatility (F = 0.808, p = 0.4491).

2. **Constancy of Volatility Persistence and Symmetry (RQ2):** USD/INR volatility exhibits strictly symmetric shock responses (γ = 0.010, p = 0.611) and extreme volatility persistence (β = 0.973, p < 0.001). A Likelihood Ratio (LR) test confirms parameter constancy across pre- and post-restriction subsamples (LR = 11.192, p = 0.0826).

3. **Ineffectiveness of Direct Spot Interventions (RQ3):** Jordà Local Projection (LP) impulse responses demonstrate that RBI direct spot market interventions exert no statistically significant or lasting stabilizing impact on exchange rate volatility across 1- to 12-month horizons (all p > 0.16).

4. **Exogenous Regime Drivers (RQ4):** A two-regime Markov-Switching GARCH (MS-GARCH) model identifies a persistent **Low-Volatility (Calm) regime** (μ₁ = 0.243, expected duration 8.99 months, 69.7% sample share) and an episodic **High-Volatility (Turbulent) regime** (μ₂ = 0.429, expected duration 3.80 months, 30.3% sample share across 6 distinct real-world crisis episodes). Time-Varying Transition Probability (TVTP) logit regressions confirm that regime switching is driven significantly by global risk appetite (**Global VIX**, p = 0.0162) and **crude oil volatility** (p = 0.0510), whereas the domestic policy restriction dummy is statistically insignificant (p = 0.2045).

> **Core Policy Implication:** Domestic currency futures trading restrictions and central bank spot market interventions do not alter the underlying volatility regime of the Indian Rupee, which remains predominantly governed by global macroeconomic shocks and international financial spillovers.

---

## 📁 Repository Structure

```text
.
├── code/
│   ├── stage1_data_construction.py
│   ├── stage11_stationarity_tests.py
│   ├── stage12_Chow_test.py
│   ├── stage13_search_for_unknown_breaks.py
│   ├── stage21_baseline_EGARCH(1,1).py
│   ├── stage22_subsample_estimation.py
│   ├── stage23_Parameter_tests.py
│   ├── stage24_Likelihood_Ratio_test.py
│   ├── stage31_local_projection_dataset.py
│   ├── stage32_Local_projection_regressions.py
│   ├── stage33_lp_baseline.py
│   ├── stage34_lp_subsample.py
│   ├── stage41_lp_subsample.py
│   ├── stage42_regime_persistence.py
│   ├── stage43_regime_timeline.py
│   └── stage44_policy_shift.py
│
├── data/
│   ├── README.md
│   ├── raw/
│   └── processed/
│
├── figures/
├── outputs/
├── paper/
├── requirements.txt
├── CITATION.cff
├── LICENSE
└── README.md
```

---

## 📊 Mapping: Code Files to Dissertation Results

The following table maps each Python code stage to its corresponding econometric methodology and exhibit in the dissertation.

| Code File | Econometric Method | Dissertation Exhibit / Result |
|---|---|---|
| `stage1_data_construction.py` | Data cleaning, log returns calculation (Rₜ), monthly realized volatility construction (σₘ) | **Table 1.1 & Figure 1.1:** Descriptive Statistics & Time Series Plots |
| `stage11_stationarity_tests.py` | Augmented Dickey-Fuller (ADF) & KPSS stationarity tests | **Table 1.2 & Figure 1.2:** Unit Root & Stationarity Diagnostics |
| `stage12_Chow_test.py` | Chow Linear Policy Break Test (F = 0.808, p = 0.4491) | **Table 1.3 & Figure 1.3:** Chow Break Test Regressions (Pre vs Post 2018) |
| `stage13_search_for_unknown_breaks.py` | Dynamic Programming & BIC Endogenous Structural Break Search | **Figure 1.4:** Endogenous Variance Break Search |
| `stage21_baseline_EGARCH(1,1).py` | Full-Sample EGARCH(1,1) with Student's t Error Innovations | **Table 2.1 & Figure 2.1:** Baseline EGARCH Parameters & News Impact Curve |
| `stage22_subsample_estimation.py` | Subsample EGARCH(1,1) Estimation (Pre- vs Post-March 2018) | **Table 2.2 & Figure 2.2:** Subsample Parameter Comparison |
| `stage23_Parameter_tests.py` | Hypothesis testing for asymmetry (γ = 0) & persistence (β = 1) | **Figure 2.3:** Parameter Point Estimates & 95% Confidence Intervals |
| `stage24_Likelihood_Ratio_test.py` | Likelihood Ratio (LR) Joint Parameter Instability Test (LR = 11.192, p = 0.0826) | **Table 2.3 & Figure 2.4:** Log-Likelihood Curves & Stability Test |
| `stage31_local_projection_dataset.py` | Merging macro control variables and constructing h = 1 to 12 monthly leads | **Table 3.1 & Figure 3.1:** Local Projection Data Matrix & Horizons |
| `stage32_Local_projection_regressions.py` | Jordà (2005) Local Projections with Newey-West HAC Standard Errors | **Table 3.2 & Figures 3.2–3.4:** Dynamic Impulse Response Functions (1–12 Months) |
| `stage33_lp_baseline.py` | Baseline Local Projection Regression Model | **Table 3.3:** Full Sample LP Estimates |
| `stage34_lp_subsample.py` | Subsample LP IRF Comparison & Horizon Statistical Difference Tests | **Table 3.4:** Subsample Local Projection Comparison |
| `stage41_lp_subsample.py` | Daily 2-Regime Markov-Switching GARCH(1,1) Estimation | **Table 4.1 & Figure 4.1:** Daily MS-GARCH Filtered State Probabilities |
| `stage42_regime_persistence.py` | Monthly 2-Regime MS Model, Transition Matrix (P), & Expected Duration (dᵢ) | **Table 4.2 & Figure 4.2:** Transition Heatmap & Regime Duration Distributions |
| `stage43_regime_timeline.py` | Episode Classification & Economic Event Mapping (6 Crisis Episodes) | **Table 4.3 & Figure 4.3:** High-Volatility Crisis Episode Timeline |
| `stage44_policy_shift.py` | Policy-Dependent Time-Varying Transition Probability (TVTP) Logit Regressions | **Table 4.4 & Figure 4.4:** TVTP Logit Coefficients & Macro Control Effects |

---

## 📈 Identified High-Volatility Crisis Episodes (2016–2023)

The two-regime Markov-switching model isolates six distinct high-volatility episodes (P̂(Sₜ = High) > 0.5).

| Episode | Period | Duration | Avg. P(High) | Peak Volatility | Major Real-World Economic Trigger |
|:---:|:---:|:---:|:---:|:---:|---|
| **1** | May 2018 – May 2019 | 13 months | 0.910 | 0.655 | Emerging market currency sell-off, crude oil surge & US Fed rate hikes |
| **2** | Aug 2019 – Sep 2019 | 2 months | 0.999 | 0.531 | Escalating US-China trade war & domestic corporate tax cuts |
| **3** | Mar 2020 – Apr 2020 | 2 months | 1.000 | 0.625 | Global COVID-19 pandemic onset & financial market crash |
| **4** | Feb 2021 – Apr 2021 | 3 months | 0.811 | 0.515 | India's second COVID-19 wave & US Treasury yield spike |
| **5** | Feb 2022 – Mar 2022 | 2 months | 0.843 | 0.465 | Russia-Ukraine war outbreak & global energy price shock |
| **6** | Sep 2022 – Nov 2022 | 3 months | 0.649 | 0.421 | Aggressive 75 bps US Federal Reserve monetary tightening cycle |

---

## 🗄️ Data & Data Availability

All financial market data used in this dissertation were sourced directly from public databases and commercial terminals.

- **USD/INR Spot Exchange Rates:** Daily closing rates extracted from the Bloomberg Terminal (`PX_LAST`).
- **Global & Domestic Risk Proxies:** CBOE Volatility Index (Global VIX from FRED/Bloomberg), Brent Crude Oil futures price, Net Foreign Institutional Investor (FII) flows, and 91-day T-bill vs. US 10-Year Treasury Yield differentials (`macro_data1.xls`).
- **Intervention & Policy Indicators:** RBI direct spot market intervention dummy and March 2018 Currency Futures Policy Restriction Dummy (PD₍₂₀₁₈₎).

> **Note:** Raw data files (`usd_inr_daily.xlsx`, `macro_data1.xls`) are not publicly redistributed in this repository due to third-party licensing constraints. Refer to `data/README.md` for exact file formats and variable naming requirements.

---

## ⚙️ Getting Started & Replication Instructions

### Prerequisites

- Python 3.10+
- Required packages listed in `requirements.txt`:
  - `numpy`
  - `pandas`
  - `scipy`
  - `statsmodels`
  - `arch`
  - `matplotlib`
  - `seaborn`
  - `openpyxl`
  - `jupyter`

### Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/<your-username>/Exchange-Rate-Volatility-Central-Bank-Intervention-India.git

cd Exchange-Rate-Volatility-Central-Bank-Intervention-India
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Add raw data files**

Place the downloaded raw data files (`usd_inr_daily.xlsx` and `macro_data1.xls`) into the `data/raw/` directory.

**4. Run the analysis pipeline**

Execute the stages sequentially in numerical order.

```bash
python code/stage1_data_construction.py
python code/stage11_stationarity_tests.py
python code/stage12_Chow_test.py
python code/stage13_search_for_unknown_breaks.py
python "code/stage21_baseline_EGARCH(1,1).py"
python code/stage22_subsample_estimation.py
python code/stage23_Parameter_tests.py
python code/stage24_Likelihood_Ratio_test.py
python code/stage31_local_projection_dataset.py
python code/stage32_Local_projection_regressions.py
python code/stage33_lp_baseline.py
python code/stage34_lp_subsample.py
python code/stage41_lp_subsample.py
python code/stage42_regime_persistence.py
python code/stage43_regime_timeline.py
python code/stage44_policy_shift.py
```

---

## 👤 Author & Academic Supervision

**Author:** Vatsala Srivastava

- Degree: M.Sc. Economics (Batch 2025–2027)
- Roll Number: `ME25005`
- School of Economics, XIM University, Bhubaneswar, India

**Academic Supervisor:** Prof. Golaka C. Nath

- Dean, School of Economics, XIM University, Bhubaneswar, India

---

## 📄 Citation

If you use this codebase or methodology in your academic research, please cite it as follows:

```bibtex
@mastersthesis{srivastava2025exchangerate,
  author       = {Srivastava, Vatsala},
  title        = {Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016--2023)},
  school       = {School of Economics, XIM University},
  year         = {2025},
  type         = {M.Sc. Economics Dissertation},
  address      = {Bhubaneswar, India},
  note         = {Supervised by Prof. Golaka C. Nath}
}
```

---

## 📜 License

- **Code (`code/`):** [MIT License](LICENSE)
- **Dissertation Document & Outputs (`paper/`, `outputs/`, `figures/`):** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

---
