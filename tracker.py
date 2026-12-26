import csv
import time
from datetime import datetime

import pygetwindow as gw

from config import INTERVAL, LOG_FILE
from sorter import clean, sort


def track():
    print("NarratOr is watching. Press Ctrl+C to stop.")
    with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
        log = csv.writer(f)
        log.writerow(["time", "category", "title", "seconds"])
        try:
            while True:
                raw = gw.getActiveWindowTitle() or "Desktop"
                title = clean(raw)
                category = "mystery" if title == "Private window" else sort(title)
                log.writerow([datetime.now().strftime("%H:%M"), category, title, INTERVAL])
                f.flush()
                time.sleep(INTERVAL)
        except KeyboardInterrupt:
            print("\nThe expedition is over.")
