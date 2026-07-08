"""
Cash Conversion Cycle Risk — "Why You're Profitable But Broke."

CCC = DSO + DIO - DPO: how many days cash is tied up in the operating cycle
before it comes back as cash. A business can show growing profit on its
income statement while simultaneously running out of actual cash, if the
CCC is lengthening faster than profit is growing — a genuinely underused
metric outside finance circles.
"""
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "solaris_quarterly_financials.csv"


def load_data():
    return pd.read_csv(DATA_PATH)


def profitable_but_broke_checklist(df):
    """
    Data Science for Business checklist: never present net income growth
    without checking it against the cash tied up in the operating cycle —
    the two can move in opposite directions in cash terms even while both
    "look fine" on an income statement.
    """
    first = df.iloc[0]
    last = df.iloc[-1]

    net_income_growth_pct = round((last["Net_Income"] / first["Net_Income"] - 1) * 100, 1)
    cash_tied_up_growth_pct = round((last["Estimated_Cash_Tied_Up"] / first["Estimated_Cash_Tied_Up"] - 1) * 100, 1)
    ccc_change_days = int(last["CCC_Days"] - first["CCC_Days"])

    outpacing = cash_tied_up_growth_pct > net_income_growth_pct

    return {
        "net_income_growth_pct": net_income_growth_pct,
        "cash_tied_up_growth_pct": cash_tied_up_growth_pct,
        "ccc_change_days": ccc_change_days,
        "cash_growth_outpacing_profit_growth": outpacing,
        "note": (
            f"Net income grew {net_income_growth_pct}% over this period — but cash tied up in "
            f"the operating cycle grew {cash_tied_up_growth_pct}%, and the Cash Conversion Cycle "
            f"lengthened by {ccc_change_days} days. The business is genuinely more profitable on "
            f"paper and simultaneously has less real cash available than it did two years ago — "
            f"exactly the pattern that catches growing businesses off guard."
            if outpacing else
            f"Cash tied up grew slower than net income here — the operating cycle is not "
            f"currently the source of any cash strain."
        )
    }


def component_breakdown(df):
    return df[["Quarter", "DSO_Days", "DIO_Days", "DPO_Days", "CCC_Days"]]


def what_if_dso_improvement(df, dso_reduction_days):
    """
    Direct, actionable number: how much cash would be freed up by improving
    collections (reducing DSO) by a chosen number of days, using the most
    recent quarter's COGS/revenue base.
    """
    latest = df.iloc[-1]
    daily_revenue = latest["Revenue"] / 91
    cash_freed = daily_revenue * dso_reduction_days
    return round(cash_freed, 0)
