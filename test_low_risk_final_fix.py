import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from predictor import HeartDiseasePredictor
    
    def test_low_risk_final_fix():
        print("=== FINAL LOW RISK TEST - FIXED ===\n")
        
        # Create predictor instance
        predictor = HeartDiseasePredictor()
        
        # Test 1: Truly low-risk case (should be LOW RISK)
        print("TEST 1: Truly Low Risk Case")
        low_risk_input = [25, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2]
        
        print("Input values (young, healthy female):")
        feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        for name, value in zip(feature_names, low_risk_input):
            print(f"  {name}: {value}")
        
        medical_risk_score = predictor.calculate_medical_risk_score(low_risk_input)
        print(f"\nMedical Risk Score: {medical_risk_score}")
        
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
                test1_passed = True
            else:
                print("❌ FAILING: System should identify this as LOW RISK")
                test1_passed = False
        
        print("\n" + "="*60)
        
        # Test 2: Another low-risk case
        print("\nTEST 2: Another Low Risk Case")
        low_risk_input_2 = [30, 0, 0, 105, 140, 0, 0, 175, 0, 0.0, 2, 0, 2]
        
        print("Input values (young, healthy female):")
        for name, value in zip(feature_names, low_risk_input_2):
            print(f"  {name}: {value}")
        
        medical_risk_score_2 = predictor.calculate_medical_risk_score(low_risk_input_2)
        print(f"\nMedical Risk Score: {medical_risk_score_2}")
        
        results_2 = predictor.predict(low_risk_input_2)
        
        print(f"\n=== PREDICTION RESULTS ===")
        for name, result in results_2.items():
            risk_level = "HIGH RISK" if result['prediction'] == 1 else "LOW RISK"
            print(f"{name}: {risk_level} (pred={result['prediction']}, prob={result['probability']:.2f})")
        
        ensemble_result_2 = results_2.get('Ensemble')
        if ensemble_result_2:
            ensemble_risk_2 = "HIGH RISK" if ensemble_result_2['prediction'] == 1 else "LOW RISK"
            confidence_2 = ensemble_result_2['probability']
            
            print(f"\nFinal Result: {ensemble_risk_2} (Confidence: {confidence_2:.1%})")
            
            if ensemble_risk_2 == "LOW RISK":
                print("✅ SUCCESS: System correctly identifies low-risk input!")
                test2_passed = True
            else:
                print("❌ FAILING: System should identify this as LOW RISK")
                test2_passed = False
        
        print("\n" + "="*60)
        
        # Test 3: Problematic case (should be HIGH RISK)
        print("\nTEST 3: Problematic Case (Should be HIGH RISK)")
        problematic_input = [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2]
        
        print("Input values:")
        for name, value in zip(feature_names, problematic_input):
            print(f"  {name}: {value}")
        
        medical_risk_score_3 = predictor.calculate_medical_risk_score(problematic_input)
        print(f"\nMedical Risk Score: {medical_risk_score_3}")
        
        results_3 = predictor.predict(problematic_input)
        
        print(f"\n=== PREDICTION RESULTS ===")
        for name, result in results_3.items():
            risk_level = "HIGH RISK" if result['prediction'] == 1 else "LOW RISK"
            print(f"{name}: {risk_level} (pred={result['prediction']}, prob={result['probability']:.2f})")
        
        ensemble_result_3 = results_3.get('Ensemble')
        if ensemble_result_3:
            ensemble_risk_3 = "HIGH RISK" if ensemble_result_3['prediction'] == 1 else "LOW RISK"
            confidence_3 = ensemble_result_3['probability']
            
            print(f"\nFinal Result: {ensemble_risk_3} (Confidence: {confidence_3:.1%})")
            
            if ensemble_risk_3 == "HIGH RISK":
                print("✅ SUCCESS: System correctly identifies moderate-to-high risk input!")
                test3_passed = True
            else:
                print("❌ FAILING: System should identify this as HIGH RISK")
                test3_passed = False
        
        print("\n" + "="*60)
        
        # Summary
        print("\n=== FINAL SUMMARY ===")
        if test1_passed and test2_passed and test3_passed:
            print("🎉 ALL TESTS PASSED! System is working correctly.")
            print("✅ Low Risk Detection: Truly low-risk cases are correctly identified as LOW RISK")
            print("✅ High Risk Detection: Moderate-to-high risk cases are correctly identified as HIGH RISK")
            print("✅ Medical Integration: Medical risk scores are properly integrated")
            return True
        else:
            print("⚠️ Some tests failed:")
            if not test1_passed:
                print("❌ Test 1 (Low Risk Detection): Failed")
            if not test2_passed:
                print("❌ Test 2 (Low Risk Detection): Failed")
            if not test3_passed:
                print("❌ Test 3 (High Risk Detection): Failed")
            return False
    
    if __name__ == "__main__":
        success = test_low_risk_final_fix()
        if success:
            print("\n✅ FINAL VERIFICATION COMPLETE - SYSTEM IS READY!")
        else:
            print("\n❌ FINAL VERIFICATION FAILED - SYSTEM NEEDS FIXES!")
        
except ImportError as e:
    print(f"Import error: {e}")
    print("Please check if all required packages are installed:")
    print("pip install pandas numpy scikit-learn joblib")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

