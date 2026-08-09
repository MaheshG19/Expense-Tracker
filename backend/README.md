# Expense Tracker - Complete Project

## Important
Run the Flask server and open the website through Flask. Do NOT double-click the HTML files, because saving/loading uses the Flask API.

```bash
cd backend
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```

Then open: http://127.0.0.1:5000

The project includes responsive frontend pages, Flask backend, SQLite database, SQLAlchemy ORM, CRUD APIs, and dashboard summary APIs.

## Dynamic Income & Expense
Every transaction has a Type:
- **Income** — added to total income and balance.
- **Expense** — added to total expenses and subtracted from balance.

The Dashboard reads totals directly from SQLite through `/api/summary`, so the values change automatically after saving a transaction. The Transactions page reads the same database through `/api/transactions`.

## First Page Setup
When you open the application for the first time:
1. Enter your total income.
2. Enter your total expense.
3. The application calculates `balance = income - expense`.
4. Click **Go to Dashboard**.
5. The entered amounts are saved as starting transactions.
6. From then on, every individual Income/Expense transaction changes the Dashboard totals dynamically.

The database starts empty. There are no predefined income, expense, balance, or transaction values.

## Updated first-page behavior
- The app starts from zero.
- First enter total income.
- Then add **individual expenses one by one** with a name and amount.
- Expenses are not blocked when they exceed income.
- The running balance immediately becomes negative when total expenses exceed income.
- The dashboard displays the exact income, total expenses, balance, and transactions entered by the user.
