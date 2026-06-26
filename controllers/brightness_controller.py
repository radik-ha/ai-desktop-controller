import cv2
import math
import numpy as np
import screen_brightness_control as sbc

_last_brightness = -1

def brightness_control(frame, hand_landmarks):
    global _last_brightness

    h, w, _ = frame.shape

    # Thumb tip
    thumb = hand_landmarks.landmark[4]

    # Middle finger tip
    middle = hand_landmarks.landmark[12]

    # Coordinates
    x1, y1 = int(thumb.x * w), int(thumb.y * h)
    x2, y2 = int(middle.x * w), int(middle.y * h)

    # Draw points
    cv2.circle(frame, (x1, y1), 10, (255, 0, 255), -1)
    cv2.circle(frame, (x2, y2), 10, (255, 0, 255), -1)

    # Draw line
    cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 255), 3)

    # Distance
    length = math.hypot(x2 - x1, y2 - y1)

    # Brightness (0–100%)
    brightness = int(np.interp(length, [30, 250], [0, 100]))

    # Update only if changed
    if abs(brightness - _last_brightness) >= 2:
        sbc.set_brightness(brightness)
        _last_brightness = brightness

    # Brightness bar
    bar = np.interp(length, [30, 250], [400, 150])

    cv2.rectangle(frame, (550, 150), (585, 400), (255, 255, 255), 3)

    cv2.rectangle(
        frame,
        (550, int(bar)),
        (585, 400),
        (0, 255, 255),
        cv2.FILLED
    )

    # Brightness percentage
    cv2.putText(
        frame,
        f"Brightness: {brightness}%",
        (320, 440),
        cv2.FONT_HERSHEY_TRIPLEX,
        0.8,
        (0, 255, 255),
        2
    )

    return frame