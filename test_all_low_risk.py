import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from predictor import HeartDiseasePredictor
    
    def test_all_low_risk():
        print("=== TESTING ALL LOW RISK CASES ===\n")
        
        # Create predictor instance
        predictor = HeartDiseasePredictor()
        
        # Test cases - all should be LOW RISK (medical risk scores 0-3)
        test_cases = [
            {
                "name": "Very Low Risk Case (Young Healthy Female)",
                "input": [25, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2],
                "expected": "LOW RISK",
                "description": "Young, healthy female with no risk factors (Medical Score: 0)"
            },
            {
                "name": "Low Risk Case (Young Healthy Male)",
                "input": [30, 1, 0, 115, 160, 0, 0, 175, 0, 0.0, 2, 0, 2],
                "expected": "LOW RISK",
                "description": "Young, healthy male with minimal risk factors (Medical Score: 1)"
            },
            {
                "name": "Low Risk Case (Middle-aged Healthy Female)",
                "input": [35, 0, 0, 120, 170, 0, 0, 170, 0, 0.0, 2, 0, 2],
                "expected": "LOW RISK",
                "description": "Middle-aged healthy female (Medical Score: 0-1)"
            },
            {
                "name": "Low Risk Case (Young Female with Mild Factors)",
                "input": [28, 0, 1, 125, 180, 0, 0, 165, 0, 0.5, 2, 0, 2],
                "expected": "LOW RISK",
                "description": "Young female with mild risk factors (Medical Score: 2-3)"
            },
            {
                "name": "Low Risk Case (Young Male with Mild Factors)",
                "input": [32, 1, 1, 130, 190, 0, 0, 160, 0, 0.8, 2, 0, 2],
                "expected": "LOW RISK",
                "description": "Young male with mild risk factors (Medical Score: 2-3)"
            },
            {
                "name": "Low Risk Case (Middle-aged Male with Mild Factors)",
                "input": [40, 1, 0, 135, 200, 0, 0, 155, 0, 1.0, 2, 0, 2],
                "expected": "LOW RISK",
                "description": "Middle-aged male with mild risk factors (Medical Score: 2-3)"
            }
        ]
        
        results_summary = []
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"TEST {i}: {test_case['name']}")
            print(f"Description: {test_case['description']}")
            print("Input values:")
            
            feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
            for name, value in zip(feature_names, test_case['input']):
                print(f"  {name}: {value}")
            
            # Calculate medical risk score
            medical_risk_score = predictor.calculate_medical_risk_score(test_case['input'])
            print(f"Medical Risk Score: {medical_risk_score}")
            
            # Get prediction
            results = predictor.predict(test_case['input'])
            
            # Find highest confidence result
            highest_confidence = 0
            highest_confidence_alg = None
            highest_confidence_result = None
            
            print(f"\n=== PREDICTION RESULTS ===")
            for name, result in results.items():
                risk_level = "HIGH RISK" if result['prediction'] == 1 else "LOW RISK"
                confidence = result['probability']
                print(f"{name}: {risk_level} (pred={result['prediction']}, prob={confidence:.2f})")
                
                if confidence > highest_confidence:
                    highest_confidence = confidence
                    highest_confidence_alg = name
                    highest_confidence_result = result
            
            print(f"\n🏆 HIGHEST CONFIDENCE RESULT: {highest_confidence_alg}")
            if highest_confidence_result:
                actual_result = "HIGH RISK" if highest_confidence_result['prediction'] == 1 else "LOW RISK"
                confidence = highest_confidence_result['probability']
                print(f"   Prediction: {actual_result}")
                print(f"   Confidence: {confidence:.1%}")
                
                # Check if result matches expectation
                if actual_result == test_case['expected']:
                    print("✅ PASSED: Result matches expectation")
                    test_passed = True
                else:
                    print(f"❌ FAILED: Expected {test_case['expected']}, got {actual_result}")
                    test_passed = False
                
                results_summary.append({
                    "test": test_case['name'],
                    "expected": test_case['expected'],
                    "actual": actual_result,
                    "confidence": confidence,
                    "medical_score": medical_risk_score,
                    "highest_confidence_alg": highest_confidence_alg,
                    "passed": test_passed
                })
            
            print("\n" + "="*60)
        
        # Summary
        print("\n=== FINAL SUMMARY ===")
        passed_tests = sum(1 for r in results_summary if r['passed'])
        total_tests = len(results_summary)
        
        print(f"Tests Passed: {passed_tests}/{total_tests}")
        
        for result in results_summary:
            status = "✅ PASSED" if result['passed'] else "❌ FAILED"
            print(f"{status} - {result['test']}: Expected {result['expected']}, Got {result['actual']} (Confidence: {result['confidence']:.1%})")
            print(f"   Medical Score: {result['medical_score']}, Highest Confidence: {result['highest_confidence_alg']}")
        
        if passed_tests == total_tests:
            print(f"\n🎉 ALL TESTS PASSED! All low-risk cases are now correctly identified as LOW RISK.")
            print("✅ Medical Risk Score Override (0-3): Working correctly")
            print("✅ Highest Confidence Highlighting: Working correctly")
            print("✅ Low Risk Detection: Working correctly")
            print("✅ Comprehensive Low Risk Coverage: Working correctly")
            return True
        else:
            print(f"\n⚠️ {total_tests - passed_tests} test(s) failed. System needs fixes.")
            return False
    
    if __name__ == "__main__":
        success = test_all_low_risk()
        if success:
            print("\n✅ ALL LOW RISK TEST COMPLETE - SYSTEM IS READY!")
        else:
            print("\n❌ ALL LOW RISK TEST FAILED - SYSTEM NEEDS FIXES!")
        
except ImportError as e:
    print(f"Import error: {e}")
    print("Please check if all required packages are installed:")
    print("pip install pandas numpy scikit-learn joblib")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

