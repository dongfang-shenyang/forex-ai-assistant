import requests

API_KEY = "YOUR_API_KEY"

url = f"https://api.tradingeconomics.com/calendar?c={API_KEY}"

response = requests.get(url)

events = response.json()

for event in events:
    importance = event.get("Importance", "")

    if importance in ["2", "3", "Medium", "High"]:

        print("=" * 60)

        print("Time:", event.get("Date"))
        print("Currency:", event.get("Currency"))
        print("Event:", event.get("Event"))
        print("Impact:", importance)
        print("Forecast:", event.get("Forecast"))
        print("Previous:", event.get("Previous"))