import time
import traceback

import schedule

from config import SCHEDULE_TIME
from main import run


def job():
    try:
        run()
    except Exception:
        traceback.print_exc()


def start():
    schedule.every().day.at(SCHEDULE_TIME).do(job)
    print(f"Agendado para todo dia às {SCHEDULE_TIME}.", flush=True)
    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    start()
