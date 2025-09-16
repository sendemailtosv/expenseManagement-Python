import  streamlit as st
import pandas as pd
from datetime import datetime as dt
import requests as req


api_url = "http://localhost:8000"
def analytics_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input('Expense Start Date', value=dt(2024,8,1))
    with col2:
        end_date = st.date_input('Expense End Date', value=dt(2024, 8, 1))

    if st.button('Show Analytics'):
        payload = {
            "start_date":start_date.strftime("%Y-%m-%d"),
            "end_date":end_date.strftime("%Y-%m-%d")
        }
        res = req.post(url=f"{api_url}/analytics/category",json=payload)
        if res.status_code == 200:
            expenses = res.json()
            df = pd.DataFrame(expenses)
            st.table(df)
            df_new = pd.DataFrame({
                "Category":list(expenses.keys()),
                "Total":[expenses[category]["total"] for category in expenses],
                "Percentage": [expenses[category]["percentage"] for category in expenses]
            })
            df_sorted = df_new.sort_values(by="Percentage", ascending=False)

            st.title("Expense Breakdown By Category")
            st.bar_chart(data=df_sorted.set_index("Category")['Percentage'],width=0,height=0,use_container_width=True)
            df_sorted["Total"]      = df_sorted["Total"].map("{:.2f}".format)
            df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)
            st.table(df_sorted)
        else:
            st.error(f"Failed to fetch expenses data-error:{res.status_code}-{res.reason}")
            existing_expenses = []

