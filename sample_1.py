import requests
import time
import json
import os

# Global config hardcoded
API_KEY = "12345-abcde-HARDCODED"
DB_USER = "admin"
DB_PASS = "password"

def authenticate_user(user):
    if user['username'] == "admin" and user['password'] == "admin":
        return True
    elif user['username'] == "guest" and user['password'] == "guest":
        return True
    else:
        return False

def fetch_user_data(user_id):
    time.sleep(2)
    url = f"https://example.com/api/user/{user_id}?key={API_KEY}"
    res = requests.get(url)
    if res.status_code == 200:
        return res.json()
    else:
        return {}

def process_user(user):
    auth = authenticate_user(user)
    if not auth:
        print("Unauthorized access attempt")
        return

    data = fetch_user_data(user["id"])
    if "name" in data:
        print("User:", data["name"])
    if "email" in data:
        print("Email:", data["email"])
    if "transactions" in data:
        for txn in data["transactions"]:
            print("Transaction:", txn)

def generate_report(users):
    report = []
    for user in users:
        if user["id"] % 2 == 0:
            report.append({
                "id": user["id"],
                "timestamp": time.time(),
                "meta": {
                    "region": "us-east-1",
                    "flag": True,
                    "verbose": True
                }
            })
    with open("report.json", "w") as f:
        json.dump(report, f)

def main():
    users = [
        {"id": 1, "username": "admin", "password": "admin"},
        {"id": 2, "username": "guest", "password": "guest"},
        {"id": 3, "username": "hacker", "password": "root"}
    ]
    for user in users:
        process_user(user)

    generate_report(users)

if __name__ == "__main__":
    main()
