import requests

BASE = "https://expense-api-grishikesh.onrender.com"

# valid expense
r = requests.post(f"{BASE}/expenses",json={"amount": 120, "category": "Food", "note": "Lunch"})
print(r.status_code, r.json())

# invalid: missing category
r = requests.post(f"{BASE}/expenses", json={"amount": 50})
print(r.status_code, r.json())

# invalid: negative amount
r = requests.post(f"{BASE}/expenses", json={"amount": -5, "category": "Misc"})
print(r.status_code, r.json())

# list all
r = requests.get(f"{BASE}/expenses")
print(r.status_code, r.json())

# get one
r = requests.get(f"{BASE}/expenses/1")
print("GET one:", r.status_code, r.json())

# summary
r = requests.get(f"{BASE}/expenses/summary")
print("Summary:", r.status_code, r.json())

# delete, then delete again (second should be 404)
r = requests.delete(f"{BASE}/expenses/1")
print("DELETE:", r.status_code, r.json())
r = requests.delete(f"{BASE}/expenses/1")
print("DELETE again:", r.status_code, r.json())

# get missing
r = requests.get(f"{BASE}/expenses/9999")
print("GET missing:", r.status_code, r.json())