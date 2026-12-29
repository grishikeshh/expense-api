import sqlite3
from datetime import date

from flask import Flask, jsonify, request

app = Flask(__name__)
DB = "expenses.db"

def get_conn():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row      # rows behave like dictionaries
    return conn

def init_db():
    conn = get_conn()
    conn.execute("""CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT NOT NULL, amount REAL NOT NULL, category TEXT NOT NULL, note TEXT)""")
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return jsonify({"message": "Expense API is running"})

@app.route("/expenses", methods=["GET"])
def list_expenses():
    conn = get_conn()
    rows = conn.execute( "SELECT id, date, amount, category, note FROM expenses ORDER BY date, id").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json(silent=True)
    if not data or "amount" not in data or "category" not in data:
        return jsonify({"error": "amount and category are required"}), 400

    try:
        amount = float(data["amount"])
    except (TypeError, ValueError):
        return jsonify({"error": "amount must be a number"}), 400
    if amount <= 0:
        return jsonify({"error": "amount must be positive"}), 400

    category = str(data["category"]).strip().lower()
    note = str(data.get("note", "")).strip()
    expense_date = str(date.today())

    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO expenses (date, amount, category, note) VALUES (?, ?, ?, ?)",
        (expense_date, amount, category, note),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()

    return jsonify({
        "id": new_id,
        "date": expense_date,
        "amount": amount,
        "category": category,
        "note": note,
    }), 201

@app.route("/expenses/<int:expense_id>", methods=["GET"])
def get_expense(expense_id):
    conn = get_conn()
    row = conn.execute("SELECT id, date, amount, category, note FROM expenses WHERE id = ?",(expense_id,),).fetchone()
    conn.close()
    if row is None:
        return jsonify({"error": "expense not found"}), 404
    return jsonify(dict(row))

@app.route("/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    conn = get_conn()
    cur = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    deleted = cur.rowcount
    conn.close()
    if deleted == 0:
        return jsonify({"error": "expense not found"}), 404
    return jsonify({"message": "expense deleted"}), 200


@app.route("/expenses/summary", methods=["GET"])
def summary():
    conn = get_conn()
    total = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM expenses").fetchone()[0]
    by_category = conn.execute("SELECT category, SUM(amount) AS total FROM expenses GROUP BY category").fetchall()
    conn.close()
    return jsonify({
        "total": total,
        "by_category": {r["category"]: r["total"] for r in by_category},
    })

init_db()

if __name__ == "__main__":
    app.run(debug=True)