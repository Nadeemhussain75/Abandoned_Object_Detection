from ultralytics import YOLO
import cv2
import math
import time
import winsound
import threading
import os
from incident_logger import log_incident

# ----------------------------------
# Configuration
# ----------------------------------

DISTANCE_THRESHOLD = 50
ALARM_TIME = 5

# ----------------------------------
# Load YOLO Model
# ----------------------------------

model = YOLO("yolov8n.pt")

os.makedirs("alerts", exist_ok=True)

# ----------------------------------
# Variables
# ----------------------------------

last_person = None
bag_pos = None

bag_timer = {}
alerted = False


# ----------------------------------
# Alarm Function
# ----------------------------------

def play_alarm():

    for i in range(6):

        winsound.Beep(2500, 500)
        winsound.Beep(1200, 500)


# ----------------------------------
# Start ByteTrack
# ----------------------------------

results = model.track(

    source="videos/test.mp4",

    tracker="bytetrack.yaml",

    persist=True,

    stream=True,

    verbose=False

)

# ----------------------------------
# Processing Frames
# ----------------------------------

for r in results:

    frame = r.plot()

    boxes = r.boxes

    if boxes.id is not None:

        ids = boxes.id.int().cpu().tolist()

        classes = boxes.cls.int().cpu().tolist()

        coords = boxes.xyxy.cpu().tolist()

        for obj_id, cls, box in zip(

                ids,
                classes,
                coords

        ):

            label = model.names[cls]

            x1, y1, x2, y2 = map(int, box)

            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            # ------------------------

            if label == "person":

                last_person = (cx, cy)

            # ------------------------

            elif label == "backpack":

                bag_pos = (cx, cy)

    # ----------------------------------

    if last_person and bag_pos:

        px, py = last_person

        bx, by = bag_pos

        distance = math.sqrt(

            (px - bx) ** 2 +

            (py - by) ** 2

        )

        print("--------------------------------")
        print("Person :", last_person)
        print("Bag    :", bag_pos)
        print("Distance :", distance)

        # --------------------------

        cv2.line(

            frame,

            (px, py),

            (bx, by),

            (255, 0, 0),

            2

        )

        cv2.putText(

            frame,

            f"Distance:{int(distance)}",

            (bx, by),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            (255, 0, 0),

            2

        )

        # --------------------------

        if distance > DISTANCE_THRESHOLD:

            if 0 not in bag_timer:

                bag_timer[0] = time.time()

            elapsed = time.time() - bag_timer[0]

            print("Timer :", elapsed)

            cv2.putText(

                frame,

                f"Timer:{int(elapsed)}",

                (40, 40),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.8,

                (0, 0, 255),

                2

            )

            # ----------------------

            if elapsed > ALARM_TIME:

                cv2.putText(

                    frame,

                    "ABANDONED OBJECT",

                    (40, 90),

                    cv2.FONT_HERSHEY_SIMPLEX,

                    1,

                    (0, 0, 255),

                    3

                )

                if alerted is False:

                    alerted = True

                    print("🚨 ALARM TRIGGERED")

                    image_path = "alerts/alert.jpg"

                    cv2.imwrite(

                        image_path,

                        frame

                    )

                    log_incident()

                    threading.Thread(

                        target=play_alarm,

                        daemon=True

                    ).start()

        else:

            bag_timer.clear()

    # ----------------------------------

    cv2.imshow(

        "Abandoned Object Detection",

        frame

    )

    if cv2.waitKey(1) & 0xFF == 27:
        break


cv2.destroyAllWindows()