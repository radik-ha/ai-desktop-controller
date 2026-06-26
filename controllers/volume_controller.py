import cv2
import math
import numpy as np

from pygame import mixer
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# -----------------------------
# Audio Setup
# -----------------------------
mixer.init()
mixer.music.load("assets/audio/audio.mpeg")   # Change path if needed

audio_played = False

# -----------------------------
# System Volume Setup
# -----------------------------
devices = AudioUtilities.GetSpeakers()

interface = devices.Activate(
    IAudioEndpointVolume._iid_,
    CLSCTX_ALL,
    None
)

volume = cast(interface, POINTER(IAudioEndpointVolume))

vol_range = volume.GetVolumeRange()
min_vol = vol_range[0]
max_vol = vol_range[1]


def control_volume(frame, hand_landmarks):
    global audio_played

    h, w, _ = frame.shape

    # Thumb tip
    thumb = hand_landmarks.landmark[4]

    # Index finger tip
    index = hand_landmarks.landmark[8]

    x1, y1 = int(thumb.x * w), int(thumb.y * h)
    x2, y2 = int(index.x * w), int(index.y * h)

    # Draw circles
    cv2.circle(frame, (x1, y1), 10, (255, 0, 255), -1)
    cv2.circle(frame, (x2, y2), 10, (255, 0, 255), -1)

    # Draw line
    cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)

    # Distance
    length = math.hypot(x2 - x1, y2 - y1)

    # -----------------------------
    # Play Audio
    # -----------------------------
    if length < 40 and not audio_played:

        mixer.music.play()

        audio_played = True

        cv2.circle(
            frame,
            ((x1 + x2) // 2, (y1 + y2) // 2),
            15,
            (0, 0, 255),
            -1
        )

    elif length >= 40:
        audio_played = False

    # -----------------------------
    # Volume Control
    # -----------------------------
    vol = np.interp(
        length,
        [30, 250],
        [min_vol, max_vol]
    )

    volume.SetMasterVolumeLevel(vol, None)

    vol_percent = np.interp(
        length,
        [30, 250],
        [0, 100]
    )

    bar = np.interp(
        length,
        [30, 250],
        [400, 150]
    )

    # Volume Bar
    cv2.rectangle(
        frame,
        (50, 150),
        (85, 400),
        (255, 0, 0),
        3
    )

    cv2.rectangle(
        frame,
        (50, int(bar)),
        (85, 400),
        (255, 0, 0),
        cv2.FILLED
    )

    # Volume Percentage
    cv2.putText(
        frame,
        f"Volume: {int(vol_percent)}%",
        (20, 440),
        cv2.FONT_HERSHEY_TRIPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    return frame