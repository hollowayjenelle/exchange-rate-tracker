import schedule, time

from .exchangerate import exchange_rate

def run_scheduler():
    schedule.every().day.at("05:00").do(exchange_rate)
    print("Scheduler started; waiting for 05:00 daily run...")
    while True:
        schedule.run_pending()
        time.sleep(1)