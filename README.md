# Hand Gesture Recognition using MediaPipe with Text-to-Speech

This project implements a **real-time hand gesture recognition system** using **MediaPipe and OpenCV**, with **Text-to-Speech (TTS)** functionality. Detected hand gestures are displayed on the screen and spoken aloud using the `pyttsx3` library.



---

## 📌 Project Overview

* Uses a webcam to capture live video
* Detects a **single hand** using MediaPipe Hands
* Identifies hand gestures based on **finger count and finger positions**
* Converts the detected gesture into **speech output**
* Avoids repeated speech using a **cooldown mechanism**

---

---

## 📂 Project Structure

```
Hand_Gestures-Media-Pipe/
│
├── hand_gesture_tts.py     # Hand gesture recognition with Text-to-Speech
└── README.md
```

---

## 🛠️ Technologies Used

* Python 3.x
* MediaPipe
* OpenCV
* pyttsx3 (Text-to-Speech)

---

## 📦 Installation

Install the required dependencies using pip:

```
pip install opencv-python mediapipe pyttsx3
```

---

## ▶️ How to Run the Project

```
python hand_gesture_tts.py
```

### Instructions

* Ensure your webcam is connected
* Show your hand clearly in front of the camera
* Perform any supported gesture
* The detected gesture will be **displayed on the screen and spoken aloud**
* Press **`q`** to exit the program

---

## 🧠 Working Principle

* MediaPipe detects **21 hand landmarks** in real time
* Finger tips are compared with their corresponding lower joints
* Based on the number and position of raised fingers, a gesture is identified
* The detected gesture is converted into speech using **pyttsx3**
* A cooldown timer prevents repeated speech for the same gesture

---

## 🎯 Applications

* Human–Computer Interaction (HCI)
* Assistive technology
* Sign language basics demonstration
* Computer vision learning project


---

