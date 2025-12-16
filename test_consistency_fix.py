import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from predictor import HeartDiseasePredictor
    
    def test_consistency_fix():
        print("=== TESTING CONSISTENCY FIX ===\n")
        
        # Create predictor instance
        predictor = HeartDiseasePredictor()
        
        # Test the problematic case
        test_input = [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2]
        
        print("Testing with the problematic input:")
        feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        for name, value in zip(feature_names, test_input):
            print(f"  {name}: {value}")
        
        # Calculate medical risk score
        medical_risk_score = predictor.calculate_medical_risk_score(test_input)
        print(f"\nMedical Risk Score: {medical_risk_score}")
        
        # Get prediction
        results = predictor.predict(test_input)
        
        print(f"\n=== PREDICTION RESULTS ===")
        all_high_risk = True
        all_low_risk = True
        
        for name, result in results.items():
            risk_level = "HIGH RISK" if result['prediction'] == 1 else "LOW RISK"
            print(f"{name}: {risk_level} (pred={result['prediction']}, prob={result['probability']:.2f})")
            
            if result['prediction'] == 0:
                all_high_risk = False
            else:
                all_low_risk = False
        
        # Check consistency
        ensemble_result = results.get('Ensemble')
        if ensemble_result:
            ensemble_risk = "HIGH RISK" if ensemble_result['prediction'] == 1 else "LOW RISK"
            confidence = ensemble_result['probability']
            
            print(f"\n=== CONSISTENCY ANALYSIS ===")
            
            if all_high_risk:
                print("✅ CONSISTENT: All models and ensemble show HIGH RISK")
            elif all_low_risk:
                print("✅ CONSISTENT: All models and ensemble show LOW RISK")
            else:
                # Check if ensemble matches majority
                high_risk_count = sum(1 for name, result in results.items() if name != 'Ensemble' and result['prediction'] == 1)
                low_risk_count = sum(1 for name, result in results.items() if name != 'Ensemble' and result['prediction'] == 0)
                
                if high_risk_count > low_risk_count and ensemble_result['prediction'] == 1:
                    print("✅ CONSISTENT: Ensemble matches majority (HIGH RISK)")
                elif low_risk_count > high_risk_count and ensemble_result['prediction'] == 0:
                    print("✅ CONSISTENT: Ensemble matches majority (LOW RISK)")
                else:
                    print("❌ INCONSISTENT: Ensemble doesn't match majority!")
                    print(f"   Individual models: {high_risk_count} HIGH RISK, {low_risk_count} LOW RISK")
                    print(f"   Ensemble: {ensemble_risk}")
            
            print(f"\nFinal Result: {ensemble_risk} (Confidence: {confidence:.1%})")
        
        print("\n" + "="*50)
        
        # Test a truly low-risk case
        print("\nTesting with truly low-risk input:")
        low_risk_input = [25, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2]
        
        for name, value in zip(feature_names, low_risk_input):
            print(f"  {name}: {value}")
        
        medical_risk_score_2 = predictor.calculate_medical_risk_score(low_risk_input)
        print(f"\nMedical Risk Score: {medical_risk_score_2}")
        
        results_2 = predictor.predict(low_risk_input)
        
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
            else:
                print("❌ FAILING: System should identify this as LOW RISK")
    
    if __name__ == "__main__":
        test_consistency_fix()
        
except ImportError as e:
    print(f"Import error: {e}")
    print("Please check if all required packages are installed:")
    print("pip install pandas numpy scikit-learn joblib")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

