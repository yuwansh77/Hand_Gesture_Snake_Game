import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("ERROR: Camera not opening")


direction = "RIGHT"

def get_hand_direction():
    global direction

    ret, frame = cap.read()
    if not ret:
        return direction

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            index_tip = hand.landmark[8]
            x, y = index_tip.x, index_tip.y

            if y < 0.3:
                direction = "UP"
            elif y > 0.7:
                direction = "DOWN"
            elif x < 0.3:
                direction = "RIGHT"
            elif x > 0.7:
                direction = "LEFT"

            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Hand Controller", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        pass

    return direction

def release_camera():
    cap.release()
    cv2.destroyAllWindows()
