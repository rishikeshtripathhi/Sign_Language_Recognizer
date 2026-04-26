import joblib
import numpy as np

model = joblib.load("gesture_model.pkl")
encoder = joblib.load("label_encoder.pkl")

def recognize(landmarks):

    features = np.array(landmarks).flatten().reshape(1, -1)

    prediction = model.predict(features)

    label = encoder.inverse_transform(prediction)[0]

    return label