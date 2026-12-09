# Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India

**A Regime-Switching Analysis of USD/INR (2016-2023)**

Replication package for the dissertation analysing whether the Reserve Bank of India's March 2018 restriction on proprietary bank trading in currency futures, and its direct spot market interventions, changed the volatility of the USD/INR exchange rate, or whether global shocks matter more. Sample period: November 2016 to December 2023.

---

## What this project does

Between 2016 and 2023 the rupee depreciated from about 66.7 to 83.2 per US dollar, through emerging market sell-offs, US rate hikes, a pandemic and a war. In March 2018 the RBI barred banks from proprietary trading in exchange-traded currency futures. Using 1,736 daily observations (86 calendar months), this project asks whether that restriction and RBI spot interventions altered USD/INR volatility, and what actually drives the shift between calm and turbulent periods.

The code:

- **Builds the dataset** from daily USD/INR, CBOE VIX and Brent crude series, and computes daily log returns and monthly realised volatility.
- **Checks stationarity** of both series with ADF and KPSS tests.
- **Tests for a policy break** (RQ1) with a Chow test around March 2018.
- **Estimates EGARCH(1,1)** with Student's *t* innovations on the full sample and on pre/post-restriction subsamples, and tests parameter constancy with a likelihood ratio test (RQ2).
- **Traces intervention effects** (RQ3) with Jorda local projections over 1 to 12 month horizons.
- **Identifies volatility regimes** (RQ4) with a two-regime Markov-switching GARCH model, and tests what drives regime persistence with a time-varying transition probability (TVTP) logit.

## Main findings

- **No policy-induced structural break.** The March 2018 restriction did not produce a significant break in volatility (F = 0.808, p = 0.4491).
- **Stable persistence, symmetric shocks.** Volatility is extremely persistent (beta = 0.973, p < 0.001) with no significant leverage effect (gamma = 0.010, p = 0.611). Parameters are stable across subsamples (LR = 11.192, p = 0.0826).
- **Spot interventions show no significant effect.** Local projections find no significant or lasting impact on volatility at any horizon from 1 to 12 months (all p > 0.16).
- **Regimes are driven by global factors.** A persistent low-volatility regime (expected duration 8.99 months) alternates with an episodic high-volatility regime (3.80 months), covering six crisis episodes. Switching is significantly linked to global risk appetite (VIX, p = 0.0162) and crude oil volatility (p = 0.0510). The 2018 policy dummy is not significant (p = 0.2045).

See `paper/` for the full dissertation.

## Repository structure

> Adjust the folder and file names below to match your actual repository.

```
.
├── code/
│   ├── 00_utils/common.py              shared settings, data loading, helpers
│   ├── 01_data_construction/           raw files -> data/processed/final_dataset
│   ├── 02_descriptives_stationarity/   summary statistics, ADF, KPSS
│   ├── 03_chow_break_test/             RQ1
│   ├── 04_egarch/                      RQ2
│   ├── 05_local_projections/           RQ3
│   ├── 06_ms_garch_tvtp/               RQ4
│   └── run_all.py                      runs everything, start to finish
├── data/
│   ├── README.md                       data sources and the file names the code expects
│   ├── raw/                            put source files here (not distributed)
│   └── processed/                      built by step 01 (not distributed)
├── outputs/
│   └── <step>/                         tables and figures of each step
├── paper/                              the dissertation
├── requirements.txt
└── README.md
```

## Which code produces which result

| Folder | Method | Dissertation exhibits |
|---|---|---|
| `01_data_construction` | Log returns, monthly realised volatility | Data specification |
| `02_descriptives_stationarity` | Summary statistics, ADF, KPSS, ACF/PACF | Summary statistics table; stationarity table; Figures 1.1, 1.2 |
| `03_chow_break_test` | Chow test around March 2018 (RQ1) | Chow test tables; Figure 1.3 |
| `04_egarch` | EGARCH(1,1) with Student's *t*, subsamples, likelihood ratio test (RQ2) | EGARCH and LR test tables; Figures 2.1 to 2.4 |
| `05_local_projections` | Jorda local projections, 1 to 12 months (RQ3) | Local projection table; Figures 3.1 to 3.4 |
| `06_ms_garch_tvtp` | Two-regime MS-GARCH, TVTP logit (RQ4) | Regime, episode and TVTP tables; Figures 4.1 to 4.4 |

The tables and figures of each step are already in `outputs/<step>/`, so you can inspect every result without the data. To regenerate them, first obtain the raw data (see Data). Run the steps in numerical order, or use `run_all.py`.

## Data

**The raw data are not included in this repository.** They were obtained from the Bloomberg Terminal, and Bloomberg's terms do not allow redistribution. Anyone with Bloomberg access can download the same series. `data/README.md` lists every series with its source, unit and the exact file names the code expects.

| Source | Series |
|---|---|
| Bloomberg Terminal | USD/INR daily spot exchange rate |
| Bloomberg Terminal | CBOE Volatility Index (VIX) |
| Bloomberg Terminal | Brent crude oil futures prices |
| *[add source]* | RBI spot market intervention data |
| *[add source]* | FII net flows |
| *[add source]* | Interest rate differential |

Sample: 1 November 2016 to 29 December 2023 (1,736 daily observations, 86 months).

## Getting started

### Requirements

- Python 3.10 or newer
- The packages in `requirements.txt`

```bash
git clone https://github.com/Vatsala-Sri09/usd-inr-volatility-regime-switching.git
cd usd-inr-volatility-regime-switching
pip install -r requirements.txt
```

Then place the raw data files in `data/raw/` as described in `data/README.md`.

### Reproduce everything

```bash
python code/run_all.py
```

### Run one step

```bash
python code/01_data_construction/build_final_dataset.py
python code/04_egarch/run_egarch.py
```

All paths are relative to the repository root, so nothing needs editing.

## Where to get help

Open an [issue](https://github.com/Vatsala-Sri09/usd-inr-volatility-regime-switching/issues) on this repository. Please include the step (folder) name, the command you ran, the error message, and your Python and package versions (`pip freeze`).

## Who maintains this project

**Vatsala Srivastava**, M.Sc. Economics (2025-2027), XIM University, Bhubaneswar. Supervisor: **Prof. Golaka C. Nath**, Dean, School of Economics, XIM University.

## Citation

If you use this code, please cite it as:

> Srivastava, V. (2026). *Exchange Rate Volatility, Central Bank Intervention, and Market Regulations in India: A Regime-Switching Analysis (2016-2023).* Replication package, M.Sc. Economics dissertation, XIM University, Bhubaneswar. https://github.com/Vatsala-Sri09/usd-inr-volatility-regime-switching

## License

No license has been specified for this repository. All rights are reserved by the author. The underlying data remain subject to Bloomberg's terms and are not distributed.
