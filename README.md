# Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016–2023)

Replication package for the M.Sc. Economics dissertation on USD/INR volatility. The project asks four questions for November 2016 to December 2023:

1. Did the Reserve Bank of India's (RBI) March 2018 restriction on proprietary bank trading in currency futures cause a structural break in USD/INR volatility?
2. Did GARCH volatility persistence and leverage effects shift across policy regimes?
3. Did direct RBI spot market interventions reduce exchange rate volatility across dynamic horizons?
4. Do global macro shocks or domestic policy restrictions govern transitions between calm and turbulent volatility regimes?

---

## 📌 Main Findings

The analysis uses **1,736 daily observations** across **86 calendar months** (1 Nov 2016 – 29 Dec 2023).

| # | Research Question | Result |
| :-: | :--- | :--- |
| **RQ1** | Structural break at March 2018 policy? | **No.** Chow test: $F = 0.808$, $p = 0.4491$. |
| **RQ2** | Did persistence or asymmetry change? | **No.** Shocks are symmetric ($\gamma = 0.010$, $p = 0.611$) and volatility is highly persistent ($\beta = 0.973$, $p < 0.001$). The LR test confirms parameter constancy across sub-samples ($LR = 11.192$, $p = 0.0826$). |
| **RQ3** | Do RBI spot interventions reduce volatility? | **No.** Jordà Local Projections show no significant or lasting effect over 1–12 months (all $p > 0.16$). |
| **RQ4** | What drives regime switching? | **Global factors.** A 2-regime MS-GARCH model finds a Calm regime ($\mu_1 = 0.243$, 8.99 months expected duration, 69.7% of sample) and a Turbulent regime ($\mu_2 = 0.429$, 3.80 months, 30.3% of sample). In the TVTP logit, **Global VIX** ($p = 0.0162$) and **crude oil volatility** ($p = 0.0510$) drive switching. The policy dummy is insignificant ($p = 0.2045$). |

> **Policy implication:** Domestic currency futures restrictions and central bank spot interventions do not change the underlying volatility regime of the rupee. It remains governed mainly by global macroeconomic shocks and international financial spillovers.

---

## 📈 High-Volatility Episodes Identified

Episodes are months where $\hat{P}(S_t = \text{High}) > 0.5$.

| Episode | Period | Duration | Avg $P(\text{High})$ | Peak Vol. | Trigger |
| :-: | :-: | :-: | :-: | :-: | :-- |
| 1 | May 2018 – May 2019 | 13 mos | 0.910 | 0.655 | EM currency sell-off, crude oil surge, US Fed hikes |
| 2 | Aug 2019 – Sep 2019 | 2 mos | 0.999 | 0.531 | US-China trade war, domestic corporate tax cuts |
| 3 | Mar 2020 – Apr 2020 | 2 mos | 1.000 | 0.625 | COVID-19 onset and market crash |
| 4 | Feb 2021 – Apr 2021 | 3 mos | 0.811 | 0.515 | India's second COVID wave, US Treasury yield spike |
| 5 | Feb 2022 – Mar 2022 | 2 mos | 0.843 | 0.465 | Russia-Ukraine war, energy price shock |
| 6 | Sep 2022 – Nov 2022 | 3 mos | 0.649 | 0.421 | Aggressive 75 bps US Fed tightening |

---

## 📁 Repository Structure

```
.
├── code/                 # Analysis scripts (stages 1 to 4)
├── data/
│   ├── README.md         # Series descriptions, Bloomberg tickers, file formats
│   ├── raw/              # Raw inputs (not redistributed)
│   └── processed/        # Derived datasets (daily_returns.csv, monthly_vol.csv, lp_dataset.csv, ...)
├── figures/              # Exported charts (Figures 1.1 to 4.4)
├── outputs/              # Statistical tables and CSV outputs from each stage
├── paper/                # Dissertation document (Vatsala Srivastava_ME25005.docx)
├── requirements.txt
├── CITATION.cff
├── LICENSE
└── README.md
```

---

## 📊 Code-to-Dissertation Map

| Script | Method | Dissertation Exhibit |
| :--- | :--- | :--- |
| `stage1_data_construction.py` | Data cleaning, log returns, monthly realized volatility | Table 1.1, Figure 1.1 |
| `stage11_stationarity_tests.py` | ADF and KPSS tests | Table 1.2, Figure 1.2 |
| `stage12_Chow_test.py` | Chow test at March 2018 | Table 1.3, Figure 1.3 |
| `stage13_search_for_unknown_breaks.py` | Dynamic programming and BIC search for unknown breaks | Figure 1.4 |
| `stage21_baseline_EGARCH(1,1).py` | Full-sample EGARCH(1,1), Student-$t$ errors | Table 2.1, Figure 2.1 |
| `stage22_subsample_estimation.py` | Pre- vs post-March 2018 EGARCH | Table 2.2, Figure 2.2 |
| `stage23_Parameter_tests.py` | Tests of $\gamma = 0$ and $\beta = 1$ | Figure 2.3 |
| `stage24_Likelihood_Ratio_test.py` | LR test for joint parameter stability | Table 2.3, Figure 2.4 |
| `stage31_local_projection_dataset.py` | Macro dataset and $h = 1 \dots 12$ leads | Table 3.1, Figure 3.1 |
| `stage32_Local_projection_regressions.py` | Jordà (2005) LPs with Newey-West HAC errors | Table 3.2, Figures 3.2–3.4 |
| `stage33_lp_baseline.py` | Baseline LP regression | Table 3.3 |
| `stage34_lp_subsample.py` | Subsample LP comparison and difference tests | Table 3.4 |
| `stage41_lp_subsample.py` | Daily 2-regime MS-GARCH(1,1) | Table 4.1, Figure 4.1 |
| `stage42_regime_persistence.py` | Monthly 2-regime MS model, transition matrix, durations | Table 4.2, Figure 4.2 |
| `stage43_regime_timeline.py` | Crisis episode classification | Table 4.3, Figure 4.3 |
| `stage44_policy_shift.py` | Policy-dependent TVTP logit | Table 4.4, Figure 4.4 |

---

## 🗄️ Data Availability

* **USD/INR spot rates:** Daily closing rates from the Bloomberg Terminal (`PX_LAST`).
* **Risk and macro proxies** (`macro_data1.xls`): CBOE VIX, Brent crude futures, net FII flows, and the 91-day T-bill vs. US 10-year Treasury yield differential.
* **Policy indicators:** RBI spot intervention dummy and the March 2018 currency futures restriction dummy ($PD_{2018}$).

> **Note:** Raw files (`usd_inr_daily.xlsx`, `macro_data1.xls`) are not redistributed because of third-party licensing. See `data/README.md` for required formats and variable names.

---

## ⚙️ Replication

**Requirements:** Python 3.10+ and the packages in `requirements.txt` (`numpy`, `pandas`, `scipy`, `statsmodels`, `arch`, `matplotlib`, `seaborn`, `openpyxl`, `jupyter`).

```bash
# 1. Clone
git clone https://github.com/<your-username>/Exchange-Rate-Volatility-Central-Bank-Intervention-India.git
cd Exchange-Rate-Volatility-Central-Bank-Intervention-India

# 2. Install dependencies
pip install -r requirements.txt

# 3. Place usd_inr_daily.xlsx and macro_data1.xls in data/raw/

# 4. Run the pipeline in order
python code/stage1_data_construction.py
python code/stage11_stationarity_tests.py
python code/stage12_Chow_test.py
python code/stage13_search_for_unknown_breaks.py
python "code/stage21_baseline_EGARCH(1,1).py"   # quotes needed because of parentheses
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

## 👤 Author & Supervision

* **Author:** Vatsala Srivastava, M.Sc. Economics (2025–2027), Roll No. ME25005, School of Economics, XIM University, Bhubaneswar, India
* **Supervisor:** Prof. Golaka C. Nath, Dean, School of Economics, XIM University

---

## 📄 Citation

```bibtex
@mastersthesis{srivastava2025exchangerate,
  author  = {Srivastava, Vatsala},
  title   = {Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016--2023)},
  school  = {School of Economics, XIM University},
  year    = {2025},
  type    = {M.Sc. Economics Dissertation},
  address = {Bhubaneswar, India},
  note    = {Supervised by Prof. Golaka C. Nath}
}
```

---

## 📜 License

* **Code (`code/`):** [MIT License](LICENSE)
* **Dissertation and outputs (`paper/`, `outputs/`, `figures/`):** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
