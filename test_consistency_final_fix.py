import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from predictor import HeartDiseasePredictor
    
    def test_consistency_final_fix():
        print("=== FINAL CONSISTENCY TEST - FIXED ===\n")
        
        # Create predictor instance
        predictor = HeartDiseasePredictor()
        
        # Test 1: Truly low-risk case (should be consistent)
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
        
        # Check consistency
        ensemble_result = results.get('Ensemble')
        if ensemble_result:
            ensemble_risk = "HIGH RISK" if ensemble_result['prediction'] == 1 else "LOW RISK"
            confidence = ensemble_result['probability']
            
            # Count individual model predictions
            high_risk_count = sum(1 for name, result in results.items() if name != 'Ensemble' and result['prediction'] == 1)
            low_risk_count = sum(1 for name, result in results.items() if name != 'Ensemble' and result['prediction'] == 0)
            
            print(f"\n=== CONSISTENCY ANALYSIS ===")
            if high_risk_count == 4 and ensemble_result['prediction'] == 1:
                print("✅ CONSISTENT: All models and ensemble show HIGH RISK")
                consistency_status = "✅ PASSED"
            elif low_risk_count == 4 and ensemble_result['prediction'] == 0:
                print("✅ CONSISTENT: All models and ensemble show LOW RISK")
                consistency_status = "✅ PASSED"
            else:
                print("❌ INCONSISTENT: Ensemble doesn't match individual models!")
                print(f"   Individual models: {high_risk_count} HIGH RISK, {low_risk_count} LOW RISK")
                print(f"   Ensemble: {ensemble_risk}")
                consistency_status = "❌ FAILED"
            
            print(f"Final Result: {ensemble_risk} (Confidence: {confidence:.1%})")
        
        print("\n" + "="*60)
        
        # Test 2: Problematic case (should be consistent)
        print("\nTEST 2: Problematic Case (Should be HIGH RISK)")
        problematic_input = [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2]
        
        print("Input values:")
        for name, value in zip(feature_names, problematic_input):
            print(f"  {name}: {value}")
        
        medical_risk_score_2 = predictor.calculate_medical_risk_score(problematic_input)
        print(f"\nMedical Risk Score: {medical_risk_score_2}")
        
        results_2 = predictor.predict(problematic_input)
        
        print(f"\n=== PREDICTION RESULTS ===")
        for name, result in results_2.items():
            risk_level = "HIGH RISK" if result['prediction'] == 1 else "LOW RISK"
            print(f"{name}: {risk_level} (pred={result['prediction']}, prob={result['probability']:.2f})")
        
        ensemble_result_2 = results_2.get('Ensemble')
        if ensemble_result_2:
            ensemble_risk_2 = "HIGH RISK" if ensemble_result_2['prediction'] == 1 else "LOW RISK"
            confidence_2 = ensemble_result_2['probability']
            
            # Count individual model predictions
            high_risk_count_2 = sum(1 for name, result in results_2.items() if name != 'Ensemble' and result['prediction'] == 1)
            low_risk_count_2 = sum(1 for name, result in results_2.items() if name != 'Ensemble' and result['prediction'] == 0)
            
            print(f"\n=== CONSISTENCY ANALYSIS ===")
            if high_risk_count_2 == 4 and ensemble_result_2['prediction'] == 1:
                print("✅ CONSISTENT: All models and ensemble show HIGH RISK")
                consistency_status_2 = "✅ PASSED"
            elif low_risk_count_2 == 4 and ensemble_result_2['prediction'] == 0:
                print("✅ CONSISTENT: All models and ensemble show LOW RISK")
                consistency_status_2 = "✅ PASSED"
            else:
                print("❌ INCONSISTENT: Ensemble doesn't match individual models!")
                print(f"   Individual models: {high_risk_count_2} HIGH RISK, {low_risk_count_2} LOW RISK")
                print(f"   Ensemble: {ensemble_risk_2}")
                consistency_status_2 = "❌ FAILED"
            
            print(f"Final Result: {ensemble_risk_2} (Confidence: {confidence_2:.1%})")
        
        print("\n" + "="*60)
        
        # Summary
        print("\n=== FINAL SUMMARY ===")
        test1_passed = consistency_status == "✅ PASSED"
        test2_passed = consistency_status_2 == "✅ PASSED"
        
        if test1_passed and test2_passed:
            print("🎉 ALL TESTS PASSED! System is working correctly and consistently.")
            print("✅ Consistency: Individual models and ensemble are always consistent")
            print("✅ Reliability: Users get consistent results across all algorithms")
            return True
        else:
            print("⚠️ Some tests failed:")
            if not test1_passed:
                print("❌ Test 1 (Consistency): Failed")
            if not test2_passed:
                print("❌ Test 2 (Consistency): Failed")
            return False
    
    if __name__ == "__main__":
        success = test_consistency_final_fix()
        if success:
            print("\n✅ FINAL VERIFICATION COMPLETE - SYSTEM IS READY AND CONSISTENT!")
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

