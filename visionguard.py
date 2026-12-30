import serial
import time
import cv2
import csv
from datetime import datetime
from ultralytics import YOLO
def log_event(event_type):
    with open("visionguard_events.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now().isoformat(timespec="seconds"), event_type])
model = YOLO("yolo11n.pt")

print("AI VisionGuard loaded successfully!")

import cv2
arduino = serial.Serial("COM7", 9600, timeout=1)
time.sleep(2)
arduino.write(b"0")

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
last_intrusion = False
intrusion_frames = 0
try: 
 while True:
    success, frame = camera.read()

    if not success:
        print("Failed to read camera frame.")
        break

    results = model.predict(frame, classes=[0], conf=0.5, imgsz=320, verbose=False)

    annotated_frame = results[0].plot()
    height, width = frame.shape[:2]

    zone_left = width // 3
    zone_top = height // 3
    zone_right = 2 * width // 3
    zone_bottom = 2 * height // 3

    intrusion = False

    for box in results[0].boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        center_x = (x1 + x2) // 2
        center_y = (y1 + y2) // 2

        if zone_left <= center_x <= zone_right and zone_top <= center_y <= zone_bottom:
            intrusion = True

    if intrusion:
        intrusion_frames += 1
    else:
        intrusion_frames = 0

    intrusion = intrusion_frames >= 3

    if intrusion:
        cv2.putText(
            annotated_frame,
            "WARNING: RESTRICTED ZONE!",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

    if intrusion != last_intrusion:
            if intrusion:
                arduino.write(b"1")
                log_event("INTRUSION_START")
            else:
                arduino.write(b"0")
                log_event("INTRUSION_END")

            last_intrusion = intrusion
            height, width = annotated_frame.shape[:2]

    cv2.rectangle(
        annotated_frame,
        (width // 3, height // 3),
        (2 * width // 3, 2 * height // 3),
        (0, 0, 255),
        2
    )

    cv2.imshow("AI VisionGuard Camera", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
except KeyboardInterrupt:
    print("AI VisionGuard stopped.")

finally:
    try:
        arduino.write(b"0")
        time.sleep(0.2)
    finally:
        camera.release()
        cv2.destroyAllWindows()
        arduino.close()