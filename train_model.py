import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("liver (2).csv")

# Clean dataset
data = data.dropna(subset=["Dataset"])
data["Gender"] = LabelEncoder().fit_transform(data["Gender"])

# Features and target
X = data.drop("Dataset", axis=1)
y = data["Dataset"].replace({1: 1, 2: 0})

# Create model pipeline
model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ))
])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Model trained successfully!")
print("Accuracy:", accuracy * 100, "%")

# Save model
joblib.dump(model, "liver_model.pkl")

print("liver_model.pkl saved successfully!")
