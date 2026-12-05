
import pandas as pd

# Load training and testing datasets
train = pd.read_csv("dataset/UNSW_NB15_training-set.csv")
test = pd.read_csv("dataset/UNSW_NB15_testing-set.csv")

print("========== DATASET SHAPE ==========")
print("Training records:", train.shape)
print("Testing records:", test.shape)

# Missing values
print("\n========== MISSING VALUES ==========")
print("Training missing values:", train.isnull().sum().sum())
print("Testing missing values:", test.isnull().sum().sum())

# Duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Training duplicates:", train.duplicated().sum())
print("Testing duplicates:", test.duplicated().sum())

# Binary classification distribution
print("\n========== BINARY CLASS DISTRIBUTION ==========")
print(train["label"].value_counts())

# Multi-class attack distribution
print("\n========== ATTACK CATEGORY DISTRIBUTION ==========")
print(train["attack_cat"].value_counts())

print("\n========== ANALYSIS COMPLETED ==========")
