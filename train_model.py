
import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load dataset
data = pd.read_csv("dataset.csv")

# Clean disease labels
data["Disease"] = data["Disease"].astype(str).str.strip()

# Identify symptom columns
symptom_columns = [
    c for c in data.columns if c.startswith("Symptom_")
]

# Clean symptom values
for col in symptom_columns:
    data[col] = (
        data[col]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.lower()
    )

# Create unique symptom features
symptom_list = sorted({
    symptom
    for col in symptom_columns
    for symptom in data[col]
    if symptom and symptom != "nan"
})

# Convert symptoms into binary features
X = pd.DataFrame(
    0, index=data.index, columns=symptom_list
)

for col in symptom_columns:
    for index, symptom in data[col].items():
        if symptom in X.columns:
            X.at[index, symptom] = 1

y = data["Disease"]

# Remove exact duplicate symptom-disease records
combined = X.copy()
combined["Disease"] = y

combined = combined.drop_duplicates()

X = combined.drop(columns=["Disease"])
y = combined["Disease"]

print("Unique records:", len(X))
print("Unique diseases:", y.nunique())
print("Unique symptoms:", len(symptom_list))

# Split AFTER removing duplicates
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Train model
model = RandomForestClassifier(
    n_estimators=500,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nMODEL EVALUATION")
print("----------------")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_test, predictions, zero_division=0
))

# Create model directory
os.makedirs("ML_Model", exist_ok=True)

# Save model
joblib.dump(
    {
        "model": model,
        "symptoms": symptom_list
    },
    "ML_Model/disease_model.pkl"
)

print("\nCorrected model saved successfully!")

