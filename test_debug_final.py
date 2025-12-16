import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from predictor import HeartDiseasePredictor
    
    def test_debug_final():
        print("=== DEBUG TEST - WHY ALL RESULTS ARE HIGH RISK ===\n")
        
        # Create predictor instance
        predictor = HeartDiseasePredictor()
        
        # Test 1: Truly low-risk case
        print("TEST 1: Truly Low Risk Case")
        low_risk_input = [25, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2]
        
        print("Input values (young, healthy female):")
        feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        for name, value in zip(feature_names, low_risk_input):
            print(f"  {name}: {value}")
        
        medical_risk_score = predictor.calculate_medical_risk_score(low_risk_input)
        print(f"\nMedical Risk Score: {medical_risk_score}")
        
        # Check if medical risk score is correct
        if medical_risk_score <= 1:
            print("✅ Medical risk score is correctly low (0-1)")
        else:
            print(f"❌ Medical risk score should be 0-1, but got {medical_risk_score}")
        
        results = predictor.predict(low_risk_input)
        
        print(f"\n=== PREDICTION RESULTS ===")
        for name, result in results.items():
            risk_level = "HIGH RISK" if result['prediction'] == 1 else "LOW RISK"
            print(f"{name}: {risk_level} (pred={result['prediction']}, prob={result['probability']:.2f})")
        
        ensemble_result = results.get('Ensemble')
        if ensemble_result:
            ensemble_risk = "HIGH RISK" if ensemble_result['prediction'] == 1 else "LOW RISK"
            confidence = ensemble_result['probability']
            
            print(f"\nFinal Result: {ensemble_risk} (Confidence: {confidence:.1%})")
            
            if ensemble_risk == "LOW RISK":
                print("✅ SUCCESS: System correctly identifies low-risk input!")
            else:
                print("❌ FAILING: System should identify this as LOW RISK")
                print("   This indicates the medical risk score override is not working properly")
        
        print("\n" + "="*60)
        
        # Test 2: Check medical risk score calculation
        print("\nTEST 2: Medical Risk Score Calculation Check")
        test_cases = [
            ([25, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2], "Very Low Risk"),
            ([30, 0, 0, 105, 140, 0, 0, 175, 0, 0.0, 2, 0, 2], "Low Risk"),
            ([35, 0, 0, 115, 160, 0, 0, 170, 0, 0.0, 2, 0, 2], "Low Risk"),
            ([41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2], "Moderate Risk"),
        ]
        
        for test_input, expected in test_cases:
            score = predictor.calculate_medical_risk_score(test_input)
            print(f"{expected}: Score = {score}")
        
        print("\n" + "="*60)
        
        # Test 3: Check if models are biased
        print("\nTEST 3: Model Bias Check")
        print("Testing with multiple low-risk inputs to see if models are consistently predicting HIGH RISK:")
        
        low_risk_test_cases = [
            [20, 0, 0, 100, 140, 0, 0, 190, 0, 0.0, 2, 0, 2],
            [25, 0, 0, 105, 145, 0, 0, 185, 0, 0.0, 2, 0, 2],
            [30, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2],
        ]
        
        for i, test_input in enumerate(low_risk_test_cases, 1):
            print(f"\nLow Risk Test Case {i}:")
            results_test = predictor.predict(test_input)
            ensemble_test = results_test.get('Ensemble')
            if ensemble_test:
                risk_level = "HIGH RISK" if ensemble_test['prediction'] == 1 else "LOW RISK"
                print(f"  Result: {risk_level}")
        
        print("\n" + "="*60)
        
        # Summary and recommendations
        print("\n=== ANALYSIS AND RECOMMENDATIONS ===")
        print("If all results are showing HIGH RISK, the issue could be:")
        print("1. Medical risk score calculation is too lenient")
        print("2. Models are biased towards HIGH RISK predictions")
        print("3. Ensemble voting logic is not working properly")
        print("4. Medical override logic is not being triggered")
        
        return True
    
    if __name__ == "__main__":
        test_debug_final()
        
except ImportError as e:
    print(f"Import error: {e}")
    print("Please check if all required packages are installed:")
    print("pip install pandas numpy scikit-learn joblib")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

