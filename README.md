# GestureDesk AI ✋🖥️

An AI-powered desktop automation system that uses **OpenCV**, **MediaPipe**, and **Computer Vision** to control your computer using real-time hand gestures.

The application detects hand landmarks through a webcam and allows users to control system volume and screen brightness without touching the keyboard or mouse.

---

## Features

- 🔊 Real-time System Volume Control
- 💡 Real-time Screen Brightness Control
- ✋ Hand Landmark Detection using MediaPipe
- 📷 Live Webcam Processing with OpenCV
- 🎯 Smooth Gesture Tracking
- 📊 On-screen Volume & Brightness Indicators
- ⚡ Fast and Lightweight
- 🖥️ Windows Desktop Support

---

## Technologies Used

- Python 3.11+
- OpenCV
- MediaPipe
- NumPy
- Pycaw
- Screen Brightness Control
- Pygame

---

## Project Structure

```
GestureDesk-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── controllers/
│   ├── __init__.py
│   ├── volume_controller.py
│   └── brightness_controller.py
│
├── assets/
│   └── audio/
│       └── audio.mpeg
│
├── tests/
│   └── test.py
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/GestureDesk-AI.git
```

### 2. Move into Project Folder

```bash
cd GestureDesk-AI
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Project

```bash
python app.py
```

---

## Hand Gestures

| Gesture | Function |
|----------|----------|
| 🤏 Thumb + Index Finger | Adjust System Volume |
| 🤏 Thumb + Middle Finger | Adjust Screen Brightness |

---

## Requirements

```
opencv-python
mediapipe
numpy
pycaw
comtypes
screen-brightness-control
pygame
```

---

## Future Improvements

- 🖱️ Virtual Mouse
- ⏯️ Media Player Controls
- 📸 Screenshot Gesture
- 🎤 Voice Feedback
- 🌙 Dark Mode Dashboard
- 👋 Multiple Gesture Recognition
- 🤖 AI Gesture Classification
- 🪟 Multi-Hand Support

---

## Learning Outcomes

Through this project, I learned:

- Computer Vision fundamentals
- Hand Landmark Detection
- Human-Computer Interaction
- OpenCV Image Processing
- MediaPipe Hand Tracking
- Windows System API Integration
- Real-Time Gesture Recognition
- Modular Python Project Development

---

## Author

**Rathika S**

---

## Acknowledgements

- OpenCV
- MediaPipe
- Pycaw
- Screen Brightness Control
- Pygame