# Why You're Profitable But Broke — Cash Conversion Cycle Risk

You can be profitable on paper and still not have the cash to make payroll. The **Cash Conversion Cycle (CCC)** is the metric that explains why — a genuinely underused number outside finance circles, despite being one of the clearest early-warning signs of a growing business quietly running into a cash crunch.

## The finding (synthetic 2-year quarterly dataset)

Net income grew **204.2%** over 8 quarters — genuinely, meaningfully profitable growth. But cash tied up in the operating cycle grew **456.0%** over the same period, as the Cash Conversion Cycle lengthened by **60 days** (from 39 to 99 days). The business is simultaneously more profitable on paper and has meaningfully less real cash available than it did two years earlier — exactly the pattern that catches growing businesses off guard.

## What CCC measures

**CCC = DSO + DIO − DPO**
- **DSO** (Days Sales Outstanding) — how long customers take to pay
- **DIO** (Days Inventory Outstanding) — how long stock sits before it sells
- **DPO** (Days Payable Outstanding) — how long you take to pay suppliers

The shorter the CCC, the faster cash cycles back into the business. In this dataset, DSO and DIO both crept up as the company grew (slower-paying customers, more inventory) while DPO stayed flat — suppliers weren't extending more credit to offset it.

## What-if calculator

Included directly in the app: how much cash would be freed up by improving collections (reducing DSO) by a chosen number of days — turning the metric into a concrete, actionable target instead of an abstract ratio.

## Data

Synthetic 8-quarter financials, deliberately built with a realistic profitable-but-cash-poor pattern to give the checklist something genuine to catch.

## Run it yourself

```bash
pip install -r requirements.txt
python3 generate_data.py
streamlit run app.py
```

## Stack

Python · pandas · Streamlit

## About

Built by Fanesa Maku, applying the *Data Science for Business* framework to a genuinely underused finance metric most business owners have felt without ever having a name for it.

📱 +27 83 782 5454 · ✉️ fanesamaku@gmail.com
