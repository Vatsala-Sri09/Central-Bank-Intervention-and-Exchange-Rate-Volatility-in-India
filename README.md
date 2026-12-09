Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016–2023)
Replication package for the M.Sc. Economics dissertation analyzing whether the Reserve Bank of India's (RBI) March 2018 regulatory restriction on proprietary bank trading in currency futures induced a structural break in USD/INR volatility, whether GARCH volatility persistence and leverage effects shifted across policy regimes, whether direct RBI spot market interventions effectively reduced exchange rate volatility across dynamic horizons, and whether global macro shocks or domestic policy restrictions govern transitions between calm and turbulent volatility regimes over November 2016 to December 2023.

📌 Executive Summary & Main Findings
Using 1,736 daily observations ($N = 1,736$) across 86 calendar months ($N_m = 86$) from November 1, 2016 to December 29, 2023, this project evaluates four core research questions:

No Policy-Induced Structural Break (RQ1): The March 2018 RBI regulatory restriction on bank proprietary trading in currency futures failed to induce a statistically significant structural break in USD/INR exchange rate volatility ($F = 0.808, p = 0.4491$).
Constancy of Volatility Persistence and Symmetry (RQ2): USD/INR volatility exhibits strictly symmetric shock responses ($\gamma = 0.010, p = 0.611$) and extreme volatility persistence ($eta = 0.973, p < 0.001$). A Likelihood Ratio (LR) test confirms parameter constancy across pre- and post-restriction sub-samples ($LR = 11.192, p = 0.0826$).
Ineffectiveness of Direct Spot Interventions (RQ3): Jordà Local Projection (LP) impulse responses demonstrate that RBI direct spot market interventions exert no statistically significant or lasting stabilizing impact on exchange rate volatility across 1- to 12-month horizons (all $p > 0.16$).
Exogenous Regime Drivers (RQ4): A two-regime Markov-Switching GARCH (MS-GARCH) model identifies a persistent Low-Volatility (Calm) regime ($\mu_1 = 0.243$, expected duration 8.99 months, 69.7% sample share) and an episodic High-Volatility (Turbulent) regime ($\mu_2 = 0.429$, expected duration 3.80 months, 30.3% sample share across 6 distinct real-world crisis episodes). Time-Varying Transition Probability (TVTP) logit regressions confirm that regime switching is driven significantly by global risk appetite (Global VIX, $p = 0.0162$) and crude oil volatility ($p = 0.0510$), whereas the domestic policy restriction dummy is statistically insignificant ($p = 0.2045$).


Core Policy Implication: Domestic currency futures trading restrictions and central bank spot market interventions do not alter the underlying volatility regime of the Indian Rupee, which remains predominantly governed by global macroeconomic shocks and international financial spillovers.


📁 Repository Structure
.
├── code/
│   ├── stage1_data_construction.py              # Step 1: Raw Bloomberg Excel import -> daily returns & monthly realized vol
│   ├── stage11_stationarity_tests.py            # Step 1.1: ADF and KPSS stationarity tests on returns and volatility
│   ├── stage12_Chow_test.py                     # Step 1.2: Chow test for structural break at policy date (March 2018)
│   ├── stage13_search_for_unknown_breaks.py    # Step 1.3: Dynamic programming & BIC search for unknown structural breaks
│   ├── stage21_baseline_EGARCH(1,1).py          # Step 2.1: Full-sample EGARCH(1,1) with Student-t error innovations
│   ├── stage22_subsample_estimation.py         # Step 2.2: Subsample EGARCH estimation (Pre- vs. Post-March 2018)
│   ├── stage23_Parameter_tests.py               # Step 2.3: Asymmetry (gamma=0) and persistence (beta=1) hypothesis tests
│   ├── stage24_Likelihood_Ratio_test.py         # Step 2.4: Likelihood Ratio (LR) test for joint parameter stability
│   ├── stage31_local_projection_dataset.py      # Step 3.1: Macro dataset construction & creation of h=1..12 month leads
│   ├── stage32_Local_projection_regressions.py  # Step 3.2: Jordà Local Projections IRF estimation (1 to 12 months)
│   ├── stage33_lp_baseline.py                   # Step 3.3: Baseline local projection regression model
│   ├── stage34_lp_subsample.py                  # Step 3.4: Subsample local projection comparison & difference tests
│   ├── stage41_lp_subsample.py                  # Step 4.1: Daily 2-regime MS-GARCH filter estimation
│   ├── stage42_regime_persistence.py           # Step 4.2: Monthly 2-regime MS model, transition matrix & expected duration
│   ├── stage43_regime_timeline.py              # Step 4.3: High-volatility episode classification & crisis timeline
│   └── stage44_policy_shift.py                  # Step 4.4: Policy-dependent TVTP Markov switching logit model
├── data/
│   ├── README.md                                # Description of series, Bloomberg tickers, and file expectations
│   ├── raw/                                     # Raw input data files (usd_inr_daily.xlsx, macro_data1.xls, etc.)
│   └── processed/                               # Derived datasets (daily_returns.csv, monthly_vol.csv, lp_dataset.csv, etc.)
├── figures/                                     # Visual exhibits organized by Research Question
│   ├── rq1/                                     # Research Question 1: Structural Break Figures
│   │   ├── figure 1.1 overview.png              # Figure 1.1: USD/INR Daily Log Returns & Realized Volatility Overview
│   │   ├── figure 1.2 stationarity.png          # Figure 1.2: Unit Root & Stationarity Diagnostics (ACF/PACF)
│   │   ├── figure 1.3 chow.png                  # Figure 1.3: Chow Structural Break Test Regressions
│   │   └── figure 1.4 regimes.png               # Figure 1.4: Endogenous Structural Break Search & Regimes
│   ├── rq2/                                     # Research Question 2: EGARCH & Stability Figures
│   │   ├── figure 2.1 egarch.png                # Figure 2.1: Baseline EGARCH Conditional Volatility & News Impact Curve
│   │   ├── figure 2.2 subsamples.png            # Figure 2.2: Subsample EGARCH Parameter Comparison
│   │   ├── figure 2.3.png                       # Figure 2.3: Asymmetry & Persistence 95% Confidence Intervals
│   │   └── figure 2.4 lr_parameter_stability.png # Figure 2.4: Likelihood Ratio Stability Test Diagnostics
│   ├── rq3/                                     # Research Question 3: Local Projection IRF Figures
│   │   ├── figure 3.1 lp_framing.png            # Figure 3.1: Local Projection Macro Data Matrix & Framing
│   │   ├── figure 3.2 lp_irf.png                # Figure 3.2: Jordà Local Projection Impulse Response Functions (1-12 Mos)
│   │   ├── figure 3.3.png                       # Figure 3.3: Baseline Local Projection Impulse Responses
│   │   └── figure 3.4.png                       # Figure 3.4: Subsample LP Impulse Response Functions Comparison
│   └── rq4/                                     # Research Question 4: Markov-Switching & TVTP Figures
│       ├── figure 4_1.png                       # Figure 4.1: Daily 2-Regime MS-GARCH Filtered State Probabilities
│       ├── figure 4_2.png                       # Figure 4.2: Monthly Transition Matrix Heatmap & Regime Durations
│       ├── figure 4_3.png                       # Figure 4.3: High-Volatility Crisis Episode Timeline (2016-2023)
│       └── figure 4_4.png                       # Figure 4.4: Policy-Dependent TVTP Logit Driver Effects
├── outputs/                                     # Generated statistical tables and CSV outputs from each stage
├── paper/                                       # Master dissertation document (Vatsala Srivastava_ME25005.docx)
├── requirements.txt                             # Python package dependencies
├── CITATION.cff                                 # Repository citation metadata
├── LICENSE                                      # Project licensing specifications
└── README.md                                    # Master repository documentation


📊 Mapping: Code Files, Research Questions, and Figure Exhibits
Code FileResearch QuestionEconometric MethodDissertation Figure Exhibitstage1_data construction.pyRQ1Log returns ($R_t$) & monthly realized volatility ($\sigma_m$)figures/rq1/figure 1.1 overview.pngstage11_stationarity tests.pyRQ1ADF & KPSS stationarity testsfigures/rq1/figure 1.2 stationarity.pngstage12_Chow test.pyRQ1Chow Linear Break Test ($F = 0.808, p = 0.4491$)figures/rq1/figure 1.3 chow.pngstage13_search for unknown breaks.pyRQ1Dynamic Programming & BIC Break Searchfigures/rq1/figure 1.4 regimes.pngstage21_baseline EGARCH(1,1).pyRQ2Full-Sample EGARCH(1,1) Student's $t$ Modelfigures/rq2/figure 2.1 egarch.pngstage22_subsample estimation.pyRQ2Subsample EGARCH (Pre vs Post March 2018)figures/rq2/figure 2.2 subsamples.pngstage23_Parameter tests.pyRQ2Asymmetry ($\gamma = 0$) & Persistence ($eta = 1$) Testsfigures/rq2/figure 2.3.pngstage24_Likelihood Ratio test.pyRQ2Joint LR Stability Test ($LR = 11.192, p = 0.0826$)figures/rq2/figure 2.4 lr_parameter_stability.pngstage31_local-projection dataset.pyRQ3Macro Control Matrix & Forecast Leads ($h=1\dots12$)figures/rq3/figure 3.1 lp_framing.pngstage32_Local-projection regressions.pyRQ3Jordà Local Projections with Newey-West HAC Errorsfigures/rq3/figure 3.2 lp_irf.pngstage33_lp_baseline.pyRQ3Baseline Local Projection Regression Modelfigures/rq3/figure 3.3.pngstage34_lp_subsample.pyRQ3Subsample LP IRF Comparison & Difference Testsfigures/rq3/figure 3.4.pngstage41_lp_subsample.pyRQ4Daily 2-Regime MS-GARCH(1,1) State Filterfigures/rq4/figure 4_1.pngstage42_regime_persistence.pyRQ4Monthly MS Model, Transition Matrix ($P$) & Durationsfigures/rq4/figure 4_2.pngstage43_regime_timeline.pyRQ4Crisis Episode Classification & Event Mappingfigures/rq4/figure 4_3.pngstage44_policy_shift.pyRQ4Policy-Dependent TVTP Logit Regressionfigures/rq4/figure 4_4.png

🖼️ Research Question Exhibits & Image Previews
🔍 Research Question 1: Policy-Induced Structural Break Diagnostics
Evaluates whether the Reserve Bank of India's March 2018 regulatory restriction on proprietary bank trading in currency futures induced a structural break in exchange rate volatility.
Stage 1: Data Construction & Overview
--Image of: --Figure 1.1 Overview
Stage 1.1: Stationarity & Unit Root Diagnostics
--Image of: --Figure 1.2 Stationarity Diagnostics
Stage 1.2: Chow Structural Break Test
--Image of: --Figure 1.3 Chow Test Regressions
Stage 1.3: Search for Unknown Structural Breaks
--Image of: --Figure 1.4 Unknown Break Search

📈 Research Question 2: Volatility Persistence, Asymmetry, and Stability
Tests for GARCH volatility persistence ($eta$), leverage asymmetry ($\gamma$), and joint Likelihood Ratio (LR) parameter stability across policy sub-periods.
Stage 2.1: Baseline EGARCH(1,1) Model & News Impact Curve
--Image of: --Figure 2.1 Baseline EGARCH Model
Stage 2.2: Subsample EGARCH Estimation
--Image of: --Figure 2.2 Subsample Parameter Comparison
Stage 2.3: Parameter Hypothesis Testing (Asymmetry & Persistence)
--Image of: --Figure 2.3 Parameter Tests and Confidence Intervals
Stage 2.4: Likelihood Ratio Parameter Stability Test
--Image of: --Figure 2.4 Likelihood Ratio Stability Test

🎯 Research Question 3: Dynamic Impulse Responses of Spot Interventions
Estimates Jordà (2005) Local Projection impulse response functions (IRFs) to analyze the dynamic impact of direct RBI spot market interventions across 1- to 12-month horizons.
Stage 3.1: Local Projection Dataset Assembly & Framing
--Image of: --Figure 3.1 Local Projection Framing
Stage 3.2: Jordà Local Projection Dynamic IRFs (1–12 Months)
--Image of: --Figure 3.2 Dynamic Impulse Response Functions
Stage 3.3: Baseline Local Projection Model Output
--Image of: --Figure 3.3 Baseline Local Projection IRF
Stage 3.4: Subsample Local Projection Comparison
--Image of: --Figure 3.4 Subsample LP Comparison

🔄 Research Question 4: Regime Switching, Crisis Episodes, and Policy Drivers
Applies a two-regime MS-GARCH model and Time-Varying Transition Probability (TVTP) logit regressions to isolate macroeconomic vs. policy drivers of high-volatility regimes.
Stage 4.1: Daily 2-Regime MS-GARCH State Filter
--Image of: --Figure 4.1 Daily Filtered High-Volatility Probabilities
Stage 4.2: Monthly Regime Transitions & Persistence Durations
--Image of: --Figure 4.2 Monthly Transition Matrix and Durations
Stage 4.3: High-Volatility Crisis Episodes Timeline (2016–2023)
--Image of: --Figure 4.3 High-Volatility Crisis Timeline
Stage 4.4: Policy-Dependent TVTP Logit Driver Regression
--Image of: --Figure 4.4 Policy-Dependent TVTP Logit Effects

📉 Identified High-Volatility Crisis Episodes (2016–2023)
The two-regime Markov-switching model isolates 6 distinct high-volatility episodes ($\hat{P}(S_t = 	ext{High}) > 0.5$):
EpisodePeriodDurationAvg $P(	ext{High})$Peak VolatilityMajor Real-World Economic Trigger1May 2018 – May 201913 mos0.9100.655Emerging market currency sell-off, crude oil surge & US Fed rate hikes2Aug 2019 – Sep 20192 mos0.9990.531Escalating US-China trade war & domestic corporate tax cuts3Mar 2020 – Apr 20202 mos1.0000.625Global COVID-19 pandemic onset & financial market crash4Feb 2021 – Apr 20213 mos0.8110.515India's second COVID-19 wave & US Treasury yield spike5Feb 2022 – Mar 20222 mos0.8430.465Russia-Ukraine war outbreak & global energy price shock6Sep 2022 – Nov 20223 mos0.6490.421Aggressive 75 bps US Federal Reserve monetary tightening cycle

🗄️ Data & Data Availability
All financial market data used in this dissertation were sourced directly from public databases and commercial terminals:

USD/INR Spot Exchange Rates: Daily closing rates extracted from the Bloomberg Terminal (PX_LAST).
Global & Domestic Risk Proxies: CBOE Volatility Index (Global VIX from FRED/Bloomberg), Brent Crude Oil futures price, Net Foreign Institutional Investor (FII) flows, and 91-day T-bill vs. US 10-Year Treasury Yield differentials (macro_data1.xls).
Intervention & Policy Indicators: RBI direct spot market intervention dummy and March 2018 Currency Futures Policy Restriction Dummy ($PD_{2018}$).


Note: Raw data files (usd_inr_daily.xlsx, macro_data1.xls) are not publicly redistributed in this repository due to third-party licensing constraints. Refer to data/README.md for exact file formats and variable naming requirements.


⚙️ Getting Started & Replication Instructions
Prerequisites

Python 3.10+
Required packages listed in requirements.txt: numpy, pandas, scipy, statsmodels, arch, matplotlib, seaborn, openpyxl, jupyter.

Installation & Setup


Clone the repository:
git clone https://github.com/<your-username>/Exchange-Rate-Volatility-Central-Bank-Intervention-India.git
cd Exchange-Rate-Volatility-Central-Bank-Intervention-India



Install dependencies:
pip install -r requirements.txt



Organize raw data & figures:

Place raw data files (usd_inr_daily.xlsx and macro_data1.xls) into data/raw/.
Place images inside figures/rq1/, figures/rq2/, figures/rq3/, and figures/rq4/.



Run the full analysis pipeline:
Execute the stages sequentially in numerical order:
python code/stage1_data_construction.py
python code/stage11_stationarity_tests.py
python code/stage12_Chow_test.py
python code/stage13_search_for_unknown_breaks.py
python code/stage21_baseline_EGARCH(1,1).py
python code/stage22_subsample_estimation.py
python code/stage23_Parameter_tests.py
python code/stage24_Likelihood_Ratio_test.py
python code/stage31_local_projection_dataset.py
python code/stage32_Local_projection_regressions.py
python code/stage41_lp_subsample.py
python code/stage42_regime_persistence.py
python code/stage43_regime_timeline.py
python code/stage44_policy_shift.py




👤 Author & Academic Supervision

Author: Vatsala Srivastava

Degree: M.Sc. Economics (Batch 2025–2027)
Roll No: ME25005
School of Economics, XIM University, Bhubaneswar, India


Academic Supervisor: Prof. Golaka C. Nath

Dean, School of Economics, XIM University, Bhubaneswar, India




📄 Citation
If you use this codebase or methodology in your academic research, please cite it as follows:
@mastersthesis{srivastava2025exchangerate,
  author       = {Srivastava, Vatsala},
  title        = {Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016--2023)},
  school       = {School of Economics, XIM University},
  year         = {2025},
  type         = {M.Sc. Economics Dissertation},
  address      = {Bhubaneswar, India},
  note         = {Supervised by Prof. Golaka C. Nath}
}


📜 License

Code (code/): MIT License
Dissertation Document & Outputs (paper/, outputs/, figures/): Creative Commons Attribution 4.0 International (CC BY 4.0)
