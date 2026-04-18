import requests

ACCESS_TOKEN = "xxxxxxxxxxxx"

url = f"https://thingsboard.cloud/api/v1/{ACCESS_TOKEN}/telemetry"

data = {
    "temperature": 11
}

headers = {
    "Content-Type": "application/json"
}

res = requests.post(url, json=data, headers=headers)

print("Status:", res.status_code)
print("Response:", res.text)
