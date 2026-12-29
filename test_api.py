import requests

BASE = "http://127.0.0.1:5000"

# valid expense
r = requests.post(f"{BASE}/expenses",
                  json={"amount": 120, "category": "Food", "note": "Lunch"})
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