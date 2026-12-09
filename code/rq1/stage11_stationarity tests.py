import pandas as pd
from statsmodels.tsa.stattools import adfuller, kpss
import warnings
warnings.filterwarnings("ignore")

# ---- 1. Load the two files that stage 1 saved ----
# Why: so we don't repeat the work of stage 1
daily = pd.read_csv("daily_returns.csv", index_col="date", parse_dates=True)
monthly = pd.read_csv("monthly_vol.csv", index_col="date")

# ---- 2. A reusable recipe that runs both tests on any series ----
# Why: we run the same two tests on two series, so we write the steps once
def run_tests(series, name):
    series = series.dropna()

    # ADF test. autolag="AIC" lets Python choose a sensible number of lags
    adf_stat, adf_p, adf_lags, adf_n, adf_crit, adf_ic = adfuller(series, autolag="AIC")

    # KPSS test. regression="c" means: stationary around a constant average
    kpss_stat, kpss_p, kpss_lags, kpss_crit = kpss(series, regression="c", nlags="auto")

    print("=" * 55)
    print(name, "(", len(series), "observations )")
    print("-" * 55)
    print("ADF   statistic: %.3f   p-value: %.4f" % (adf_stat, adf_p))
    print("      5%% critical value: %.3f" % adf_crit["5%"])
    print("KPSS  statistic: %.3f   p-value: %.4f" % (kpss_stat, kpss_p))
    print("      5%% critical value: %.3f" % kpss_crit["5%"])

    adf_ok = adf_p < 0.05      # ADF wants a SMALL p-value
    kpss_ok = kpss_p > 0.05    # KPSS wants a LARGE p-value
    print("ADF says  :", "STATIONARY" if adf_ok else "NOT stationary")
    print("KPSS says :", "STATIONARY" if kpss_ok else "NOT stationary")
    if adf_ok and kpss_ok:
        print("VERDICT   : Both agree - series is stationary, I(0).")
    else:
        print("VERDICT   : Tests disagree or fail - needs discussion.")

# ---- 3. Run the recipe on both series ----
run_tests(daily["ret"], "Daily returns (percent)")
run_tests(monthly["vol"], "Monthly realized volatility")
