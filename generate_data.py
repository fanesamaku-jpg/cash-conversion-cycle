"""
Generates 8 quarters of financials for a fictional growing retailer
(Solaris Home Goods), built with a deliberate real-world pattern: net
income grows steadily every quarter, while the Cash Conversion Cycle
lengthens due to slower-paying customers and growing inventory — the
exact "profitable on paper, cash-poor in reality" pattern that catches
many growing businesses off guard.
"""
import pandas as pd
import numpy as np

np.random.seed(6)

quarters = [f"2024-Q{i}" for i in range(1, 5)] + [f"2025-Q{i}" for i in range(1, 5)]

revenue = [2_100_000, 2_350_000, 2_600_000, 2_950_000, 3_300_000, 3_700_000, 4_150_000, 4_600_000]
cogs_pct = 0.62
net_margin_pct = [0.09, 0.095, 0.10, 0.105, 0.11, 0.115, 0.12, 0.125]  # improving margin — genuinely profitable

# Deliberate CCC lengthening: DSO and DIO both creep up as the company grows,
# DPO stays flat (suppliers aren't extending more credit)
dso_days = [32, 34, 37, 41, 46, 51, 57, 63]     # days sales outstanding — customers paying slower
dio_days = [45, 47, 49, 53, 58, 62, 68, 74]      # days inventory outstanding — inventory building up
dpo_days = [38, 38, 37, 38, 37, 38, 37, 38]      # days payable outstanding — flat, suppliers unchanged

rows = []
for i, q in enumerate(quarters):
    rev = revenue[i]
    cogs = rev * cogs_pct
    net_income = rev * net_margin_pct[i]

    accounts_receivable = (dso_days[i] / 91) * rev
    inventory = (dio_days[i] / 91) * cogs
    accounts_payable = (dpo_days[i] / 91) * cogs

    ccc_days = dso_days[i] + dio_days[i] - dpo_days[i]
    cash_tied_up = (ccc_days / 91) * cogs  # rough estimate of cash tied up in the operating cycle

    rows.append({
        "Quarter": q,
        "Revenue": round(rev, 0),
        "COGS": round(cogs, 0),
        "Net_Income": round(net_income, 0),
        "Net_Margin_Pct": round(net_margin_pct[i] * 100, 1),
        "Accounts_Receivable": round(accounts_receivable, 0),
        "Inventory": round(inventory, 0),
        "Accounts_Payable": round(accounts_payable, 0),
        "DSO_Days": dso_days[i],
        "DIO_Days": dio_days[i],
        "DPO_Days": dpo_days[i],
        "CCC_Days": ccc_days,
        "Estimated_Cash_Tied_Up": round(cash_tied_up, 0),
    })

df = pd.DataFrame(rows)
df.to_csv("data/solaris_quarterly_financials.csv", index=False)
print(df[["Quarter", "Net_Income", "CCC_Days", "Estimated_Cash_Tied_Up"]])
