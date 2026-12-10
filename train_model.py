
import pandas as pd
import numpy as np
import re
import ipaddress
import joblib

from urllib.parse import urlparse
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# STEP 1: Load dataset

data = pd.read_csv("phishing_dataset.csv")

# STEP 2: Extract URL features

def extract_features(url):

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    domain = parsed.hostname or ""

    try:
        ipaddress.ip_address(domain)
        has_ip = 1
    except ValueError:
        has_ip = 0

    features = [
        len(url),
        url.count("."),
        url.count("-"),
        url.count("@"),
        1 if parsed.scheme == "https" else 0,
        has_ip,
        sum(word in url.lower() for word in
            ["login", "verify", "password",
             "banking", "account", "free"]),
        max(0, len(domain.split(".")) - 2)
    ]

    return features


# STEP 3: Prepare training data

X = np.array([
    extract_features(url)
    for url in data["url"]
])

y = data["label"]

# STEP 4: Split training and testing data

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.3,
    random_state=42,
    stratify=y
)

# STEP 5: Create AI model

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# STEP 6: Train AI model

print("Training PhishGuard AI...")

model.fit(X_train, y_train)

# STEP 7: Test model

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nMODEL TRAINING COMPLETED!")
print("Accuracy:", accuracy * 100, "%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

# STEP 8: Save model

joblib.dump(model, "phishing_model.pkl")

print("\nAI MODEL SAVED SUCCESSFULLY!")
