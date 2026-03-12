import cv2
import mediapipe as mp
import pyautogui
import numpy as np

# Screen size
screen_width, screen_height = pyautogui.size()

# Mediapipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

prev_x, prev_y = 0, 0
smoothening = 5


def count_fingers(hand_landmarks):
    finger_tips = [4, 8, 12, 16, 20]
    fingers = []

    # Thumb
    if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for tip in finger_tips[1:]:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return sum(fingers)


while cap.isOpened():

    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb_frame)

    gesture = "None"

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            fingers = count_fingers(hand_landmarks)

            # Mouse movement using index finger
            index = hand_landmarks.landmark[8]

            x = int(index.x * screen_width)
            y = int(index.y * screen_height)

            curr_x = prev_x + (x - prev_x) / smoothening
            curr_y = prev_y + (y - prev_y) / smoothening

            pyautogui.moveTo(curr_x, curr_y)

            prev_x, prev_y = curr_x, curr_y

            # Gesture detection
            if fingers == 0:
                gesture = "Fist"

            elif fingers == 1:
                gesture = "Scroll Up"
                pyautogui.scroll(200)

            elif fingers == 2:
                gesture = "Scroll Down"
                pyautogui.scroll(-200)

            elif fingers == 5:
                gesture = "Mouse Control"

            thumb = hand_landmarks.landmark[4]
            index = hand_landmarks.landmark[8]

            distance = np.hypot(
                thumb.x - index.x,
                thumb.y - index.y
            )

            # Draw line between thumb and index
            h, w, _ = frame.shape
            x1, y1 = int(thumb.x * w), int(thumb.y * h)
            x2, y2 = int(index.x * w), int(index.y * h)

            cv2.line(frame, (x1, y1), (x2, y2), (255,0,0), 2)

            if distance < 0.04:
                gesture = "Click"
                pyautogui.click()
                pyautogui.sleep(0.3)

        cv2.putText(
            frame,
            f"Gesture: {gesture}",
            (10, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    cv2.imshow("Gesture Control System", frame)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()