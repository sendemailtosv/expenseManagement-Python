from fastapi import FastAPI, HTTPException
from datetime import date
from typing import List
from pydantic import BaseModel
import sys
import os


# Add folderA to Python path
project_root = os.path.join(os.path.dirname(__file__),'..')
sys.path.insert(0, project_root)
from db import  helper
class Expense(BaseModel):
    amount:float
    category: str
    notes: str

class DateRange(BaseModel):
    start_date: date
    end_date: date

class Year(BaseModel):
    year:str

app = FastAPI()
@app.get("/expenses/{expense_date}",response_model=List[Expense])
def get_expenses(expense_date: date):
     expenses = helper.fetch_expenses_for_date(expense_date)
     if expenses is None:
         raise HTTPException(status_code=404, detail="No expenses found")
     return expenses

@app.post("/expenses/{expense_date}")
def add_or_update_expense(expense_date: date,expenses:List[Expense]):
    helper.delete_expense_for_date(expense_date)
    for exp in expenses:
        helper.insert_expense(expense_date,exp.amount,exp.category,exp.notes)
    return {"message":"expense added/updated successfully"}

@app.post("/analytics/category/")
def get_analytics_by_category(date_range: DateRange):
    data = helper.fetch_expense_summary_by_category(date_range.start_date,date_range.end_date)
    if data is None:
        raise HTTPException(status_code=404,detail="No data found")
    total = sum([row["total"] for row in data])
    breakdown = {}
    for row in data:
        percentage = ( round(row["total"]/total*100,2) if total != 0 else 0 )
        breakdown[row["category"]] = {
            "total": row["total"],
            "percentage": percentage
        }



    return breakdown


@app.post("/analytics/month/")
def get_analytics_by_month(period:Year):
    data = helper.fetch_expense_summary_by_month(period.year)
    if data is None:
        raise HTTPException(status_code=404,detail="No data found")
    breakdown = {}
    for row in data:
        breakdown[f"{row['Year']}-{row['Month_number']}"] = {
            "Month": row["Month_name"],
            "total": row["Total_by_month"]
        }
    return breakdown