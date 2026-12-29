# Expense API

A REST API for tracking expenses, built with Python, Flask and SQLite.

## Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | / | Health check |
| GET | /expenses | List all expenses |
| GET | /expenses/<id> | Get one expense |
| POST | /expenses | Add an expense (JSON: amount, category, note) |
| DELETE | /expenses/<id> | Delete an expense |
| GET | /expenses/summary | Total and total per category |

## Run locally
1. Install Python 3
2. `pip install -r requirements.txt`
3. `python app.py`
4. Open http://127.0.0.1:5000

## Example request
POST /expenses
{"amount": 120, "category": "food", "note": "Lunch"}

## Tech
Python, Flask, SQLite, REST

## Deployment
## Live demo
https://expense-api-grishikesh.onrender.com

Deployed on Render (PaaS) using Gunicorn.

## Future improvements
1. Move to PostgreSQL for persistent storage
2. Add authentication 
