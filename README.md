# Uber Eats Bangalore Restaurant Intelligence & Decision Support System

## Project Overview
This project analyzes Uber Eats Bangalore restaurant data and builds a 
decision support system that answers critical business questions using 
Python and SQL, presenting results as clean tabular DataFrame outputs 
in Streamlit.

## Business Use Cases
- Location Intelligence
- Partner Onboarding Strategy
- Pricing Optimization
- Market Segmentation


## Tech Stack

Tool:
- Python 
- Pandas 
- NumPy
- SQLite 
- Streamlit
- sqlite3

## Data Cleaning Steps

1. Removed duplicate rows
2. Cleaned `rate` column - removed `/5` suffix, handled `NEW` and `-` values
3. Cleaned `approx_cost` column - removed commas
4. Converted `online_order` and `book_table` from Yes/No to 1/0
5. Filled missing values - median for numbers, Unknown for text
6. Created `price_category` column (Low / Medium / High)
7. Created `rating_category` column (Poor / Average / Good / Excellent)

## Streamlit App Pages

Uber Eats Business Intelligence Q&A
│
├── Restaurant Analytics
│     └── 10 Business Questions with SQL results
│
└── Own Business Questions
      └── 5 Order Analytics Questions
