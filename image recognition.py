from ultralytics import YOLO
import cv2

#yolov8m.pt"
model = YOLO("yolov8m.pt")


cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture("xxx.mp4")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    results = model(frame)

    annotated_frame = results[0].plot()

    cv2.imshow("Object detection (Exit with q key)", annotated_frame)

    # qキーで終了
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()