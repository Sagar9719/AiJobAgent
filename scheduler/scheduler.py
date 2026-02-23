from apscheduler.schedulers.blocking import BlockingScheduler
from main import main

def start_scheduler():
    scheduler = BlockingScheduler()

    scheduler.add_job(main, "interval", hours=6)
    print("Agent scheduler started. Running every 6 hours...")
    scheduler.start()

if __name__ == "__main__":
    start_scheduler()
