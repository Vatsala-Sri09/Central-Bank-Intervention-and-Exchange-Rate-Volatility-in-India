# Central-Bank-Intervention-and-Exchange-Rate-Volatility-in-India

## Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016–2023)

Replication package for the M.Sc. Economics dissertation analyzing whether the Reserve Bank of India’s (RBI) March 2018 regulatory restrictions on exchange-traded currency futures markets induced a structural break in USD/INR volatility, whether volatility persistence and asymmetric leverage effects shifted across policy regimes, whether direct RBI spot market interventions effectively reduced exchange rate volatility across dynamic horizons, and whether global macroeconomic shocks or domestic regulatory curbs govern transitions between calm and turbulent volatility regimes over the sample period from November 1, 2016 to December 29, 2023.

---

## What This Project Does

The Reserve Bank of India actively manages foreign exchange market dynamics through direct spot market interventions and macroprudential market regulations. Using a high-frequency daily dataset ($N = 1,736$ daily observations) aggregated across $N_m = 86$ calendar months (November 2016 to December 2023), this empirical project evaluates the structural stability, dynamic persistence, and state-dependent regime transitions of USD/INR exchange rate volatility.

The codebase executes a multi-stage econometric workflow:

* **Constructs Baseline Variables & Stationarity Diagnostics**: Preprocesses daily spot exchange rates into daily log returns ($R_t$) and monthly realized volatility ($\sigma_m$), verifying stationarity using Augmented Dickey-Fuller (ADF) and Kwiatkowski-Phillips-Schmidt-Shin (KPSS) tests.

* **Evaluates Policy-Induced Structural Breaks**: Fits linear regression models pre- and post-March 2018 (when RBI restricted proprietary bank trading in currency futures) and executes Chow policy break tests alongside endogenous variance break search algorithms.

* **Models Volatility Persistence & Asymmetric Shock Responses**: Estimates baseline and subsample EGARCH(1,1) specifications with Student's $t$ distributed errors to test for leverage effects ($\gamma$) and volatility persistence ($\beta$), evaluating parameter constancy across policy regimes via Likelihood Ratio (LR) tests.

* **Traces Dynamic Intervention Effectiveness**: Implements Jordà (2005) Local Projection impulse response functions across 1- to 12-month horizons to measure the impact of net RBI spot market interventions on exchange rate volatility.

* **Classifies Volatility Regimes & Identifies Exogenous Drivers**: Fits a two-regime Markov-Switching GARCH (MS-GARCH) model to separate Low-Volatility (Calm) and High-Volatility (Turbulent) states, and estimates Time-Varying Transition Probability (TVTP) logit regressions to evaluate whether regime switching is driven by global risk appetite (Global VIX), crude oil volatility, or domestic policy curbs.

---

## Main Findings (From the Dissertation)

* **No Policy-Induced Structural Break**: The March 2018 RBI restriction on bank proprietary futures trading failed to induce a statistically significant structural break in USD/INR exchange rate volatility ($F = 0.808, p = 0.4491$). Mean realized volatility remained statistically comparable pre-policy ($\mu = 0.259$) and post-policy ($\mu = 0.307$).

* **Constancy of Volatility Persistence and Symmetry**: USD/INR volatility exhibits strictly symmetric shock responses ($\gamma = 0.010, p = 0.611$) with extreme persistence ($\beta = 0.973, p < 0.001$). A Likelihood Ratio test ($LR = 11.192, p = 0.0826$) confirms parameter stability across pre- and post-restriction subsamples, rejecting the hypothesis of policy-induced parameter shifts.

* **Ineffectiveness of Direct Spot Interventions**: Jordà Local Projection impulse responses show that RBI direct spot market interventions exert no statistically significant or persistent stabilizing impact on volatility across 1- to 12-month horizons (all $p > 0.16$).

* **Exogenous Regime Drivers & Crisis Episodes**: A two-regime MS-GARCH framework identifies a persistent Low-Volatility regime ($\mu_1 = 0.243$, expected duration 8.99 months, 69.7% sample share) and an episodic High-Volatility regime ($\mu_2 = 0.429$, expected duration 3.80 months across 6 real-world crisis episodes). TVTP logit regressions confirm that transition probabilities into turbulent states are driven by global risk sentiment (Global VIX, $p = 0.0162$) and international crude oil volatility ($p = 0.0510$), whereas the domestic policy restriction dummy is statistically insignificant ($\beta = 0.412, p = 0.2045$).

The 6 high-volatility crisis episodes identified across the 86-month sample period include:

1. **May 2018 – May 2019** (13 months, peak volatility 0.655): Emerging market currency sell-off, crude oil price surge, and US Federal Reserve rate hikes.

2. **August 2019 – September 2019** (2 months, peak volatility 0.531): Escalation of the US-China trade war and domestic corporate tax cuts.

3. **March 2020 – April 2020** (2 months, peak volatility 0.625): COVID-19 global pandemic outbreak and financial market crash.

4. **February 2021 – April 2021** (3 months, peak volatility 0.515): India's second COVID-19 wave and rising US treasury yields.

5. **February 2022 – March 2022** (2 months, peak volatility 0.465): Outbreak of the Russia-Ukraine war and international oil price spikes.

6. **September 2022 – November 2022** (3 months, peak volatility 0.421): Aggressive 75 bps US Federal Reserve rate hikes.

---

## Repository Structure

The complete directory structure of this replication package is organized as follows:

```text
.
├── CITATION.md
├── LICENSE
├── README.md
├── requirements.txt
├── Code/
│   ├── 01_rbi_futures_restriction_structural_break/
│   │   ├── 01_chow_policy_break_test.txt
│   │   ├── 01_data_construction.txt
│   │   ├── 01_endogenous_break_search.txt
│   │   └── 01_stationarity_diagnostics.txt
│   ├── 02_volatility_persistence_asymmetry/
│   │   ├── 01_baseline_egarch_model.txt
│   │   ├── 02_subsample_egarch_estimation.txt
│   │   ├── 03_asymmetry_persistence_tests.txt
│   │   └── 04_likelihood_ratio_stability_test.txt
│   ├── 03_spot_intervention_effectiveness/
│   │   ├── 03_lp_baseline_irf.txt
│   │   ├── 03_lp_dataset_construction.txt
│   │   ├── 03_lp_interaction_regressions.txt
│   │   └── 03_lp_subsample_comparison.txt
│   └── 04_high_volatility_regime_probabilities/
│       ├── 04_ms_garch_daily_estimation.txt
│       ├── 04_ms_monthly_regime_persistence.txt
│       ├── 04_policy_shift_regime_dynamics.txt
│       └── 04_regime_timeline_classification.txt
├── Data/
│   └── README.md
├── Paper/
│   └── Vatsala Srivastava_ME25005.docx
├── Result/
│   ├── 01_rbi_futures_restriction_structural_break/
│   │   ├── Figure/
│   │   │   ├── 01_fig1.1_overview_exchange_rate_returns_volatility.png
│   │   │   ├── 01_fig1.2_stationarity_acf_pacf_diagnostics.png
│   │   │   ├── 01_fig1.3_chow_linear_regressions_scatter.png
│   │   │   └── 01_fig1.4_endogenous_break_search_regimes.png
│   │   └── Table/
│   │       ├── 01_chow_test_structural_break_results.csv
│   │       ├── 01_daily_log_returns_usd_inr.csv
│   │       ├── 01_endogenous_variance_breaks.csv
│   │       └── 01_monthly_realized_volatility_usd_inr.csv
│   ├── 02_volatility_persistence_asymmetry/
│   │   ├── Figure/
│   │   │   ├── 02_fig2.1_baseline_egarch_conditional_volatility.png
│   │   │   ├── 02_fig2.2_subsample_egarch_parameters.png
│   │   │   ├── 02_fig2.3_parameter_asymmetry_persistence_ci.png
│   │   │   └── 02_fig2.4_likelihood_ratio_parameter_stability.png
│   │   └── Table/
│   │       ├── 02_egarch_daily_conditional_volatility.csv
│   │       ├── 02_egarch_subsample_comparison.csv
│   │       ├── 02_likelihood_ratio_stability_test.csv
│   │       └── 02_parameter_asymmetry_persistence_tests.csv
│   ├── 03_spot_intervention_effectiveness/
│   │   ├── Figures/
│   │   │   ├── 03_fig3_1_lp_framing_data_availability.png
│   │   │   ├── 03_fig3_2_full_sample_lp_irf.png
│   │   │   ├── 03_fig3_3_subsample_lp_irf.png
│   │   │   └── 03_fig3_4_subsample_difference_curves.png
│   │   └── Tables/
│   │       ├── 03_local_projection_full_sample_results.csv
│   │       ├── 03_local_projection_monthly_processed_dataset.csv
│   │       ├── 03_local_projection_subsample_difference_tests.csv
│   │       ├── 03_local_projection_subsample_results.csv
│   │       └── 03_master_macroeconomic_dataset.csv
│   └── 04_high_volatility_regime_probabilities/
│       ├── Figure/
│       │   ├── 04_fig_4.1_msgarch_filtered_smoothed_probabilities.png
│       │   ├── 04_fig_4.2_regime_transition_heatmap_duration.png
│       │   ├── 04_fig_4.3_high_volatility_crisis_episodes_timeline.png
│       │   └── 04_fig_4.4_tvtp_logit_diagnostics_policy_impact.png
│       └── Tables/
│           ├── 04_high_volatility_crisis_episodes_timeline.csv
│           ├── 04_monthly_filtered_smoothed_probabilities.csv
│           ├── 04_monthly_regime_classification_matrix.csv
│           ├── 04_msgarch_monthly_regime_parameters.csv
│           ├── 04_msgarch_regime_durations_.csv
│           └── 04_tvtp_logit_driver_probabilities.csv
└── README.md
```

---

## Which Code Produces Which Result

The table below provides a detailed mapping connecting each code module in `Code/` to its corresponding econometric methodology and output exhibits in `Result/`:

| Folder / Code Script | Econometric Method | Dissertation Exhibits (Tables & Figures) |
| :--- | :--- | :--- |
| **Code/01_rbi_futures_restriction_structural_break/** | | |
| `01_data_construction.txt` | Returns transformation ($R_t$), monthly realized volatility ($\sigma_m$) construction | `Result/01_rbi_futures_restriction_structural_break/Table/01_daily_log_returns_usd_inr.csv`, `01_monthly_realized_volatility_usd_inr.csv` |
| `01_stationarity_diagnostics.txt` | ADF unit root and KPSS stationarity tests | `Result/01_rbi_futures_restriction_structural_break/Figure/01_fig1.2_stationarity_acf_pacf_diagnostics.png` |
| `01_chow_policy_break_test.txt` | Chow policy break linear regressions (Pre- vs. Post-March 2018) | `Result/01_rbi_futures_restriction_structural_break/Table/01_chow_test_structural_break_results.csv`; `Figure/01_fig1.1_overview_exchange_rate_returns_volatility.png`, `01_fig1.3_chow_linear_regressions_scatter.png` |
| `01_endogenous_break_search.txt` | Modified ICSS / Bai-Perron endogenous variance break search | `Result/01_rbi_futures_restriction_structural_break/Table/01_endogenous_variance_breaks.csv`; `Figure/01_fig1.4_endogenous_break_search_regimes.png` |
| **Code/02_volatility_persistence_asymmetry/** | | |
| `01_baseline_egarch_model.txt` | Full-sample EGARCH(1,1) with Student's $t$ innovations | `Result/02_volatility_persistence_asymmetry/Table/02_egarch_daily_conditional_volatility.csv`; `Figure/02_fig2.1_baseline_egarch_conditional_volatility.png` |
| `02_subsample_egarch_estimation.txt` | Subsample EGARCH(1,1) estimation (Pre- vs. Post-March 2018) | `Result/02_volatility_persistence_asymmetry/Table/02_egarch_subsample_comparison.csv`; `Figure/02_fig2.2_subsample_egarch_parameters.png` |
| `03_asymmetry_persistence_tests.txt` | Hypothesis tests for leverage parameter ($\gamma$) and persistence ($\beta$) | `Result/02_volatility_persistence_asymmetry/Table/02_parameter_asymmetry_persistence_tests.csv`; `Figure/02_fig2.3_parameter_asymmetry_persistence_ci.png` |
| `04_likelihood_ratio_stability_test.txt` | Joint Likelihood Ratio (LR) log-likelihood parameter stability test | `Result/02_volatility_persistence_asymmetry/Table/02_likelihood_ratio_stability_test.csv`; `Figure/02_fig2.4_likelihood_ratio_parameter_stability.png` |
| **Code/03_spot_intervention_effectiveness/** | | |
| `03_lp_dataset_construction.txt` | Aggregation of monthly spot intervention & macro controls | `Result/03_spot_intervention_effectiveness/Tables/03_local_projection_monthly_processed_dataset.csv`, `03_master_macroeconomic_dataset.csv` |
| `03_lp_baseline_irf.txt` | Jordà (2005) Local Projections full-sample impulse response functions ($h=1\dots12$) | `Result/03_spot_intervention_effectiveness/Tables/03_local_projection_full_sample_results.csv`; `Figures/03_fig3_1_lp_framing_data_availability.png`, `03_fig3_2_full_sample_lp_irf.png` |
| `03_lp_subsample_comparison.txt` | Subsample Local Projection IRF estimation (Pre- vs. Post-2018) | `Result/03_spot_intervention_effectiveness/Tables/03_local_projection_subsample_results.csv`; `Figures/03_fig3_3_subsample_lp_irf.png` |
| `03_lp_interaction_regressions.txt` | Subsample IRF difference test curves and macro interaction terms | `Result/03_spot_intervention_effectiveness/Tables/03_local_projection_subsample_difference_tests.csv`; `Figures/03_fig3_4_subsample_difference_curves.png` |
| **Code/04_high_volatility_regime_probabilities/** | | |
| `04_ms_garch_daily_estimation.txt` | Two-regime MS(2)-GARCH model estimation & parameter extraction | `Result/04_high_volatility_regime_probabilities/Tables/04_msgarch_monthly_regime_parameters.csv`; `Figure/04_fig_4.1_msgarch_filtered_smoothed_probabilities.png` |
| `04_ms_monthly_regime_persistence.txt` | Regime transition matrix heatmap, duration distribution, and classification matrix | `Result/04_high_volatility_regime_probabilities/Tables/04_monthly_filtered_smoothed_probabilities.csv`, `04_monthly_regime_classification_matrix.csv`, `04_msgarch_regime_durations_.csv`; `Figure/04_fig_4.2_regime_transition_heatmap_duration.png` |
| `04_regime_timeline_classification.txt` | Crisis episode mapping across 6 real-world macroeconomic triggers | `Result/04_high_volatility_regime_probabilities/Tables/04_high_volatility_crisis_episodes_timeline.csv`; `Figure/04_fig_4.3_high_volatility_crisis_episodes_timeline.png` |
| `04_policy_shift_regime_dynamics.txt` | Time-Varying Transition Probability (TVTP) Logit regression | `Result/04_high_volatility_regime_probabilities/Tables/04_tvtp_logit_driver_probabilities.csv`; `Figure/04_fig_4.4_tvtp_logit_diagnostics_policy_impact.png` |

---

## Data

The raw financial data utilized in this study are extracted from the **Bloomberg Terminal** and cover the sample period from **November 1, 2016 to December 29, 2023** ($N = 1,736$ daily observations across $N_m = 86$ calendar months). Raw proprietary data files are not redistributed in this repository in compliance with commercial data licensing terms. Detailed variable definitions, source links, unit conventions, and expected file structures are fully documented in `Data/README.md`.

### Data Dictionary & Series Specifications

| Column / Series Name | Variable Description & Frequency | Bloomberg Ticker / Source |
| :--- | :--- | :--- |
| `usd inr daily` | USD/INR Spot Exchange Rate: Daily closing exchange rate of the Indian Rupee per USD. Used for daily log returns $R_t = \ln(P_t/P_{t-1}) \times 100$ and EGARCH modeling. (Daily) | `USD/INR Currency - PR_LAST` (Bloomberg Terminal) |
| `usd inr monthly` | USD/INR Spot Exchange Rate: Monthly closing rate, used to construct monthly realized volatility $\sigma_m$. (Monthly) | `USD/INR Currency - PR_LAST` (Bloomberg Terminal) |
| `CBOE VIX INDEX` | CBOE Volatility Index (Global VIX): Benchmark 30-day global financial market volatility index. Used as exogenous risk proxy in TVTP logit regressions. (Monthly) | `VIX Index - PR_LAST` (Bloomberg Terminal) |
| `US 10 yrs treasury yield monthly` | US 10-Year Treasury Yield: Yield on benchmark 10-year US sovereign government bonds. Proxy for US monetary tightening and interest rate differentials. (Monthly) | `USGG10YR Index - PR_LAST` (Bloomberg Terminal) |
| `NET FII FLOWS` | Net Foreign Institutional Investor Flows: Total net monthly capital inflows/outflows by foreign institutional investors in domestic Indian equity and debt markets. (Monthly) | `FIDMETIS Index - PR_LAST` (Bloomberg Terminal) |
| `Crude Oil Volatility` | Brent Crude Oil Volatility: International crude oil price volatility index, proxy for external commodity terms-of-trade shocks. (Monthly) | Bloomberg Terminal |

### Stationarity & Unit Root Diagnostics

Prior to econometric estimation, all time series were tested for stationarity. As summarized in the dissertation diagnostics, both daily returns ($R_t$) and monthly realized volatility ($\sigma_m$) are stationary at the 1% significance level, confirming integrated order zero $I(0)$ properties:

| Time Series | ADF Statistic | ADF $p$-value | KPSS Statistic | KPSS $p$-value | Stationarity Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Daily Log Returns ($R_t$) | -42.959 | 0.0000 | 0.068 | 0.1000 | Stationary ($I(0)$) |
| Monthly Realized Volatility ($\sigma_m$) | -5.021 | 0.0000 | 0.429 | 0.0647 | Stationary ($I(0)$) |

---

## Getting Started

### Requirements

* **Python**: Version 3.10 or newer.
* **Core Econometric & Data Science Libraries**: Specified in [`requirements.txt`](requirements.txt) (`numpy`, `pandas`, `scipy`, `statsmodels`, `arch`, `openpyxl`, `xlrd`, `matplotlib`, `seaborn`, `jupyter`).

### Installation & Environment Setup

1. Download or clone this repository to your local directory:

   ```bash
   cd Central-Bank-Intervention-and-Exchange-Rate-Volatility-in-India
   ```

2. Install the required Python packages:

   ```bash
   pip install -r requirements.txt
   ```

### Reproducing Analysis Steps

Place downloaded raw Bloomberg data files into `Data/` as instructed in `Data/README.md`. Code modules can be executed individually by navigating to the respective folder under `Code/`:

```bash
# Step 1: Execute Chow policy break tests and stationarity diagnostics
python Code/01_rbi_futures_restriction_structural_break/01_chow_policy_break_test.txt

# Step 2: Estimate baseline and subsample EGARCH models
python Code/02_volatility_persistence_asymmetry/01_baseline_egarch_model.txt

# Step 3: Run Jordà Local Projections for spot intervention effectiveness
python Code/03_spot_intervention_effectiveness/03_lp_baseline_irf.txt

# Step 4: Fit MS-GARCH and TVTP logit regime-switching models
python Code/04_high_volatility_regime_probabilities/04_ms_garch_daily_estimation.txt
```

---

## Methodological Rigor & Reproducibility

* **HAC Errors**: Newey-West Heteroskedasticity and Autocorrelation Consistent (HAC) standard errors are used across linear regression models.

* **Student's $t$ Errors**: EGARCH specifications utilize heavy-tailed Student's $t$ innovations to account for conditional leptokurtosis ($v = 6.12, p < 0.001$).

* **Local Projection Controls**: Jordà Local Projections control for lagged volatility, US 10-year treasury yields, Global VIX, and net FII flows across dynamic horizons $h \in [1, 12]$.

* **Regime Probability Classification**: MS-GARCH state probabilities are estimated via expectation-maximization (EM), classifying 81.4% of sample months into distinct Low ($\mu_1 = 0.243$) or High ($\mu_2 = 0.429$) volatility states with high confidence.

---

## Project Maintainers & Academic Supervision

* **Author & Maintainer**: **Vatsala Srivastava**, M.Sc. Economics (2025–2027), Roll No: ME25005, School of Economics, XIM University, Bhubaneswar. GitHub: `Vatsala-Sri09`.

* **Academic Supervisor**: **Prof. Golaka C. Nath**, Dean, School of Economics, XIM University, Bhubaneswar.

---

## Citation

If you reference this repository, empirical methodology, or dissertation results, please cite using [`CITATION.md`](CITATION.md) or the BibTeX entry below:

```text
Srivastava, V. (2026). Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016–2023). M.Sc. Economics Dissertation, School of Economics, XIM University, Bhubaneswar. Supervised by Prof. Golaka C. Nath. GitHub Repository: Central-Bank-Intervention-and-Exchange-Rate-Volatility-in-India.
```

---

## License

This project is dual-licensed under open research standards:

* **Python Source Code (`Code/`)**: Released under the **[MIT License](LICENSE)**.

* **Empirical Results, Figures & Data Tables (`Result/`)**: Licensed under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE)**.

* **Master's Dissertation Manuscript (`Paper/`)**: © Vatsala Srivastava (author), prepared under the academic supervision of Prof. Golaka C. Nath; licensed under **[CC BY 4.0](LICENSE)**.

See the complete legal notice in the [`LICENSE`](LICENSE) file.
