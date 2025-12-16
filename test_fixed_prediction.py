import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

# Load and clean data
df = pd.read_csv('data/heart.csv')
FEATURES = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']

# Clean data properly
df = df[pd.to_numeric(df['age'], errors='coerce').notnull()]
for col in FEATURES:
    df[col] = pd.to_numeric(df[col], errors='coerce')
df = df.dropna(subset=FEATURES)

# Convert target to numeric
df['target'] = pd.to_numeric(df['target'], errors='coerce')
df = df.dropna(subset=['target'])

X = df[FEATURES]
y = df['target'].astype(int)

print(f"Training data shape: {X.shape}")
print(f"Target distribution: {y.value_counts().to_dict()}")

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

# Test with typical low-risk values (based on data analysis)
# Low-risk: younger, female, no chest pain, normal BP, normal cholesterol, etc.
low_risk_input = [35, 0, 0, 120, 180, 0, 0, 160, 0, 0.0, 2, 0, 2]

print(f"\n=== TESTING LOW-RISK INPUT ===")
print("Low-risk profile:")
for i, (feature, value) in enumerate(zip(FEATURES, low_risk_input)):
    print(f"  {feature}: {value}")

# Make predictions for low-risk
results_low = {}
features_df_low = pd.DataFrame([low_risk_input], columns=FEATURES)

for name, model in models.items():
    if name in ['LogisticRegression', 'KNeighbors']:
        features_scaled = scaler.transform(features_df_low)
        pred = model.predict(features_scaled)[0]
        proba = model.predict_proba(features_scaled)[0]
    else:
        pred = model.predict(features_df_low)[0]
        proba = model.predict_proba(features_df_low)[0]
    
    results_low[name] = {'prediction': int(pred), 'probability': float(proba[1])}
    risk_level = "HIGH RISK" if pred == 1 else "LOW RISK"
    print(f"  {name}: {risk_level} (pred={pred}, prob={proba[1]:.3f})")

# Test with typical high-risk values (based on data analysis)
# High-risk: older, male, severe chest pain, high BP, high cholesterol, etc.
high_risk_input = [65, 1, 3, 160, 300, 1, 2, 120, 1, 3.0, 0, 3, 1]

print(f"\n=== TESTING HIGH-RISK INPUT ===")
print("High-risk profile:")
for i, (feature, value) in enumerate(zip(FEATURES, high_risk_input)):
    print(f"  {feature}: {value}")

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
    risk_level = "HIGH RISK" if pred == 1 else "LOW RISK"
    print(f"  {name}: {risk_level} (pred={pred}, prob={proba[1]:.3f})")

# Test with the exact values from the terminal output
print(f"\n=== TESTING TERMINAL OUTPUT VALUES ===")
terminal_input = [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2]
print("Terminal output values:")
for i, (feature, value) in enumerate(zip(FEATURES, terminal_input)):
    print(f"  {feature}: {value}")

# Make predictions for terminal values
results_terminal = {}
features_df_terminal = pd.DataFrame([terminal_input], columns=FEATURES)

for name, model in models.items():
    if name in ['LogisticRegression', 'KNeighbors']:
        features_scaled = scaler.transform(features_df_terminal)
        pred = model.predict(features_scaled)[0]
        proba = model.predict_proba(features_scaled)[0]
    else:
        pred = model.predict(features_df_terminal)[0]
        proba = model.predict_proba(features_df_terminal)[0]
    
    results_terminal[name] = {'prediction': int(pred), 'probability': float(proba[1])}
    risk_level = "HIGH RISK" if pred == 1 else "LOW RISK"
    print(f"  {name}: {risk_level} (pred={pred}, prob={proba[1]:.3f})")

# Summary
print(f"\n=== SUMMARY ===")
print("Expected behavior:")
print("  Low-risk input should predict 0 (LOW RISK)")
print("  High-risk input should predict 1 (HIGH RISK)")

low_risk_correct = all(result['prediction'] == 0 for result in results_low.values())
high_risk_correct = all(result['prediction'] == 1 for result in results_high.values())

print(f"\nResults:")
print(f"  Low-risk predictions correct: {low_risk_correct}")
print(f"  High-risk predictions correct: {high_risk_correct}")

if not low_risk_correct or not high_risk_correct:
    print("\n⚠️  WARNING: Models are not predicting as expected!")
    print("This suggests the training data may have counterintuitive patterns.")
    print("Consider reviewing the dataset or adjusting the model parameters.")
else:
    print("\n✅ Models are working correctly!")

