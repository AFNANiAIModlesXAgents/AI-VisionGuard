# AI VisionGuard: Technical Testing Report

## 1. Project Overview

AI VisionGuard is a real-time computer vision security prototype developed using Python, YOLO11n, OpenCV, and Arduino.

The system detects people entering a restricted area and automatically activates a physical LED and buzzer alarm.

## 2. Testing Results

| Test | Scenario | Result |
|---|---|---|
| 1 | Empty room for 30 seconds | Passed |
| 2 | Person outside restricted zone | Passed |
| 3 | Person inside restricted zone | Passed |
| 4 | Reduced lighting | Passed |
| 5 | Detection at 2–3 metres | Passed with occasional delay |
| 6 | Multiple people | Passed |
| 7 | Household objects without people | Passed |
| 8 | Partially visible person | Passed |
| 9 | Five rapid entry-and-exit trials | Passed |

## 3. Observed Limitations

- Occasional response delays of approximately 1–2 seconds at longer distances.
- The system uses a pretrained YOLO11n model.
- Detection depends on camera positioning and lighting.
- Testing has been limited to controlled scenarios.
- A larger dataset is required to measure accuracy and false-positive rates reliably.

## 4. Technical Features

- Real-time person detection
- Virtual restricted-zone monitoring
- Three-frame intrusion confirmation
- Arduino-controlled LED and buzzer
- Automatic alarm activation and deactivation
- CSV event logging

## 5. Conclusion

AI VisionGuard successfully completed nine preliminary testing scenarios.

The results demonstrate that computer vision can be integrated with physical electronics to create an automated monitoring prototype.

Future improvements will focus on reducing response delays, measuring detection accuracy, and evaluating reliability under more challenging conditions.