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

    boxes = r.boxes

    if boxes.id is not None:

        ids = boxes.id.int().cpu().tolist()
        classes = boxes.cls.int().cpu().tolist()

        for obj_id, cls in zip(ids, classes):

            label = model.names[cls]

            print(label, obj_id)

    cv2.imshow("Tracking", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cv2.destroyAllWindows()