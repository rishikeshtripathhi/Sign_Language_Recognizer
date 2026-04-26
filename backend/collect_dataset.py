import cv2
import mediapipe as mp
import csv
import os

LABEL = "A"  # CHANGE THIS FOR EACH GESTURE
DATASET_PATH = "../dataset/gestures.csv"

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7
)

cap = cv2.VideoCapture(0)

# Create CSV file if not exists
file_exists = os.path.isfile(DATASET_PATH)

with open(DATASET_PATH, mode="a", newline="") as f:
    writer = csv.writer(f)

    if not file_exists:
        header = []
        for i in range(21):
            header.extend([f"x{i}", f"y{i}", f"z{i}"])
        header.append("label")
        writer.writerow(header)

    print("Collecting data for label:", LABEL)
    print("Press 's' to save frame, 'q' to quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        if result.multi_hand_landmarks:
            hand = result.multi_hand_landmarks[0]
            landmarks = []

            for lm in hand.landmark:
                landmarks.extend([lm.x, lm.y, lm.z])

            cv2.putText(frame, f"Label: {LABEL}", (10, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            cv2.imshow("Dataset Collection", frame)

            key = cv2.waitKey(1)
            if key == ord("s"):
                writer.writerow(landmarks + [LABEL])
                print("Saved sample")
            elif key == ord("q"):
                break
        else:
            cv2.imshow("Dataset Collection", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

cap.release()
cv2.destroyAllWindows()
