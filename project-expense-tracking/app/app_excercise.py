import  streamlit as st
import pandas as pd
from datetime import datetime as dt

# st.title('Expense Management System')
# #
# # expense_dt = st.date_input('Expense Date:', value=dt.today())
# # if expense_dt:
# #     st.write(f"Fetching expenses for {expense_dt}")
#
# st.header("Expense Tracking App")
# st.subheader("Text Elements")
# st.text("This is a simple text element")
#
# #Data display
# st.subheader("Data Display")
# st.write("Here is a simple table:")
#
# df = pd.DataFrame({
#     "Date":["2024-08-01","2024-08-02","2024-08-03","2024-08-04"],
#     "Amount":[10,20,30,40]
# })
#
# st.table(df)
#
# # Charts
# st.subheader("Charts")
# st.line_chart([1,2,3,4])
#
# # User Input
# st.subheader("Chart Chart")
# value = st.slider("Select a value", min_value=0, max_value=100, step=1)
# #st.line_chart(value)
# st.write(f"selected value: {value}")

st.title('Interactive Widgets Example')

# Checkbox
if st.checkbox('Show/Hide'):
    st.write("CheckBox is checked!")
else:
    st.write("CheckBox is unchecked!")

#Selectbox
option = st.selectbox("Select a number", [1,2,3,4,5,6,7,8,9,10])
st.write("Option selected: ", option)
option = st.selectbox("Select a category", ["Rent","Food"],label_visibility="collapsed")
st.write("Option selected: ", option)

#Multiselect
options = st.multiselect("Select multiple numbers", [1,2,3,4,5,6,7,8,9,10])
st.write("Option selected: ", options)