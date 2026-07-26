import schedule
import time
from fetch_headline import fetch_forex_news

def job():
    print("Checking for new Forex news...")
    fetch_forex_news()

schedule.every(2).minutes.do(job)

print("Forex AI Assistant is running...")

job()

while True:
    schedule.run_pending()
    time.sleep(1)