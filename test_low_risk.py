import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from predictor import HeartDiseasePredictor

def test_low_risk():
    print("=== TESTING LOW RISK ASSESSMENT ===\n")
    
    # Create predictor instance
    predictor = HeartDiseasePredictor()
    
    # Test with truly low-risk values (young, healthy female)
    test_input = [25, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2]
    
    print("Testing with low-risk values (young, healthy female):")
    feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
    for name, value in zip(feature_names, test_input):
        print(f"  {name}: {value}")
    
    # Calculate medical risk score
    medical_risk_score = predictor.calculate_medical_risk_score(test_input)
    print(f"\nMedical Risk Score: {medical_risk_score}")
    
    # Analyze the risk level
    if medical_risk_score <= 3:
        risk_level = "LOW"
    elif medical_risk_score <= 7:
        risk_level = "MODERATE"
    else:
        risk_level = "HIGH"
    
    print(f"Risk Level: {risk_level}")
    
    # Get prediction
    results = predictor.predict(test_input)
    
    print(f"\n=== PREDICTION RESULTS ===")
    for name, result in results.items():
        risk_level = "HIGH RISK" if result['prediction'] == 1 else "LOW RISK"
        print(f"{name}: {risk_level} (pred={result['prediction']}, prob={result['probability']:.3f})")
    
    # Check ensemble result
    ensemble_result = results.get('Ensemble')
    if ensemble_result:
        ensemble_risk = "HIGH RISK" if ensemble_result['prediction'] == 1 else "LOW RISK"
        print(f"\n=== FINAL RESULT ===")
        print(f"Ensemble Prediction: {ensemble_risk}")
        print(f"Confidence: {ensemble_result['probability']:.1%}")
        
        # Check if this is correctly identified as low risk
        if medical_risk_score <= 3 and ensemble_result['prediction'] == 0:
            print("\n✅ CORRECTLY identified as LOW RISK!")
        elif medical_risk_score <= 3 and ensemble_result['prediction'] == 1:
            print("\n❌ INCORRECTLY identified as HIGH RISK!")
            print("This indicates the system needs further adjustment.")
        else:
            print(f"\n⚠️  Medical risk score suggests {risk_level} risk")

if __name__ == "__main__":
    test_low_risk()

