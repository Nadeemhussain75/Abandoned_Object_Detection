from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

results = model.track(

    source="videos/test.mp4",

    tracker="bytetrack.yaml",

    persist=True,

    show=True

)