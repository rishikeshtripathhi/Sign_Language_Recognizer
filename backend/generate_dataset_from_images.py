import cv2
import mediapipe as mp
import os
import csv

DATASET_DIR = "../dataset/raw_images"
OUTPUT_CSV = "../dataset/gestures.csv"

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=True,
    max_num_hands=1,
    min_detection_confidence=0.7
)

with open(OUTPUT_CSV, mode="w", newline="") as f:
    writer = csv.writer(f)

    header = []
    for i in range(21):
        header.extend([f"x{i}", f"y{i}", f"z{i}"])
    header.append("label")
    writer.writerow(header)

    for label in os.listdir(DATASET_DIR):

        label_path = os.path.join(DATASET_DIR, label)

        if not os.path.isdir(label_path):
            continue

        print("Processing:", label)

        for img_name in os.listdir(label_path):

            img_path = os.path.join(label_path, img_name)

            img = cv2.imread(img_path)

            if img is None:
                continue

            rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            result = hands.process(rgb)

            if not result.multi_hand_landmarks:
                continue

            landmarks = []

            for lm in result.multi_hand_landmarks[0].landmark:
                landmarks.extend([lm.x, lm.y, lm.z])

            writer.writerow(landmarks + [label])

print("Dataset generation complete.")