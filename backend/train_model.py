import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import joblib

# load dataset
df = pd.read_csv("../dataset/gestures.csv")

# split features and labels
X = df.drop("label", axis=1)
y = df["label"]

# encode labels
encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

# split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42
)

# train model
model = RandomForestClassifier(n_estimators=200)
model.fit(X_train, y_train)

# evaluate
pred = model.predict(X_test)
acc = accuracy_score(y_test, pred)

print("Accuracy:", acc)

# save model
joblib.dump(model, "gesture_model.pkl")
joblib.dump(encoder, "label_encoder.pkl")

print("Model saved successfully.")