import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

# Load data
df = pd.read_csv('data/heart.csv')
print("Data shape:", df.shape)
print("\nTarget distribution:")
print(df['target'].value_counts())
print("\nTarget distribution percentage:")
print(df['target'].value_counts(normalize=True) * 100)

# Define features
FEATURES = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']

# Clean data
df = df[pd.to_numeric(df['age'], errors='coerce').notnull()]
for col in FEATURES:
    df[col] = pd.to_numeric(df[col], errors='coerce')
df = df.dropna(subset=FEATURES)

X = df[FEATURES]
y = df['target']

print(f"\nCleaned data shape: {X.shape}")
print(f"Features: {FEATURES}")

# Train models
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

models = {
    'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced'),
    'LogisticRegression': LogisticRegression(max_iter=1000, random_state=42),
    'DecisionTree': DecisionTreeClassifier(random_state=42, class_weight='balanced'),
    'KNeighbors': KNeighborsClassifier(n_neighbors=5)
}

# Train models
for name, model in models.items():
    if name in ['LogisticRegression', 'KNeighbors']:
        model.fit(X_scaled, y)
    else:
        model.fit(X, y)

# Test with low-risk values (typical healthy person)
low_risk_input = [35, 0, 0, 120, 180, 0, 0, 160, 0, 0.0, 2, 0, 2]  # Young female, no chest pain, normal BP, etc.

print(f"\nTesting with low-risk input:")
for i, (feature, value) in enumerate(zip(FEATURES, low_risk_input)):
    print(f"{feature}: {value}")

# Make predictions
results = {}
features_df = pd.DataFrame([low_risk_input], columns=FEATURES)

for name, model in models.items():
    if name in ['LogisticRegression', 'KNeighbors']:
        features_scaled = scaler.transform(features_df)
        pred = model.predict(features_scaled)[0]
        proba = model.predict_proba(features_scaled)[0]
    else:
        pred = model.predict(features_df)[0]
        proba = model.predict_proba(features_df)[0]
    
    results[name] = {'prediction': int(pred), 'probability': float(proba[1])}
    print(f"{name}: pred={pred} (0=Low Risk, 1=High Risk), prob={proba[1]:.3f}")

# Test with high-risk values
high_risk_input = [65, 1, 3, 160, 300, 1, 2, 120, 1, 3.0, 0, 3, 1]  # Older male, severe chest pain, high BP, etc.

print(f"\nTesting with high-risk input:")
for i, (feature, value) in enumerate(zip(FEATURES, high_risk_input)):
    print(f"{feature}: {value}")

# Make predictions for high-risk
results_high = {}
features_df_high = pd.DataFrame([high_risk_input], columns=FEATURES)

for name, model in models.items():
    if name in ['LogisticRegression', 'KNeighbors']:
        features_scaled = scaler.transform(features_df_high)
        pred = model.predict(features_scaled)[0]
        proba = model.predict_proba(features_scaled)[0]
    else:
        pred = model.predict(features_df_high)[0]
        proba = model.predict_proba(features_df_high)[0]
    
    results_high[name] = {'prediction': int(pred), 'probability': float(proba[1])}
    print(f"{name}: pred={pred} (0=Low Risk, 1=High Risk), prob={proba[1]:.3f}")

