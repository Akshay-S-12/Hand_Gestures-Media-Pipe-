
import mediapipe as mp
import cv2
import pyttsx3
import time

# ---------- TEXT TO SPEECH ----------
txt_sp = pyttsx3.init()
voices = txt_sp.getProperty('voices')
txt_sp.setProperty('voice', voices[1].id)
txt_sp.setProperty('volume', 0.9)

prev_gesture = ""
last_spoken_time = 0
cooldown = 2   # seconds

# ---------- HAND SETUP ----------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
data = mp_hands.Hands(max_num_hands=1)

video = cv2.VideoCapture(0)
tip_ids = [4, 8, 12, 16, 20]

while True:
    suc, img = video.read()
    img1 = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = data.process(img1)

    lmlist = []
    gesture = "None"

    if result.multi_hand_landmarks:
        for handlms in result.multi_hand_landmarks:
            for id, lm in enumerate(handlms.landmark):
                lmlist.append([id, lm.x, lm.y])

            if len(lmlist) == 21:
                fingercount = []

                # Thumb
                fingercount.append(1 if lmlist[4][1] > lmlist[3][1] else 0)

                # Other fingers
                for i in range(1, 5):
                    fingercount.append(
                        1 if lmlist[tip_ids[i]][2] < lmlist[tip_ids[i]-2][2] else 0
                    )

                total = fingercount.count(1)

                # Gestures
                if total == 0:
                    gesture = "Fist"
                elif total == 1 and fingercount[1] == 1:
                    gesture = "One"
                elif total == 2 and fingercount[1] == 1 and fingercount[2] == 1:
                    gesture = "Two"
                elif total == 3:
                    gesture = "Three"
                elif total == 4:
                    gesture = "Four"
                elif total == 5:
                    gesture = "Five"
                elif fingercount[0] == 1 and total == 1:
                    gesture = "Thumbs Up"
                elif fingercount[1] == 1 and fingercount[2] == 1 and total == 2:
                    gesture = "Peace"

                # ---------- SPEAK LOGIC ----------
                current_time = time.time()
                if (gesture != prev_gesture and
                    gesture != "None" and
                    current_time - last_spoken_time > cooldown):

                    txt_sp.say(gesture)
                    txt_sp.runAndWait()

                    prev_gesture = gesture
                    last_spoken_time = current_time

                cv2.putText(img, "Gesture: " + gesture, (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            mp_draw.draw_landmarks(img, handlms, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Gesture to Speech", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
