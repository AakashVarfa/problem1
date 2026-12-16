
import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math
import time

# Screen dimensions
screen_width, screen_height = pyautogui.size()

# Mouse settings
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Webcam setup
cap = cv2.VideoCapture(0)

# Cursor smoothing
smoothening = 5
prev_x, prev_y = 0, 0
curr_x, curr_y = 0, 0

# Gesture tracking
left_pinch_active = False
right_pinch_active = False

last_scroll_y = None
last_click_time = 0
last_double_time = 0
last_scroll_time = 0

# Calculate distance between two landmarks
def distance(p1, p2):
    return math.hypot(
        p1.x - p2.x,
        p1.y - p2.y
    )

while cap.isOpened():

    success, frame = cap.read()

    if not success:
        break

    # Mirror webcam
    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(
        frame, cv2.COLOR_BGR2RGB
    )

    # Detect hand
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            lm = hand_landmarks.landmark

            # Draw all 21 landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Landmark positions
            index_tip = lm[8]
            middle_tip = lm[12]
            ring_tip = lm[16]
            pinky_tip = lm[20]

            thumb_tip = lm[4]

            index_pip = lm[6]
            middle_pip = lm[10]
            ring_pip = lm[14]
            pinky_pip = lm[18]

            # Detect fingers up
            index_up = index_tip.y < index_pip.y
            middle_up = middle_tip.y < middle_pip.y
            ring_up = ring_tip.y < ring_pip.y
            pinky_up = pinky_tip.y < pinky_pip.y

            # --------------------------------
            # 1. CURSOR MOVEMENT
            # --------------------------------

            if index_up and not middle_up:

                # Convert webcam coordinates
                # into screen coordinates
                x = np.interp(
                    index_tip.x,
                    [0.1, 0.9],
                    [0, screen_width]
                )

                y = np.interp(
                    index_tip.y,
                    [0.1, 0.9],
                    [0, screen_height]
                )

                # Smooth cursor movement
                curr_x = prev_x + (
                    x - prev_x
                ) / smoothening

                curr_y = prev_y + (
                    y - prev_y
                ) / smoothening

                pyautogui.moveTo(
                    int(curr_x),
                    int(curr_y)
                )

                prev_x = curr_x
                prev_y = curr_y

            # --------------------------------
            # 2. SINGLE CLICK
            # Thumb + Index finger pinch
            # --------------------------------

            index_pinch = distance(
                thumb_tip, index_tip
            ) < 0.045

            middle_pinch = distance(
                thumb_tip, middle_tip
            ) < 0.045

            now = time.time()

            if index_pinch and not left_pinch_active:

                if now - last_click_time > 0.4:

                    pyautogui.click()
                    last_click_time = now

                left_pinch_active = True

            elif not index_pinch:
                left_pinch_active = False

            # --------------------------------
            # 3. DOUBLE CLICK
            # Thumb + Middle finger pinch
            # --------------------------------

            if middle_pinch and not right_pinch_active:

                if now - last_double_time > 0.5:

                    pyautogui.doubleClick()
                    last_double_time = now

                right_pinch_active = True

            elif not middle_pinch:
                right_pinch_active = False

            # --------------------------------
            # 4. SCROLLING
            # Index + Middle fingers up
            # --------------------------------

            scroll_gesture = (
                index_up
                and middle_up
                and not ring_up
                and not pinky_up
                and not index_pinch
                and not middle_pinch
            )

            if scroll_gesture:

                current_y = (
                    index_tip.y + middle_tip.y
                ) / 2

                if last_scroll_y is not None:

                    movement = last_scroll_y - current_y

                    if abs(movement) > 0.025:

                        if now - last_scroll_time > 0.08:

                            scroll_amount = int(
                                movement * 100
                            )

                            pyautogui.scroll(
                                scroll_amount
                            )

                            last_scroll_time = now

                last_scroll_y = current_y

            else:
                last_scroll_y = None

            # Display gesture status
            if scroll_gesture:
                status = "SCROLL"
            elif index_pinch:
                status = "LEFT CLICK"
            elif middle_pinch:
                status = "DOUBLE CLICK"
            elif index_up and not middle_up:
                status = "MOVING CURSOR"
            else:
                status = "READY"

            cv2.putText(
                frame,
                status,
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

    else:
        cv2.putText(
            frame,
            "Hand not detected",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

        last_scroll_y = None

    # Display webcam
    cv2.imshow(
        "AI Virtual Mouse",
        frame
    )

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
hands.close()
cv2.destroyAllWindows()
