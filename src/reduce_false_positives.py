
import os
import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

os.makedirs("models", exist_ok=True)
os.makedirs("results", exist_ok=True)

print("Loading dataset...")

data = joblib.load("models/processed_data.pkl")

X_train = data["X_train"]
X_test = data["X_test"]

y_train = data["y_train_binary"]
y_test = data["y_test_binary"]

# Split training data into training and validation
X_fit, X_val, y_fit, y_val = train_test_split(
    X_train,
    y_train,
    test_size=0.20,
    random_state=42,
    stratify=y_train
)

print("Training shape:", X_fit.shape)
print("Validation shape:", X_val.shape)

# Train Random Forest
print("\nTraining Random Forest...")

model = RandomForestClassifier(
    n_estimators=100,
    class_weight="balanced_subsample",
    max_features="sqrt",
    min_samples_leaf=2,
    n_jobs=2,
    random_state=42
)

model.fit(X_fit, y_fit)

print("Training completed!")

# Get probability of attack (class 1)
positive_index = list(model.classes_).index(1)

val_probabilities = model.predict_proba(X_val)[:, positive_index]
test_probabilities = model.predict_proba(X_test)[:, positive_index]

# Find threshold using validation data only
target_fpr = 0.01
thresholds = np.arange(0.50, 1.00, 0.01)

threshold_results = []

for threshold in thresholds:

    val_predictions = (val_probabilities >= threshold).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        y_val,
        val_predictions,
        labels=[0, 1]
    ).ravel()

    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0

    threshold_results.append({
        "Threshold": round(threshold, 2),
        "FPR": fpr,
        "Recall": recall
    })

threshold_df = pd.DataFrame(threshold_results)

# Select the threshold with highest recall
# while keeping validation FPR within the target
valid_thresholds = threshold_df[
    threshold_df["FPR"] <= target_fpr
]

if len(valid_thresholds) > 0:

    best_row = valid_thresholds.sort_values(
        by=["Recall", "Threshold"],
        ascending=[False, True]
    ).iloc[0]

    best_threshold = float(best_row["Threshold"])

else:
    print("Target FPR not reached in tested thresholds.")

    best_row = threshold_df.sort_values(
        by=["FPR", "Recall"],
        ascending=[True, False]
    ).iloc[0]

    best_threshold = float(best_row["Threshold"])

print("\nSelected threshold:", best_threshold)
print("Validation FPR:", round(best_row["FPR"], 4))
print("Validation Recall:", round(best_row["Recall"], 4))

# Evaluate default threshold on test data
default_predictions = (test_probabilities >= 0.50).astype(int)

# Evaluate selected threshold on test data
adjusted_predictions = (
    test_probabilities >= best_threshold
).astype(int)

def evaluate_model(y_true, predictions, name):

    tn, fp, fn, tp = confusion_matrix(
        y_true,
        predictions,
        labels=[0, 1]
    ).ravel()

    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0

    result = {
        "Method": name,
        "Accuracy": accuracy_score(y_true, predictions),
        "Precision": precision_score(
            y_true, predictions, zero_division=0
        ),
        "Recall": recall_score(
            y_true, predictions, zero_division=0
        ),
        "F1_Score": f1_score(
            y_true, predictions, zero_division=0
        ),
        "False_Positive_Rate": fpr,
        "True_Negatives": tn,
        "False_Positives": fp,
        "False_Negatives": fn,
        "True_Positives": tp
    }

    print("\n", name)
    for key, value in result.items():
        if key != "Method":
            print(key, ":", round(value, 4) if isinstance(value, float) else value)

    return result

print("\nTEST DATA EVALUATION")

baseline = evaluate_model(
    y_test,
    default_predictions,
    "Default Threshold 0.50"
)

adjusted = evaluate_model(
    y_test,
    adjusted_predictions,
    "Adjusted Threshold"
)

# Save results
comparison = pd.DataFrame([baseline, adjusted])

comparison.to_csv(
    "results/false_positive_comparison.csv",
    index=False
)

threshold_df.to_csv(
    "results/threshold_analysis.csv",
    index=False
)

# Save model and selected threshold
joblib.dump(
    {
        "model": model,
        "threshold": best_threshold
    },
    "models/random_forest_binary_threshold.pkl"
)

print("\nThreshold experiment completed!")
print("Comparison saved in results folder.")
print("Adjusted model saved in models folder.")
