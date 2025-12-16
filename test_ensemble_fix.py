import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from predictor import HeartDiseasePredictor

def test_ensemble_fix():
    print("=== TESTING ENSEMBLE PREDICTION FIX ===\n")
    
    # Create predictor instance
    predictor = HeartDiseasePredictor()
    
    # Test with the exact values from the image (terminal output values)
    test_input = [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2]
    
    print("Testing with terminal output values:")
    feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
    for name, value in zip(feature_names, test_input):
        print(f"  {name}: {value}")
    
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
        print(f"\n=== ENSEMBLE RESULT ===")
        print(f"Final Prediction: {ensemble_risk}")
        print(f"Confidence: {ensemble_result['probability']:.1%}")
        
        # Check if this matches the individual model predictions
        high_risk_count = sum(1 for name, result in results.items() if name != 'Ensemble' and result['prediction'] == 1)
        total_models = len([name for name in results.keys() if name != 'Ensemble'])
        
        print(f"\n=== ANALYSIS ===")
        print(f"Models predicting HIGH RISK: {high_risk_count}/{total_models}")
        print(f"Models predicting LOW RISK: {total_models - high_risk_count}/{total_models}")
        
        if high_risk_count > total_models / 2:
            expected_ensemble = "HIGH RISK"
        else:
            expected_ensemble = "LOW RISK"
        
        print(f"Expected ensemble prediction: {expected_ensemble}")
        print(f"Actual ensemble prediction: {ensemble_risk}")
        
        if expected_ensemble == ensemble_risk:
            print("✅ Ensemble prediction is CORRECT!")
        else:
            print("❌ Ensemble prediction is INCORRECT!")
            print("This indicates a bug in the ensemble logic.")
    else:
        print("❌ No ensemble result found!")

if __name__ == "__main__":
    test_ensemble_fix()

