import cv2

cap = cv2.VideoCapture("videos/test.mp4")

print("Opened:", cap.isOpened())

ret, frame = cap.read()

print("First frame:", ret)

cap.release()