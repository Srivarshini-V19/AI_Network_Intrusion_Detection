
import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("results", exist_ok=True)

print("Loading trained model and preprocessor...")

# Load threshold-adjusted Random Forest
saved_data = joblib.load(
    "models/random_forest_binary_threshold.pkl"
)

model = saved_data["model"]
threshold = saved_data["threshold"]

# Load preprocessor
preprocessor = joblib.load("models/preprocessor.pkl")

# Get feature names after encoding
feature_names = preprocessor.get_feature_names_out()

# Extract feature importance
importance = model.feature_importances_

# Create feature importance DataFrame
importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importance
})

# Sort by importance
importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

# Save all feature importance values
importance_df.to_csv(
    "results/feature_importance.csv",
    index=False
)

# Display top 15 features
top_features = importance_df.head(15)

print("\nTOP 15 IMPORTANT FEATURES:")
print(top_features.to_string(index=False))

# Plot feature importance
plt.figure(figsize=(10, 7))

plt.barh(
    top_features["Feature"][::-1],
    top_features["Importance"][::-1]
)

plt.xlabel("Importance Score")
plt.ylabel("Network Features")
plt.title("Random Forest - Top 15 Feature Importance")

plt.tight_layout()

plt.savefig(
    "results/feature_importance.png",
    dpi=300
)

plt.show()

print("\nExplainable AI analysis completed!")
print("Feature importance saved successfully!")
