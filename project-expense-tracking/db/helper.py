# CRUD
import mysql.connector as dbcon
import datetime
from contextlib import contextmanager
from db.logger import logger_setup

log = logger_setup('db_helper_expenses')

@contextmanager
def get_db_cursor(commit=False):
    conn = dbcon.connect(host="localhost",
                  user="root",
                  passwd="root",
                  db="expense_manager")
    if conn.is_connected():
        print("Connected to MySQL database")
    else:
        print("Failed to connect to MySQL database")

    cursor = conn.cursor(dictionary=True)
    yield cursor
    if commit:
        conn.commit()
    cursor.close()
    conn.close()

def fetch_expenses_for_date(expense_date):
    log.info(f"fetch_expenses_for_date is called with expense date: {expense_date}")
    with get_db_cursor() as cursor:
        query = f"select * from expenses where expense_date = '{expense_date}'"
        cursor.execute(query)
        expenses = cursor.fetchall()
        return expenses


def fetch_all_records():
    log.info(f"fetch_all_records is called with expense date: {expense_date}")
    with get_db_cursor() as cursor:
        cursor.execute("select * from expenses")
        expenses = cursor.fetchall()
        for expense in expenses:
            print(expense)


def insert_expense(expense_date,amount,category,notes):
    log.info(f"insert_expense is called with expense date: {expense_date},amount: {amount},category: {category},notes: {notes}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses ( expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
            (expense_date, amount, category, notes)
        )
def delete_expense_for_date(expense_date):
    log.info(f"delete_expense_for_Date is called with expense date: {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s",(expense_date,))

def fetch_expense_summary_by_category(sdate,edate):
    log.info(f"fetch_expense_summary_by_category is called with start date: {sdate},end date: {edate}")
    with get_db_cursor() as cursor:
        # cursor.execute(
        #     '''SELECT category, SUM(amount) as total FROM expenses
        #     where expense_date between %s and %s GROUP BY category;''',(sdate,edate)
        # )
        cursor.execute(
        '''Select a.category,a.total,b.total_sum,case when b.total_sum > 0 then round(a.total/b.total_sum *100,2) else 0.00 end as percent from ( SELECT category, SUM(amount) as total FROM expense_manager.expenses  as a
            where expense_date between %s and %s GROUP BY category ) as a
            inner join ( SELECT SUM(amount) as total_sum FROM expense_manager.expenses  as a
            where expense_date between %s and %s ) as b on 1 = 1''',(sdate,edate,sdate,edate)
        )

        data = cursor.fetchall()
        return data
def fetch_expense_summary_by_month(year):
    log.info(f"fetch_expense_summary_by_month is called for an year: {year}")
    with get_db_cursor() as cursor:
        cursor.execute(
        '''SELECT YEAR(expense_date) as Year,MONTH(expense_date) AS Month_number,MONTHNAME(expense_date) AS Month_name,SUM(amount) as Total_by_month  FROM expense_manager.expenses  as a
            where YEAR(expense_date) = %s   group by YEAR(expense_date),MONTH(expense_date),  MONTHNAME(expense_date) ''',(year,)
        )

        data = cursor.fetchall()
        return data

# if __name__ == '__main__':
   # expenses = fetch_expenses_for_date("2024-08-01")
   # print(expenses)
   # insert_expense("2024-08-25",40,"food","food expenses")
   # delete_expense_for_date("2024-08-25")
   # print(fetch_expense_summary("2024-08-01","2024-08-05"))
