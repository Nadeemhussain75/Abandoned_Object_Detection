import csv
import os
from datetime import datetime

CSV_FILE = "incidents.csv"


def log_incident():

    exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, "a", newline="") as f:

        writer = csv.writer(f)

        if not exists:

            writer.writerow(

                [

                    "Date",

                    "Time",

                    "Image"

                ]

            )

        now = datetime.now()

        writer.writerow(

            [

                now.strftime("%Y-%m-%d"),

                now.strftime("%H:%M:%S"),

                "alerts/alert.jpg"

            ]

        )