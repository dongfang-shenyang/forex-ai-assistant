from analyze_news import analyze_news
from send_whatsapp import send_whatsapp
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")

keywords = (
    "forex OR USD OR EUR OR GBP OR JPY OR "
    "Federal Reserve OR FOMC OR CPI OR Inflation OR "
    "Non-Farm Payrolls OR NFP OR ECB OR "
    "Bank of England OR BOE OR "
    "Bank of Japan OR BOJ OR "
    "Gold OR XAUUSD"
)


def fetch_forex_news():

    URL = (
        "https://newsapi.org/v2/everything?"
        f"q={keywords}"
        "&language=en"
        "&sortBy=publishedAt"
        "&pageSize=20"
        f"&apiKey={API_KEY}"
    )

    # Load previously sent headlines
    try:
        with open("sent_news.json", "r") as file:
            sent_news = json.load(file)
    except:
        sent_news = []

    response = requests.get(URL)
    data = response.json()

    for article in data["articles"]:
        title = article["title"]
        source = article["source"]["name"]

        # Skip duplicates
        if title in sent_news:
            print(f"Already sent: {title}")
            continue

        print("=" * 80)
        print("Title:", title)

        analysis = analyze_news(title, source)

        if "NOT_RELEVANT" in analysis:
            print("Skipped")
            continue

        message = f"""🚨 FOREX AI ALERT

📰 {title}

{analysis}
"""

        send_whatsapp(message)

        # Save headline so it won't be sent again
        sent_news.append(title)

        with open("sent_news.json", "w") as file:
            json.dump(sent_news, file, indent=4)


# Allows this file to run directly
if __name__ == "__main__":
    fetch_forex_news()