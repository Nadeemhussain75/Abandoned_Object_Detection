from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

results = model.track(
    source="videos/test.mp4",
    tracker="bytetrack.yaml",
    persist=True,
    stream=True,
    verbose=False
)

for r in results:

    frame = r.plot()

    print("Frame received")

    cv2.imshow("Tracking", frame)

    if r.boxes.id is not None:
        print("IDs found:", r.boxes.id)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cv2.destroyAllWindows()