import  streamlit as st
import pandas as pd
from datetime import datetime as dt
import requests as req

api_url = "http://localhost:8000"
def analytics_by_month_tab():
    current_year = dt.now().year

    selected_year = str(st.slider("Select Year", 2000, current_year, current_year))
    if st.button('Get Monthly Analytics'):
        payload = {
            "year":selected_year
        }
        res = req.post(url=f"{api_url}/analytics/month",json=payload)
        if res.status_code == 200:
            monthly_expenses = res.json()
            # st.write(monthly_expenses)
            df_month = pd.DataFrame(monthly_expenses)
            st.table(df_month)
            df_new = pd.DataFrame({
                "Month_key":list(monthly_expenses.keys()),
                "Month_Name": [monthly_expenses[Month_key]["Month"] for Month_key in monthly_expenses],
                "Total":[monthly_expenses[Month_key]["total"] for Month_key in monthly_expenses]
            })
            df_sorted = df_new.sort_values(by="Month_key", ascending=True)

            st.title("Monthly Expenses Breakdown")
            st.bar_chart(data=df_sorted.set_index("Month_Name")['Total'],width=0,height=0,use_container_width=True)
            df_sorted["Total"]      = df_sorted["Total"].map("{:.2f}".format)
            st.table(df_sorted)
        else:
            st.error(f"Failed to fetch expenses data-error:{res.status_code}-{res.reason}")
            existing_expenses = []

