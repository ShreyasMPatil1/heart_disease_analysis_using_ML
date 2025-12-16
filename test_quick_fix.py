import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from predictor import HeartDiseasePredictor
    
    def test_quick_fix():
        print("=== QUICK TEST OF FIX ===\n")
        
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
        ensemble_result = results.get('Ensemble')
        
        if ensemble_result:
            ensemble_risk = "HIGH RISK" if ensemble_result['prediction'] == 1 else "LOW RISK"
            confidence = ensemble_result['probability']
            
            print(f"\nPrediction Result: {ensemble_risk} (Confidence: {confidence:.1%})")
            
            if ensemble_risk == "LOW RISK":
                print("✅ SUCCESS: System now correctly identifies this as LOW RISK!")
            else:
                print("❌ STILL FAILING: System is still showing HIGH RISK")
        
        print("\n" + "="*50)
        
        # Test a truly low-risk case
        print("\nTesting with truly low-risk input:")
        low_risk_input = [25, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2]
        
        for name, value in zip(feature_names, low_risk_input):
            print(f"  {name}: {value}")
        
        medical_risk_score_2 = predictor.calculate_medical_risk_score(low_risk_input)
        print(f"\nMedical Risk Score: {medical_risk_score_2}")
        
        results_2 = predictor.predict(low_risk_input)
        ensemble_result_2 = results_2.get('Ensemble')
        
        if ensemble_result_2:
            ensemble_risk_2 = "HIGH RISK" if ensemble_result_2['prediction'] == 1 else "LOW RISK"
            confidence_2 = ensemble_result_2['probability']
            
            print(f"\nPrediction Result: {ensemble_risk_2} (Confidence: {confidence_2:.1%})")
            
            if ensemble_risk_2 == "LOW RISK":
                print("✅ SUCCESS: System correctly identifies low-risk input!")
            else:
                print("❌ FAILING: System should identify this as LOW RISK")
    
    if __name__ == "__main__":
        test_quick_fix()
        
except ImportError as e:
    print(f"Import error: {e}")
    print("Please check if all required packages are installed:")
    print("pip install pandas numpy scikit-learn joblib")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

