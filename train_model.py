import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from feature_extraction import extract_features
import joblib
import os

df = pd.read_csv("dataset/urls.csv")

X = df['url'].apply(extract_features).tolist()
y = df['label']

model = RandomForestClassifier()
model.fit(X, y)

os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/phishing_model.pkl")

print("Model trained and saved successfully!")
