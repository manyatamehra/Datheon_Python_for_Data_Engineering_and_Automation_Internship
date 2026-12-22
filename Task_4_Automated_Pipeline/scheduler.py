
import schedule
import time
import logging

from main import run_pipeline


logger = logging.getLogger(__name__)


def scheduled_job():

    print("\nScheduled pipeline execution started...")

    logger.info("Scheduled execution triggered")

    try:
        run_pipeline()

    except Exception as error:
        print("Scheduled pipeline failed:", error)
        logger.error("Scheduled execution failed: %s", error)


# Schedule the pipeline to run every day at 09:00 AM
schedule.every().day.at("09:00").do(scheduled_job)


print("Pipeline scheduler is running...")
print("Next scheduled execution:", schedule.next_run())


while True:

    schedule.run_pending()

    time.sleep(1)
