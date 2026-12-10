
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

df = pd.read_csv("combined_dataset.csv")

features = ["RSSI", "Channel", "Frame Length", "Beacon Interval"]

for col in features:
    df[col] = pd.to_numeric(
        df[col].astype(str).str.extract(
            r"(-?\d+(?:\.\d+)?)"
        )[0],
        errors="coerce"
    )

df["Final Classification"] = df["Final Classification"].str.strip()

df = df.dropna(subset=features + ["Final Classification"])

X = df[features]
y = df["Final Classification"]

print("WIFI BEACON MACHINE LEARNING CLASSIFIER")
print("Total usable records:", len(df))
print("\nClassification Distribution:")
print(y.value_counts())

if y.nunique() < 2 or y.value_counts().min() < 2:
    raise SystemExit("Insufficient records in both classes.")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3,
    random_state=42, stratify=y
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, predictions) * 100, "%")
print("\nClassification Report:")
print(classification_report(y_test, predictions))
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

joblib.dump(model, "wifi_beacon_model.pkl")

print("\nMODEL TRAINING COMPLETED")
print("Model saved: wifi_beacon_model.pkl")
