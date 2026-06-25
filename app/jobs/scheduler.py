from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from app.jobs.tasks import send_daily_confirmations_task

scheduler = BackgroundScheduler(timezone="Europe/Samara")
def start_scheduler():
    scheduler.add_job(
        send_daily_confirmations_task,
        trigger=CronTrigger(hour=18, minute=17, timezone="Europe/Samara"),
        id="daily_confirmations",
        replace_existing=True
    )
    scheduler.start()

def stop_scheduler():
    scheduler.shutdown()