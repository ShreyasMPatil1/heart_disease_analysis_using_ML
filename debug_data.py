import pandas as pd
import numpy as np

# Load data
df = pd.read_csv('data/heart.csv')
print("Data shape:", df.shape)

# Define features
FEATURES = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']

# Clean data - be more careful with the cleaning
print(f"\nOriginal data shape: {df.shape}")
print(f"Original target distribution:")
print(df['target'].value_counts())

# Check for any non-numeric values
for col in FEATURES:
    non_numeric = pd.to_numeric(df[col], errors='coerce').isna().sum()
    if non_numeric > 0:
        print(f"Column {col} has {non_numeric} non-numeric values")

# Clean data more carefully
df_clean = df.copy()
for col in FEATURES:
    df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')

# Convert target to numeric
df_clean['target'] = pd.to_numeric(df_clean['target'], errors='coerce')

# Remove rows with any NaN values in features
df_clean = df_clean.dropna(subset=FEATURES + ['target'])

print(f"\nCleaned data shape: {df_clean.shape}")
print(f"Cleaned target distribution:")
print(df_clean['target'].value_counts())

# Analyze feature distributions by target
print("\n=== FEATURE ANALYSIS BY TARGET ===")
for feature in FEATURES:
    print(f"\n{feature}:")
    target_0_data = df_clean[df_clean['target']==0][feature]
    target_1_data = df_clean[df_clean['target']==1][feature]
    
    if len(target_0_data) > 0:
        print(f"  Target 0 (No Heart Disease) - {len(target_0_data)} records:")
        print(f"    Mean: {target_0_data.mean():.2f}")
        print(f"    Std:  {target_0_data.std():.2f}")
        print(f"    Min:  {target_0_data.min():.2f}")
        print(f"    Max:  {target_0_data.max():.2f}")
    
    if len(target_1_data) > 0:
        print(f"  Target 1 (Heart Disease) - {len(target_1_data)} records:")
        print(f"    Mean: {target_1_data.mean():.2f}")
        print(f"    Std:  {target_1_data.std():.2f}")
        print(f"    Min:  {target_1_data.min():.2f}")
        print(f"    Max:  {target_1_data.max():.2f}")

# Look at some examples
print("\n=== SAMPLE RECORDS ===")
print("\nSample records with target=0 (No Heart Disease):")
target_0_samples = df_clean[df_clean['target']==0][FEATURES + ['target']].head(3)
if len(target_0_samples) > 0:
    print(target_0_samples)
else:
    print("No records with target=0 found")

print("\nSample records with target=1 (Heart Disease):")
target_1_samples = df_clean[df_clean['target']==1][FEATURES + ['target']].head(3)
if len(target_1_samples) > 0:
    print(target_1_samples)
else:
    print("No records with target=1 found")

# Check if there's an issue with the target column
print(f"\n=== TARGET COLUMN ANALYSIS ===")
print(f"Target column unique values: {df_clean['target'].unique()}")
print(f"Target column data type: {df_clean['target'].dtype}")
