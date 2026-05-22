import schedule
import time

from main import main
from src.logger import logger


def run_scheduler():
    """
    Run the web scraping pipeline every day at a fixed time.
    """

    schedule.every().day.at("09:00").do(main)

    logger.info("Scheduler started.")
    logger.info("Pipeline scheduled to run every day at 09:00.")

    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    run_scheduler()