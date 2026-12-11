Data: sources 
---------------
The raw data is not included in this repository. 
This dataset contains raw financial time series extracted from the **Bloomberg Terminal** spanning November 2016 to December 2023 (1,736 daily observations across 86 calendar months).
Bloomberg does not authorize commercial use of its website data.


-----------
**Data Dictionary & Series Specifications**

| Column Name in File | Variable Description & Frequency | Source |
|---|---|---|
| `usd inr daily` (`USDINR REGN Curncy` → `PX_LAST`) | **USD/INR Spot Exchange Rate:** Daily closing exchange rate of the Indian Rupee against the US Dollar. Used to calculate daily log returns ($R_t = \ln(P_t/P_{t-1}) \times 100$) and estimate daily GARCH / EGARCH volatility models. *(Daily)* | Bloomberg Terminal |
| `usd inr monthly` (`USDINR REGN Curncy` → `PX_LAST`) | **USD/INR Spot Exchange Rate:** Monthly closing spot exchange rate used to compute monthly realized volatility ($\sigma_m$) and construct dynamic macroeconomic forecasting leads ($h = 1, \ldots, 12$). *(Monthly)* | Bloomberg Terminal |
| `CBOE VIX INDEX` (`VIX Index` → `PX_LAST`) | **CBOE Volatility Index (Global VIX):** Benchmark index measuring 30-day expected global financial market volatility. Serves as the primary exogenous risk proxy for global market uncertainty in TVTP Markov-Switching regressions. *(Monthly)* | Bloomberg Terminal |
| `US 10 yrs treasury yield Monthly` (`USGG10YR Index` → `PX_LAST`) | **US 10-Year Treasury Yield:** Yield on benchmark 10-year United States sovereign government bonds (`USGG10YR Index`). Measures US monetary tightening trends and cross-border interest rate differentials. *(Monthly)* | Bloomberg Terminal |
| `NETT FII FLOWS (inr crore)` (`FIINNET$ Index` → `PX_LAST`) | **Net Foreign Institutional Investor Flows:** Total net monthly capital inflows/outflows by Foreign Institutional Investors (FII / FPI) in domestic Indian asset markets, denominated in INR Crores (`FIINNET$ Index`). *(Monthly)* | Bloomberg Terminal |


------------------------------------------------

## Econometric Implementation Mapping

- **High-Frequency Volatility Modeling (Stages 1.1–2.4):** `usd inr daily` is used to fit baseline EGARCH(1,1) specifications, test for leverage asymmetry (\(\gamma = 0\)), and conduct Chow structural break and Likelihood Ratio tests.

- **Jordà Local Projections (Stages 3.1–3.4):** `usd inr monthly`, `US 10 yrs treasury yield Monthly`, and `NETT FII FLOWS (inr crore)` form the macroeconomic control vector evaluating RBI spot intervention impact over 1 to 12 months.

- **Regime Switching & TVTP Logit (Stages 4.1–4.4):** `CBOE VIX INDEX` and crude oil volatility drive Time-Varying Transition Probability (TVTP) regressions separating Low-Volatility (Calm) and High-Volatility (Turbulent) regimes.
