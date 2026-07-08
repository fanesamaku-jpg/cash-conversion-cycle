import streamlit as st
import pandas as pd
from analysis import load_data, profitable_but_broke_checklist, component_breakdown, what_if_dso_improvement

st.set_page_config(page_title="Cash Conversion Cycle Risk", page_icon="🔄", layout="wide")
st.title("🔄 Why You're Profitable But Broke")
st.caption("The Cash Conversion Cycle — a genuinely underused metric outside finance circles")

df = load_data()
checklist = profitable_but_broke_checklist(df)

col1, col2, col3 = st.columns(3)
col1.metric("Net income growth", f"{checklist['net_income_growth_pct']}%")
col2.metric("Cash tied up growth", f"{checklist['cash_tied_up_growth_pct']}%")
col3.metric("CCC lengthened by", f"{checklist['ccc_change_days']} days")

if checklist["cash_growth_outpacing_profit_growth"]:
    st.error(checklist["note"])
else:
    st.success(checklist["note"])

st.subheader("Net income vs. cash tied up in operations")
chart_df = df.set_index("Quarter")[["Net_Income", "Estimated_Cash_Tied_Up"]]
st.line_chart(chart_df)

st.subheader("Cash Conversion Cycle components")
components = component_breakdown(df)
st.line_chart(components.set_index("Quarter")[["DSO_Days", "DIO_Days", "DPO_Days", "CCC_Days"]])
st.dataframe(components, hide_index=True, use_container_width=True)

st.caption(
    "**DSO** = Days Sales Outstanding (how long customers take to pay) · "
    "**DIO** = Days Inventory Outstanding (how long stock sits before selling) · "
    "**DPO** = Days Payable Outstanding (how long you take to pay suppliers) · "
    "**CCC = DSO + DIO − DPO**"
)

st.divider()
st.subheader("💡 What-if: improving collections")
dso_reduction = st.slider("Reduce DSO by (days)", 0, 30, 10)
cash_freed = what_if_dso_improvement(df, dso_reduction)
st.success(f"Collecting **{dso_reduction} days faster** would free up an estimated **R{cash_freed:,.0f}** in cash — money currently sitting in unpaid customer invoices instead of the bank account.")
