import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from predictor import HeartDiseasePredictor

def test_moderate_risk():
    print("=== TESTING MODERATE RISK ASSESSMENT ===\n")
    
    # Create predictor instance
    predictor = HeartDiseasePredictor()
    
    # Test with the exact values from the terminal output
    test_input = [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2]
    
    print("Testing with terminal output values:")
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
        
        # Provide medical interpretation
        print(f"\n=== MEDICAL INTERPRETATION ===")
        if medical_risk_score <= 3:
            print("✅ This represents a LOW RISK profile:")
            print("   - Young age, no major risk factors")
            print("   - Normal blood pressure and cholesterol")
            print("   - No exercise-induced symptoms")
        elif medical_risk_score <= 7:
            print("⚠️  This represents a MODERATE RISK profile:")
            print("   - Some risk factors present")
            print("   - May require lifestyle changes")
            print("   - Consider preventive measures")
        else:
            print("🚨 This represents a HIGH RISK profile:")
            print("   - Multiple risk factors present")
            print("   - Immediate medical attention recommended")
            print("   - Lifestyle changes essential")
        
        # Check if prediction aligns with medical assessment
        if medical_risk_score <= 3 and ensemble_result['prediction'] == 0:
            print("\n✅ Prediction aligns with medical assessment (LOW RISK)")
        elif medical_risk_score >= 8 and ensemble_result['prediction'] == 1:
            print("\n✅ Prediction aligns with medical assessment (HIGH RISK)")
        elif 4 <= medical_risk_score <= 7:
            print(f"\n⚠️  Moderate risk case - prediction may vary based on specific factors")
        else:
            print(f"\n❌ Prediction may not align with medical assessment")

if __name__ == "__main__":
    test_moderate_risk()

