import cv2
import mediapipe as mp
import ctypes
import os
from collections import deque

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_face_detection = mp.solutions.face_detection

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

face_detection = mp_face_detection.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.5
)

SONG_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets",
    "foto-blur.mp3"
)

music_playing = False

def play_music():
    global music_playing
    if music_playing:
        return
    ctypes.windll.winmm.mciSendStringW('close bgmusic', None, 0, 0)
    ctypes.windll.winmm.mciSendStringW(f'open "{SONG_PATH}" type mpegvideo alias bgmusic', None, 0, 0)
    ctypes.windll.winmm.mciSendStringW('play bgmusic', None, 0, 0)
    music_playing = True

def stop_music():
    global music_playing
    ctypes.windll.winmm.mciSendStringW('stop bgmusic', None, 0, 0)
    ctypes.windll.winmm.mciSendStringW('close bgmusic', None, 0, 0)
    music_playing = False

def is_music_active():
    buf = ctypes.create_unicode_buffer(255)
    ctypes.windll.winmm.mciSendStringW('status bgmusic mode', buf, 254, 0)
    return buf.value == 'playing'

def finger_up(tip, pip, landmarks):
    return landmarks[tip].y < landmarks[pip].y

def is_peace(landmarks):
    index_up = finger_up(8, 6, landmarks)
    middle_up = finger_up(12, 10, landmarks)
    ring_up = finger_up(16, 14, landmarks)
    pinky_up = finger_up(20, 18, landmarks)
    return index_up and middle_up and not ring_up and not pinky_up

def is_open_palm(landmarks):
    index_up = finger_up(8, 6, landmarks)
    middle_up = finger_up(12, 10, landmarks)
    ring_up = finger_up(16, 14, landmarks)
    pinky_up = finger_up(20, 18, landmarks)
    thumb_up = abs(landmarks[4].x - landmarks[3].x) > 0.02
    return index_up and middle_up and ring_up and pinky_up and thumb_up

wrist_x_history = deque(maxlen=15)
MIN_DIRECTION_CHANGES = 3
MIN_MOVEMENT_THRESHOLD = 0.02

def detect_wave(landmarks):
    if not is_open_palm(landmarks):
        wrist_x_history.clear()
        return False

    wrist_x = landmarks[0].x
    wrist_x_history.append(wrist_x)

    if len(wrist_x_history) < 5:
        return False

    direction_changes = 0
    history_list = list(wrist_x_history)

    for i in range(2, len(history_list)):
        prev_diff = history_list[i - 1] - history_list[i - 2]
        curr_diff = history_list[i] - history_list[i - 1]

        if abs(prev_diff) < MIN_MOVEMENT_THRESHOLD or abs(curr_diff) < MIN_MOVEMENT_THRESHOLD:
            continue

        if (prev_diff > 0 and curr_diff < 0) or (prev_diff < 0 and curr_diff > 0):
            direction_changes += 1

    return direction_changes >= MIN_DIRECTION_CHANGES

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    hand_result = hands.process(rgb)
    face_result = face_detection.process(rgb)

    peace_detected = False
    wave_detected = False
    face_detected = False

    if face_result.detections:
        face_detected = True

    if hand_result.multi_hand_landmarks:
        for hand_landmarks in hand_result.multi_hand_landmarks:
            if is_peace(hand_landmarks.landmark):
                peace_detected = True
            if detect_wave(hand_landmarks.landmark):
                wave_detected = True

    if peace_detected:
        frame = cv2.GaussianBlur(frame, (61, 61), 0)

    if face_detected and wave_detected:
        if not music_playing or not is_music_active():
            music_playing = False
            play_music()

    if hand_result.multi_hand_landmarks:
        for hand_landmarks in hand_result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                mp_drawing.DrawingSpec(color=(0, 255, 255), thickness=2, circle_radius=4),
                mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2, circle_radius=2)
            )

    cv2.imshow("Peace Blur", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

stop_music()
cap.release()
cv2.destroyAllWindows()
