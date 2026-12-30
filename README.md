# AI VisionGuard
### Real-Time Computer Vision Security System

AI VisionGuard is an AI-powered security prototype developed by Afnan using Python, YOLO11n, OpenCV, and Arduino.

The system detects people entering a virtual restricted zone and automatically activates a physical LED and buzzer alarm.

## Features

- Real-time person detection using YOLO11n
- Live webcam monitoring with OpenCV
- Virtual restricted-zone detection
- Three-frame confirmation to reduce brief false detections
- Arduino-controlled flashing LED and buzzer
- Automatic alarm activation and deactivation
- Timestamped intrusion event logging

## Technologies

- Python
- Ultralytics YOLO11n
- OpenCV
- Arduino Uno
- PySerial
- CSV event logging

## How It Works

1. A webcam captures live video.
2. YOLO11n detects people in each frame.
3. Python checks whether a detected person's bounding-box center enters the restricted zone.
4. After three consecutive intrusion detections, Python sends a command to Arduino.
5. Arduino activates the flashing LED and buzzer.
6. When the zone is clear, the alarm stops.
7. Intrusion events are recorded in a CSV file.

## Preliminary Testing

Nine testing scenarios were completed, including:

- Empty-room monitoring
- Detection outside and inside the restricted zone
- Reduced lighting
- Detection at 2–3 metres
- Multiple-person detection
- Household objects without people
- Partial visibility
- Rapid entry and exit

All nine scenarios produced the expected overall behavior, although occasional response delays of approximately 1–2 seconds were observed at longer distances.

These are preliminary functional tests, not a statistically validated accuracy measurement.

## Limitations

- Uses a pretrained YOLO11n model.
- Detection performance depends on lighting and camera positioning.
- The restricted-zone logic uses bounding-box centers rather than physical-world coordinates.
- Occasional response delays may occur.
- Additional testing is required to measure accuracy and false-positive rates.

## Future Improvements

- Improve detection speed and reliability
- Measure response latency quantitatively
- Evaluate performance across a larger test dataset
- Add configurable restricted zones
- Improve the user interface

## Project Status

Working prototype completed. Testing, documentation, and portfolio presentation are ongoing.

## Developer

Afnan

AI and computer vision enthusiast interested in developing practical intelligent systems.
