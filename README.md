# 💳 Smart Expense Tracker

A full-stack personal finance application with a Flask backend, SQLite database, and a beautiful single-page frontend featuring dark/light mode, interactive charts, and budget alerts.

---

## 🚀 Quick Start

```bash
# 1. Clone / unzip the project
cd expense-tracker

# 2. Run the setup script (creates venv, installs deps, starts server)
bash run.sh

# 3. Open http://localhost:5000 in your browser
# 4. Login with:  demo / demo123
```

**Or manually:**
```bash
cd expense-tracker
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd backend
python app.py
```

---

## 📁 Project Structure

```
expense-tracker/
├── backend/
│   ├── app.py               # Flask app factory & entry point
│   ├── database.py          # SQLAlchemy models (User, Category, Transaction, Budget)
│   ├── routes/
│   │   ├── auth.py          # Login, register, logout
│   │   ├── transactions.py  # CRUD + CSV import + summary stats
│   │   ├── categories.py    # Category management
│   │   ├── budgets.py       # Budget limits + alerts
│   │   └── reports.py       # PDF + Excel export
│   └── utils/
│       ├── categorizer.py   # Keyword-based auto-categorization
│       └── seed_data.py     # Demo data seeder
├── frontend/
│   └── templates/
│       └── index.html       # Complete SPA (HTML + CSS + JS)
├── data/
│   └── sample_transactions.csv  # Test data for CSV import
├── requirements.txt
├── run.sh                   # One-click setup script
└── README.md
```

---

## ✨ Features

### Dashboard
- Summary stats: income, expenses, net balance, transaction count
- **Doughnut chart** — expenses by category
- **Line chart** — income vs expenses trend (12 months)
- Recent transactions table
- Budget alert banners

### Transactions
- Full CRUD — add, edit, delete transactions
- Filter by type, category, or text search
- Pagination (25 per page)
- Manual category correction (tracked with ✏️ indicator)

### CSV Import
- Drag-and-drop or click-to-upload
- Supports `.csv`, `.xlsx`, `.xls`
- Duplicate detection
- Auto-categorization on import
- Error reporting per row

### Budgets
- Set monthly spending limits per category
- Visual progress bars (green/yellow/red)
- ⚠️ Alert at 90% of budget
- 🔴 Alert when exceeded
- Badge counter on sidebar

### Export
- **Excel** — full transaction list + category summary sheet
- **PDF** — formatted monthly report with summary table

### Categories
- 12 built-in categories with icons and colors
- Keyword rules for auto-categorization
- Create custom categories

### Auth
- Session-based login/register
- Password hashing (Werkzeug)
- Route protection

---

## 📋 CSV Format

```csv
date,description,amount,merchant
2025-01-15,Starbucks Coffee,-6.50,Starbucks
2025-01-16,Payroll Deposit,3500.00,Employer
```

**Supported column names** (case-insensitive):
- `date` / `transaction_date` / `trans_date` / `posting_date`
- `description` / `transaction_description` / `details` / `memo`  
- `amount` / `debit` / `credit` / `transaction_amount`
- `merchant` *(optional)*

Negative amounts = expenses, positive = income.

---

## 🔌 API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/auth/login` | Login |
| POST | `/api/auth/register` | Register |
| POST | `/api/auth/logout` | Logout |
| GET | `/api/transactions/` | List transactions (with filters) |
| POST | `/api/transactions/` | Create transaction |
| PUT | `/api/transactions/:id` | Update transaction |
| DELETE | `/api/transactions/:id` | Delete transaction |
| POST | `/api/transactions/import` | Import CSV/Excel |
| GET | `/api/transactions/summary` | Dashboard summary |
| GET | `/api/categories/` | List categories |
| POST | `/api/categories/` | Create category |
| GET | `/api/budgets/` | List budgets with spending |
| POST | `/api/budgets/` | Create/update budget |
| GET | `/api/budgets/alerts` | Get budget alerts |
| GET | `/api/reports/export/excel` | Export Excel |
| GET | `/api/reports/export/pdf` | Export PDF |

---

## 🎨 Theme

Toggle between **dark** and **light** mode using the 🌙 button in the top bar. Theme preference is saved to `localStorage`.

---

## ⚙️ Configuration

Set environment variables to override defaults:

```bash
SECRET_KEY=your-secret-key      # Flask session secret
DATABASE_URL=sqlite:///app.db   # Database URI (SQLite or PostgreSQL)
```

For PostgreSQL:
```bash
pip install psycopg2-binary
DATABASE_URL=postgresql://user:pass@localhost/expense_tracker python app.py
```

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.10+, Flask 3.0 |
| Database | SQLite (dev) / PostgreSQL (prod) |
| ORM | SQLAlchemy |
| Data Processing | Pandas |
| PDF Export | ReportLab |
| Excel Export | OpenPyXL |
| Frontend | HTML5, CSS3, Vanilla JS |
| Charts | Chart.js 4.4 |
| Fonts | Space Grotesk, JetBrains Mono |
