from flask import Flask, request, jsonify
from flask_cors import CORS

from utils.image_utils import decode_base64_image
from vision.hand_detector import detect_landmarks
from recognition.gesture_engine import recognize

app = Flask(__name__)
CORS(app)


@app.route("/predict", methods=["POST"])
def predict():

    try:
        image_data = request.json.get("image")

        frame = decode_base64_image(image_data)

        if frame is None:
            return jsonify({"result": "Frame Error", "landmarks": 0})

        landmarks = detect_landmarks(frame)

        if landmarks is None:
            return jsonify({"result": "No Hand", "landmarks": 0})

        label = recognize(landmarks)

        return jsonify({
            "result": label,
            "landmarks": len(landmarks)
        })

    except Exception as e:
        print("Backend Error:", e)
        return jsonify({"result": "Backend Error", "landmarks": 0})


if __name__ == "__main__":
    app.run(debug=True)