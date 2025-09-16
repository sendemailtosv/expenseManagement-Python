import  streamlit as st
import pandas as pd
from datetime import datetime as dt
import requests as req

api_url = "http://localhost:8000"
def add_update_tab():
    selected_date = st.date_input('Enter Expense Date', value=dt(2024,8,1),label_visibility='collapsed')
    res = req.get(url=f"{api_url}/expenses/{selected_date}")
    if res.status_code == 200:
        existing_expenses = res.json()
        df = pd.DataFrame(existing_expenses)
        st.table(df)
    else:
        st.error('Failed to fetch expenses data')
        existing_expenses = []
    categories = ["Rent","Food","Shopping","Entertainment","Other"]
    with st.form(key='expenses-form'):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.text('Amount')
        with col2:
            st.text('Categories')
        with col3:
            st.text('Notes')
        expense_form = []
        for i in range(5):
            if i < len(existing_expenses):
                amount = existing_expenses[i]["amount"]
                category = existing_expenses[i]["category"]
                notes = existing_expenses[i]["notes"]
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""

            col1,col2,col3 = st.columns(3)
            with col1:
                amount_input =  st.number_input(label="Amount",min_value=0.0,step=1.0,value=amount,key=f"expense-amount{i}")
            with col2:
                category_input =  st.selectbox(label="Category",options=categories, index=categories.index(category),key=f"expense-category{i}")
            with col3:
                notes_input = st.text_input(label="Notes",value=notes,key=f"expense-notes{i}")

            expense_form.append({
                "amount": amount_input,
                "category": category_input,
                "notes": notes_input
            })
        submit = st.form_submit_button(label='Submit')
        if submit:
            filtered_expenses = [expense for expense in expense_form if expense["amount"] > 0]
            res = req.post(url=f"{api_url}/expenses/{selected_date}", json=filtered_expenses)
            if res.status_code >= 200 and res.status_code <= 299:
                existing_expenses = res.json()
                st.success("Data updated successfully")
            else:
                st.error("Failed to update expenses data")
