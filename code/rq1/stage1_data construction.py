import pandas as pd
import numpy as np

# ---- Settings you can change later ----
START = "2016-11-01"
END   = "2023-12-31"

# ---- 1. Read the daily USD/INR Excel file ----
# Why: this is the raw Bloomberg download; everything is built from it.
# skiprows=6 skips the 6 info lines at the top (they are not data).
daily = pd.read_excel("usd_inr_daily.xlsx", skiprows=6)

# Keep only the date and the closing rate, with simpler names
daily = daily[["Date", "PX_LAST"]]
daily = daily.rename(columns={"Date": "date", "PX_LAST": "rate"})

# ---- 2. Put the dates in order (oldest first) ----
# Why: the file lists newest first; a "change since yesterday" needs oldest first.
daily["date"] = pd.to_datetime(daily["date"])
daily = daily.sort_values("date").set_index("date")

print("Rows in the raw file     :", len(daily))
print("Missing rates            :", daily["rate"].isna().sum())

# ---- 3. Keep only the dates we want ----
daily = daily.loc[START:END].copy()
print("First date kept          :", daily.index.min().date(), "rate", daily["rate"].iloc[0])
print("Last date kept           :", daily.index.max().date(), "rate", daily["rate"].iloc[-1])

# ---- 4. Daily log return in percent ----
# Why: percentage moves are comparable over time; logs are standard in finance.
daily["ret"] = np.log(daily["rate"]).diff() * 100
daily = daily.dropna()   # the first day has no "yesterday", so it has no return

print("Daily returns calculated :", len(daily))
print(daily["ret"].describe())

# ---- 5. Monthly realized volatility ----
# Why: our research question is about how jumpy each MONTH is.
monthly = daily["ret"].groupby(daily.index.to_period("M")).agg(vol="std", ndays="count")
print("Months calculated        :", len(monthly))
print(monthly.head())
print(monthly.describe())

# ---- 6. Save the results for the next stages ----
# Why: later stages load these files instead of repeating all of the above.
# IMPORTANT: do not delete these two files; stages 2, 3, 4 need them.
daily.to_csv("daily_returns.csv")
monthly.to_csv("monthly_vol.csv")
print("Saved daily_returns.csv and monthly_vol.csv")
