"""Read a local synthetic response without using any external service."""
import json
from http.client import HTTPConnection

connection = HTTPConnection("127.0.0.1", 8787, timeout=5)
try:
    connection.request("GET", "/api/v1/opportunities?category=search-web")
    response = connection.getresponse()
    if response.status != 200:
        raise SystemExit(f"Preview returned HTTP {response.status}")
    data = json.load(response)
finally:
    connection.close()

if data.get("fixture") != "synthetic" or data.get("payment_authorized") is not False:
    raise SystemExit("Unexpected response")
for item in data["results"]:
    print(item["product"])
    print(item["test"])
print("Break-even calls per month:", data["economics"]["break_even_calls_per_month"])
