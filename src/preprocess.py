
import pandas as pd
import joblib
from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

# 1. Load datasets
train = pd.read_csv("dataset/UNSW_NB15_training-set.csv")
test = pd.read_csv("dataset/UNSW_NB15_testing-set.csv")

print("Datasets loaded successfully!")

# 2. Separate input features
# Remove ID and both target columns
drop_columns = ["id", "label", "attack_cat"]

X_train = train.drop(columns=drop_columns)
X_test = test.drop(columns=drop_columns)

# 3. Binary target
y_train_binary = train["label"]
y_test_binary = test["label"]

# 4. Multi-class target
y_train_multi = train["attack_cat"]
y_test_multi = test["attack_cat"]

# 5. Identify categorical and numerical columns
categorical_columns = X_train.select_dtypes(
    include=["object"]
).columns.tolist()

numerical_columns = X_train.select_dtypes(
    exclude=["object"]
).columns.tolist()

print("\nCategorical columns:", categorical_columns)
print("Numerical columns:", len(numerical_columns))

# 6. Create preprocessing transformer
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_columns
        ),
        (
            "numerical",
            "passthrough",
            numerical_columns
        )
    ]
)

# 7. Fit ONLY on training data
X_train_processed = preprocessor.fit_transform(X_train)

# 8. Transform testing data
X_test_processed = preprocessor.transform(X_test)

# 9. Create output folder
Path("models").mkdir(exist_ok=True)

# 10. Save processed data and transformer
processed_data = {
    "X_train": X_train_processed,
    "X_test": X_test_processed,
    "y_train_binary": y_train_binary,
    "y_test_binary": y_test_binary,
    "y_train_multi": y_train_multi,
    "y_test_multi": y_test_multi
}

joblib.dump(processed_data, "models/processed_data.pkl")
joblib.dump(preprocessor, "models/preprocessor.pkl")

print("\n========== PREPROCESSING RESULTS ==========")
print("Training shape:", X_train_processed.shape)
print("Testing shape:", X_test_processed.shape)

print("\nBinary classes:")
print(y_train_binary.value_counts())

print("\nMulti-class categories:")
print(y_train_multi.value_counts())

print("\nPreprocessing completed successfully!")
