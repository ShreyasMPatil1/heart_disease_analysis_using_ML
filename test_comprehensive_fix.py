import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from predictor import HeartDiseasePredictor
    
    def test_comprehensive_fix():
        print("=== COMPREHENSIVE TEST OF PREDICTION SYSTEM ===\n")
        
        # Create predictor instance
        predictor = HeartDiseasePredictor()
        
        # Test cases covering all scenarios
        test_cases = [
            {
                "name": "Low Risk Case (Young Healthy Female)",
                "input": [25, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2],
                "expected_medical_score": "LOW (0-3)",
                "expected_result": "LOW RISK"
            },
            {
                "name": "Moderate Risk Case (Previous Problem)",
                "input": [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2],
                "expected_medical_score": "MODERATE (4-7)",
                "expected_result": "HIGH RISK"
            },
            {
                "name": "High Risk Case (Elderly Male with Multiple Risk Factors)",
                "input": [65, 1, 3, 160, 300, 1, 1, 120, 1, 2.5, 0, 3, 1],
                "expected_medical_score": "HIGH (8+)",
                "expected_result": "HIGH RISK"
            },
            {
                "name": "Very Low Risk Case (Young Male)",
                "input": [20, 1, 0, 100, 140, 0, 0, 190, 0, 0.0, 2, 0, 2],
                "expected_medical_score": "LOW (0-3)",
                "expected_result": "LOW RISK"
            },
            {
                "name": "Very High Risk Case (Elderly with Severe Symptoms)",
                "input": [70, 1, 3, 180, 350, 1, 2, 100, 1, 3.0, 0, 3, 1],
                "expected_medical_score": "HIGH (8+)",
                "expected_result": "HIGH RISK"
            }
        ]
        
        results_summary = []
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n{'='*60}")
            print(f"TEST {i}: {test_case['name']}")
            print(f"{'='*60}")
            
            test_input = test_case['input']
            expected_result = test_case['expected_result']
            
            print("Input values:")
            feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
            for name, value in zip(feature_names, test_input):
                print(f"  {name}: {value}")
            
            # Calculate medical risk score
            medical_risk_score = predictor.calculate_medical_risk_score(test_input)
            print(f"\nMedical Risk Score: {medical_risk_score}")
            
            # Determine medical risk level
            if medical_risk_score <= 3:
                medical_risk_level = "LOW"
            elif medical_risk_score <= 7:
                medical_risk_level = "MODERATE"
            else:
                medical_risk_level = "HIGH"
            
            print(f"Medical Risk Level: {medical_risk_level}")
            
            # Get prediction
            results = predictor.predict(test_input)
            ensemble_result = results.get('Ensemble')
            
            if ensemble_result:
                ensemble_risk = "HIGH RISK" if ensemble_result['prediction'] == 1 else "LOW RISK"
                confidence = ensemble_result['probability']
                
                print(f"\n✅ FINAL RESULT: {ensemble_risk} (Confidence: {confidence:.1%})")
                
                # Check if result is correct
                is_correct = (ensemble_risk == expected_result)
                status = "✅ CORRECT" if is_correct else "❌ INCORRECT"
                
                print(f"{status}: Expected {expected_result}, Got {ensemble_risk}")
                
                results_summary.append({
                    "test": test_case['name'],
                    "medical_score": medical_risk_score,
                    "medical_level": medical_risk_level,
                    "expected": expected_result,
                    "actual": ensemble_risk,
                    "confidence": confidence,
                    "correct": is_correct
                })
            else:
                print("❌ ERROR: No ensemble result found")
                results_summary.append({
                    "test": test_case['name'],
                    "medical_score": medical_risk_score,
                    "medical_level": medical_risk_level,
                    "expected": expected_result,
                    "actual": "ERROR",
                    "confidence": 0,
                    "correct": False
                })
        
        # Print comprehensive summary
        print(f"\n{'='*80}")
        print("COMPREHENSIVE TEST SUMMARY")
        print(f"{'='*80}")
        
        correct_count = sum(1 for r in results_summary if r['correct'])
        total_count = len(results_summary)
        
        print(f"Overall Accuracy: {correct_count}/{total_count} ({correct_count/total_count*100:.1f}%)")
        
        for result in results_summary:
            status = "✅" if result['correct'] else "❌"
            print(f"{status} {result['test']}: {result['expected']} → {result['actual']} (Medical: {result['medical_level']}, Confidence: {result['confidence']:.1%})")
        
        print(f"\n{'='*80}")
        if correct_count == total_count:
            print("🎉 ALL TESTS PASSED! The system is working correctly.")
        else:
            print(f"⚠️  {total_count - correct_count} test(s) failed. System needs further adjustment.")
        
        return correct_count == total_count
        
    if __name__ == "__main__":
        success = test_comprehensive_fix()
        if success:
            print("\n✅ SYSTEM VERIFICATION COMPLETE - ALL TESTS PASSED!")
        else:
            print("\n❌ SYSTEM VERIFICATION FAILED - SOME TESTS FAILED!")
        
except ImportError as e:
    print(f"Import error: {e}")
    print("Please check if all required packages are installed:")
    print("pip install pandas numpy scikit-learn joblib")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

