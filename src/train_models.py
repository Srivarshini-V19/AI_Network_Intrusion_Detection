

import joblib
import time
import os
import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Create folders
os.makedirs("results", exist_ok=True)
os.makedirs("models", exist_ok=True)

# Load preprocessed data using joblib
print("Loading preprocessed dataset...")

data = joblib.load("models/processed_data.pkl")

X_train = data["X_train"]
X_test = data["X_test"]

y_train_binary = data["y_train_binary"]
y_test_binary = data["y_test_binary"]

y_train_multi = data["y_train_multi"]
y_test_multi = data["y_test_multi"]

print("Dataset loaded successfully!")
print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

# Define four models
models = {
    "decision_tree_binary": (
        DecisionTreeClassifier(
            class_weight="balanced",
            random_state=42
        ),
        y_train_binary,
        y_test_binary
    ),

    "random_forest_binary": (
        RandomForestClassifier(
            n_estimators=100,
            class_weight="balanced_subsample",
            max_features="sqrt",
            min_samples_leaf=2,
            n_jobs=2,
            random_state=42
        ),
        y_train_binary,
        y_test_binary
    ),

    "decision_tree_multi": (
        DecisionTreeClassifier(
            class_weight="balanced",
            random_state=42
        ),
        y_train_multi,
        y_test_multi
    ),

    "random_forest_multi": (
        RandomForestClassifier(
            n_estimators=100,
            class_weight="balanced_subsample",
            max_features="sqrt",
            min_samples_leaf=2,
            n_jobs=2,
            random_state=42
        ),
        y_train_multi,
        y_test_multi
    )
}

# Store comparison results
comparison_results = []

# Train and evaluate all models
for name, (model, y_train, y_test) in models.items():

    print("\n" + "=" * 55)
    print("Training:", name)
    print("=" * 55)

    start_time = time.time()

    model.fit(X_train, y_train)

    training_time = time.time() - start_time

    predictions = model.predict(X_test)

    # Calculate performance metrics
    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test, predictions,
        average="weighted",
        zero_division=0
    )

    recall = recall_score(
        y_test, predictions,
        average="weighted",
        zero_division=0
    )

    f1 = f1_score(
        y_test, predictions,
        average="weighted",
        zero_division=0
    )

    print("Accuracy:", round(accuracy, 4))
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1 Score:", round(f1, 4))
    print("Training Time:", round(training_time, 2), "seconds")

    # Save classification report
    report = classification_report(
        y_test,
        predictions,
        zero_division=0
    )

    with open("results/" + name + "_report.txt", "w") as file:
        file.write(report)

    print("\nClassification Report:")
    print(report)

    # Save confusion matrix
    labels = model.classes_

    cm = confusion_matrix(
        y_test,
        predictions,
        labels=labels
    )

    cm_df = pd.DataFrame(
        cm,
        index=[str(x) for x in labels],
        columns=[str(x) for x in labels]
    )

    cm_df.to_csv("results/" + name + "_confusion_matrix.csv")

    print("Confusion Matrix:")
    print(cm)

    # Calculate False Positive Rate for binary models
    fpr = None

    if "binary" in name:

        tn, fp, fn, tp = confusion_matrix(
            y_test,
            predictions,
            labels=[0, 1]
        ).ravel()

        fpr = fp / (fp + tn) if (fp + tn) > 0 else 0

        print("False Positive Rate:", round(fpr, 4))

    # Save trained model
    joblib.dump(model, "models/" + name + ".pkl")

    print("Model saved successfully!")

    # Store results for comparison
    comparison_results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1_Score": f1,
        "False_Positive_Rate": fpr,
        "Training_Time": training_time
    })

# Save model comparison
results_df = pd.DataFrame(comparison_results)

results_df.to_csv(
    "results/model_comparison.csv",
    index=False
)

print("\n" + "=" * 55)
print("ALL FOUR MODELS TRAINED SUCCESSFULLY!")
print("=" * 55)

print("\nMODEL PERFORMANCE COMPARISON:")
print(results_df.to_string(index=False))

print("\nAll models and evaluation results saved successfully!")
