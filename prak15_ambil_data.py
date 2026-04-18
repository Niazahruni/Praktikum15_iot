import requests

DEVICE_ID = "77e855a0-3b30-11f1-b174-255c03e1b993"
API_KEY = "tb_RoN4dHGs6IPUVYhn5-mYmllo0Uk8_qMjt2DT4TXH4Ko-r3N4keyK1sC5sGROfd-HLFOctfuZPyIFuQqzu5wlOQ"

url = f"https://thingsboard.cloud/api/plugins/telemetry/DEVICE/{DEVICE_ID}/values/timeseries"

headers = {
    "X-Authorization": f"ApiKey {API_KEY}"
}

res = requests.get(url, headers=headers)

print(res.status_code)
print(res.json())
