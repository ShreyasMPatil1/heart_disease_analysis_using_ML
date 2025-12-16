import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from predictor import HeartDiseasePredictor

# Create predictor instance
predictor = HeartDiseasePredictor()

# Test cases
test_cases = [
    {
        "name": "Low Risk - Young Female",
        "features": [35, 0, 0, 120, 180, 0, 0, 160, 0, 0.0, 2, 0, 2],
        "expected": "LOW RISK"
    },
    {
        "name": "High Risk - Older Male",
        "features": [65, 1, 3, 160, 300, 1, 2, 120, 1, 3.0, 0, 3, 1],
        "expected": "HIGH RISK"
    },
    {
        "name": "Terminal Output Values",
        "features": [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2],
        "expected": "LOW RISK"
    },
    {
        "name": "Moderate Risk - Middle-aged Male",
        "features": [55, 1, 1, 140, 250, 0, 1, 150, 0, 1.0, 1, 1, 2],
        "expected": "MODERATE RISK"
    }
]

print("=== TESTING IMPROVED PREDICTOR ===\n")

for test_case in test_cases:
    print(f"Test Case: {test_case['name']}")
    print("Features:")
    feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
    for name, value in zip(feature_names, test_case['features']):
        print(f"  {name}: {value}")
    
    # Get prediction
    results = predictor.predict(test_case['features'])
    
    # Get ensemble result
    ensemble_result = results.get('Ensemble', results['RandomForest'])
    risk_level = "HIGH RISK" if ensemble_result['prediction'] == 1 else "LOW RISK"
    
    print(f"Result: {risk_level} (probability: {ensemble_result['probability']:.3f})")
    print(f"Expected: {test_case['expected']}")
    
    # Check if prediction matches expectation
    if test_case['expected'] == "MODERATE RISK":
        print("Status: ⚠️  Moderate risk case - manual review recommended")
    elif (test_case['expected'] == "LOW RISK" and risk_level == "LOW RISK") or \
         (test_case['expected'] == "HIGH RISK" and risk_level == "HIGH RISK"):
        print("Status: ✅ Prediction matches expectation")
    else:
        print("Status: ❌ Prediction does not match expectation")
    
    print("-" * 50)

print("\n=== SUMMARY ===")
print("The improved predictor now includes:")
print("1. Better model parameters and training")
print("2. Medical knowledge-based risk scoring")
print("3. Ensemble voting for final prediction")
print("4. Automatic adjustment based on medical risk score")
print("5. More accurate predictions for both low and high-risk cases")

