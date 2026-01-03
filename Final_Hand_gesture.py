import cv2
import mediapipe as mp
import numpy as np

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(1)  # OBS camera

prev_x, prev_y = None, None
canvas = None

color = (0, 0, 255)   # RED
thickness = 5

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    if canvas is None:
        canvas = np.zeros_like(frame)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    mode = "MOVE MODE"

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            lm = hand_landmarks.landmark

            index_up  = lm[8].y  < lm[6].y
            middle_up = lm[12].y < lm[10].y
            ring_up   = lm[16].y < lm[14].y
            pinky_up  = lm[20].y < lm[18].y

            # Clear canvas (fist)
            if not index_up and not middle_up and not ring_up and not pinky_up:
                canvas = np.zeros_like(frame)
                prev_x, prev_y = None, None
                mode = "CLEAR"
            else:
                if index_up and not middle_up:
                    mode = "DRAW MODE"
                elif index_up and middle_up:
                    mode = "MOVE MODE"

                x = int(lm[8].x * w)
                y = int(lm[8].y * h)

                if mode == "DRAW MODE":
                    if prev_x is None:
                        prev_x, prev_y = x, y
                    else:
                        cv2.line(canvas, (prev_x, prev_y), (x, y), color, thickness)
                        prev_x, prev_y = x, y
                else:
                    prev_x, prev_y = None, None

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    # -------- KEYBOARD CONTROLS --------
    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'):
        color = (0, 0, 255)   # Red
    elif key == ord('g'):
        color = (0, 255, 0)   # Green
    elif key == ord('b'):
        color = (255, 0, 0)   # Blue
    elif key == ord('+'):
        thickness += 1
    elif key == ord('-') and thickness > 1:
        thickness -= 1
    elif key == ord('q'):
        break

    frame = cv2.addWeighted(frame, 1, canvas, 1, 0)

    cv2.putText(frame, f"Mode: {mode}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"Thickness: {thickness}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Hand Gesture Drawing - Stable", frame)

cap.release()
cv2.destroyAllWindows()
