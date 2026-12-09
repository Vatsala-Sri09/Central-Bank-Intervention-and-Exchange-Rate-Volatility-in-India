# Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India

**A Regime-Switching Analysis of USD/INR (2016–2023)**

Replication package for the M.Sc. Economics dissertation analysing whether the Reserve Bank of India's (RBI) March 2018 restriction on proprietary bank trading in currency futures changed USD/INR volatility, whether volatility persistence and leverage effects shifted across policy periods, whether direct RBI spot interventions reduced volatility, and whether global shocks or domestic policy govern transitions between calm and turbulent regimes (November 2016 to December 2023).

---

## 📌 Executive Summary & Main Findings

Using 1,736 daily observations across 86 calendar months (1 November 2016 to 29 December 2023), this project evaluates four research questions:

1. **No policy-induced structural break (RQ1).** The March 2018 restriction did not produce a statistically significant structural break in USD/INR volatility ($F = 0.808,\ p = 0.4491$).
2. **Stable persistence and symmetric shocks (RQ2).** Volatility responds symmetrically to shocks ($\gamma = 0.010,\ p = 0.611$) and is extremely persistent ($\beta = 0.973,\ p < 0.001$). A Likelihood Ratio test confirms parameter constancy across pre- and post-restriction subsamples ($LR = 11.192,\ p = 0.0826$).
3. **Ineffective direct spot interventions (RQ3).** Jordà Local Projection impulse responses show no statistically significant or lasting effect of RBI spot interventions on volatility at any horizon from 1 to 12 months (all $p > 0.16$).
4. **Exogenous regime drivers (RQ4).** A two-regime Markov-Switching GARCH model identifies a persistent **low-volatility regime** ($\mu_1 = 0.243$, expected duration 8.99 months, 69.7% of the sample) and an episodic **high-volatility regime** ($\mu_2 = 0.429$, expected duration 3.80 months, 30.3% of the sample, spanning 6 crisis episodes). Time-Varying Transition Probability (TVTP) logit regressions show that regime switching is significantly linked to global risk appetite (**VIX**, $p = 0.0162$) and **crude oil volatility** ($p = 0.0510$), while the 2018 policy dummy is not significant ($p = 0.2045$).

> **Core policy implication:** Domestic currency futures restrictions and central bank spot interventions do not appear to alter the underlying volatility regime of the rupee, which is predominantly governed by global macroeconomic shocks.

---

## 📁 Repository Structure

```
.
├── code/
│   ├── stage1_data_construction.py              # Step 1: Raw Excel import -> daily returns & monthly realised volatility
│   ├── stage11_stationarity_tests.py            # Step 1.1: ADF and KPSS tests on returns and volatility
│   ├── stage12_chow_test.py                     # Step 1.2: Chow test for a structural break at March 2018
│   ├── stage13_search_for_unknown_breaks.py     # Step 1.3: Dynamic programming & BIC search for unknown breaks
│   ├── stage21_baseline_egarch.py               # Step 2.1: Full-sample EGARCH(1,1) with Student-t innovations
│   ├── stage22_subsample_estimation.py          # Step 2.2: Subsample EGARCH (pre vs post March 2018)
│   ├── stage23_parameter_tests.py               # Step 2.3: Asymmetry (gamma = 0) and persistence (beta = 1) tests
│   ├── stage24_likelihood_ratio_test.py         # Step 2.4: Likelihood Ratio test for joint parameter stability
│   ├── stage31_local_projection_dataset.py      # Step 3.1: Macro dataset and h = 1..12 month leads
│   ├── stage32_local_projection_regressions.py  # Step 3.2: Jordà Local Projection IRFs (1 to 12 months)
│   ├── stage33_lp_baseline.py                   # Step 3.3: Baseline local projection regression
│   ├── stage34_lp_subsample.py                  # Step 3.4: Subsample local projection comparison & difference tests
│   ├── stage41_daily_ms_garch.py                # Step 4.1: Daily 2-regime MS-GARCH filter estimation
│   ├── stage42_regime_persistence.py            # Step 4.2: Monthly 2-regime model, transition matrix, expected duration
│   ├── stage43_regime_timeline.py               # Step 4.3: High-volatility episode classification & crisis timeline
│   └── stage44_policy_shift.py                  # Step 4.4: Policy-dependent TVTP Markov-switching logit
├── data/
│   ├── README.md                                # Series, Bloomberg tickers and expected file names
│   ├── raw/                                     # Raw input files (not distributed)
│   └── processed/                               # Derived datasets (daily_returns.csv, monthly_vol.csv, lp_dataset.csv, ...)
├── figures/                                     # Exported charts (Figures 1.1 to 4.4)
├── outputs/                                     # Statistical tables and CSV outputs from each stage
├── paper/                                       # The dissertation (dissertation.docx)
├── requirements.txt                             # Python package dependencies
├── CITATION.cff                                 # Citation metadata
├── LICENSE
└── README.md
```

---

## 📊 Which Code Produces Which Result

| Code file | Econometric method | Dissertation exhibit |
| :--- | :--- | :--- |
| `stage1_data_construction.py` | Data cleaning, log returns ($R_t$), monthly realised volatility ($\sigma_m$) | **Table 1.1 & Figure 1.1:** Descriptive statistics and time series plots |
| `stage11_stationarity_tests.py` | Augmented Dickey-Fuller (ADF) and KPSS tests | **Table 1.2 & Figure 1.2:** Unit root and stationarity diagnostics |
| `stage12_chow_test.py` | Chow policy break test ($F = 0.808,\ p = 0.4491$) | **Table 1.3 & Figure 1.3:** Chow break test regressions |
| `stage13_search_for_unknown_breaks.py` | Dynamic programming and BIC search for endogenous breaks | **Figure 1.4:** Endogenous variance break search |
| `stage21_baseline_egarch.py` | Full-sample EGARCH(1,1), Student's $t$ innovations | **Table 2.1 & Figure 2.1:** Baseline parameters and news impact curve |
| `stage22_subsample_estimation.py` | Subsample EGARCH(1,1), pre vs post March 2018 | **Table 2.2 & Figure 2.2:** Subsample parameter comparison |
| `stage23_parameter_tests.py` | Tests of asymmetry ($\gamma = 0$) and persistence ($\beta = 1$) | **Figure 2.3:** Point estimates and 95% confidence intervals |
| `stage24_likelihood_ratio_test.py` | Likelihood Ratio test of joint parameter stability ($LR = 11.192,\ p = 0.0826$) | **Table 2.3 & Figure 2.4:** Log-likelihood curves and stability test |
| `stage31_local_projection_dataset.py` | Merging macro controls, constructing $h = 1 \dots 12$ leads | **Table 3.1 & Figure 3.1:** Local projection data matrix and horizons |
| `stage32_local_projection_regressions.py` | Jordà (2005) local projections, Newey-West HAC errors | **Table 3.2 & Figures 3.2–3.4:** Impulse response functions (1–12 months) |
| `stage33_lp_baseline.py` | Baseline local projection regression | **Table 3.3:** Full-sample LP estimates |
| `stage34_lp_subsample.py` | Subsample LP comparison and horizon difference tests | **Table 3.4:** Subsample local projection comparison |
| `stage41_daily_ms_garch.py` | Daily 2-regime Markov-switching GARCH(1,1) | **Table 4.1 & Figure 4.1:** Filtered state probabilities |
| `stage42_regime_persistence.py` | Monthly 2-regime model, transition matrix ($P$), expected duration ($d_i$) | **Table 4.2 & Figure 4.2:** Transition heatmap and duration distributions |
| `stage43_regime_timeline.py` | Episode classification and event mapping (6 episodes) | **Table 4.3 & Figure 4.3:** High-volatility crisis timeline |
| `stage44_policy_shift.py` | Policy-dependent TVTP logit regressions | **Table 4.4 & Figure 4.4:** TVTP coefficients and macro control effects |

---

## 📈 Identified High-Volatility Episodes (2016–2023)

The two-regime model isolates 6 high-volatility episodes ($\hat{P}(S_t = \text{High}) > 0.5$):

| Episode | Period | Duration | Avg $P(\text{High})$ | Peak volatility | Major trigger |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | May 2018 – May 2019 | 13 months | 0.910 | 0.655 | Emerging market sell-off, crude oil surge, US Fed rate hikes |
| **2** | Aug 2019 – Sep 2019 | 2 months | 0.999 | 0.531 | Escalating US-China trade war, domestic corporate tax cuts |
| **3** | Mar 2020 – Apr 2020 | 2 months | 1.000 | 0.625 | COVID-19 pandemic onset and market crash |
| **4** | Feb 2021 – Apr 2021 | 3 months | 0.811 | 0.515 | India's second COVID-19 wave, US Treasury yield spike |
| **5** | Feb 2022 – Mar 2022 | 2 months | 0.843 | 0.465 | Russia-Ukraine war, global energy price shock |
| **6** | Sep 2022 – Nov 2022 | 3 months | 0.649 | 0.421 | Aggressive US Federal Reserve tightening (75 bps hikes) |

---

## 🗄️ Data

**The raw data are not included in this repository.** The USD/INR, VIX and Brent crude series were obtained from the Bloomberg Terminal, and Bloomberg's terms do not allow redistribution. Anyone with Bloomberg access can download the same series. `data/README.md` lists every series with its ticker, unit and the exact file names the code expects.

* **USD/INR spot exchange rate:** daily closing rates from Bloomberg (`PX_LAST`).
* **Global and domestic risk proxies:** CBOE Volatility Index (VIX), Brent crude oil futures prices, net Foreign Institutional Investor (FII) flows, and the 91-day T-bill vs US 10-year Treasury yield differential (`macro_data1.xls`).
* **Intervention and policy indicators:** RBI direct spot market intervention series and the March 2018 currency futures restriction dummy ($PD_{2018}$).

Expected raw files: `usd_inr_daily.xlsx` and `macro_data1.xls`, placed in `data/raw/`.

---

## ⚙️ Getting Started

### Requirements

* Python 3.10 or newer
* The packages in `requirements.txt`: `numpy`, `pandas`, `scipy`, `statsmodels`, `arch`, `matplotlib`, `seaborn`, `openpyxl`, `jupyter`

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Vatsala-Sri09/usd-inr-volatility-regime-switching.git
   cd usd-inr-volatility-regime-switching
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add the raw data**

   Place `usd_inr_daily.xlsx` and `macro_data1.xls` in `data/raw/`.

4. **Run the pipeline**

   The stages build on each other, so run them in numerical order:
   ```bash
   python code/stage1_data_construction.py
   python code/stage11_stationarity_tests.py
   python code/stage12_chow_test.py
   python code/stage13_search_for_unknown_breaks.py
   python code/stage21_baseline_egarch.py
   python code/stage22_subsample_estimation.py
   python code/stage23_parameter_tests.py
   python code/stage24_likelihood_ratio_test.py
   python code/stage31_local_projection_dataset.py
   python code/stage32_local_projection_regressions.py
   python code/stage33_lp_baseline.py
   python code/stage34_lp_subsample.py
   python code/stage41_daily_ms_garch.py
   python code/stage42_regime_persistence.py
   python code/stage43_regime_timeline.py
   python code/stage44_policy_shift.py
   ```

All generated tables are written to `outputs/` and figures to `figures/`, so you can inspect every result without the raw data.

---

## 🆘 Where to Get Help

Open an [issue](https://github.com/Vatsala-Sri09/usd-inr-volatility-regime-switching/issues) on this repository. Please include the stage (file) name, the command you ran, the error message, and your Python and package versions (`pip freeze`).

---

## 👤 Author & Supervision

* **Author:** Vatsala Srivastava, M.Sc. Economics (2025–2027), School of Economics, XIM University, Bhubaneswar, India
* **Supervisor:** Prof. Golaka C. Nath, Dean, School of Economics, XIM University, Bhubaneswar, India

---

## 📄 Citation

If you use this code or methodology, please cite it as:

```bibtex
@mastersthesis{srivastava2026exchangerate,
  author  = {Srivastava, Vatsala},
  title   = {Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016--2023)},
  school  = {School of Economics, XIM University},
  year    = {2026},
  type    = {M.Sc. Economics Dissertation},
  address = {Bhubaneswar, India},
  note    = {Supervised by Prof. Golaka C. Nath. https://github.com/Vatsala-Sri09/usd-inr-volatility-regime-switching}
}
```

---

## 📜 License

* **Code (`code/`):** [MIT License](LICENSE)
* **Dissertation and outputs (`paper/`, `outputs/`, `figures/`):** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
* **Data:** not distributed. The underlying series remain subject to Bloomberg's terms.


📜 License

Code (code/): MIT License
Dissertation Document & Outputs (paper/, outputs/, figures/): Creative Commons Attribution 4.0 International (CC BY 4.0)
thumb_upGood content thumb_downBad content 
