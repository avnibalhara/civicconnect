import joblib
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Sample training data
complaints = [
    "Garbage is not collected",
    "Dustbins are overflowing",
    "Road has a big pothole",
    "Street light is not working",
    "Water supply is stopped",
    "Drainage is blocked",
    "Garbage scattered everywhere",
    "Road is damaged",
    "Streetlight is broken",
    "Water leakage on road",
]

categories = [
    "Garbage", "Garbage",
    "Roads", "Streetlight",
    "Water", "Drainage",
    "Garbage", "Roads",
    "Streetlight", "Water",
]

# Create and train the model
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(complaints, categories)

# Save the trained model
MODEL_DIR = Path(__file__).resolve().parent / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "complaint_model.pkl"

joblib.dump(model, MODEL_PATH)

print("Model trained and saved successfully!")