import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from predictor import HeartDiseasePredictor
    import pandas as pd
    
    def test_field_validation():
        print("=== FIELD VALIDATION TEST ===\n")
        
        # Load the actual data to understand the field meanings
        data_path = os.path.join(os.path.dirname(__file__), 'data/heart.csv')
        df = pd.read_csv(data_path)
        
        print("=== FIELD DESCRIPTIONS ===")
        print("age: Age in years")
        print("sex: 1 = Male, 0 = Female")
        print("cp: Chest pain type - 0=Typical Angina, 1=Atypical, 2=Non-anginal, 3=Asymptomatic")
        print("trestbps: Resting blood pressure (mm Hg)")
        print("chol: Serum cholesterol (mg/dl)")
        print("fbs: Fasting blood sugar > 120 mg/dl (1=yes, 0=no)")
        print("restecg: Resting ECG - 0=Normal, 1=ST-T abnormality, 2=LV hypertrophy")
        print("thalach: Maximum heart rate achieved")
        print("exang: Exercise induced angina (1=yes, 0=no)")
        print("oldpeak: ST depression induced by exercise")
        print("slope: Slope of peak exercise ST segment - 0=Upsloping, 1=Flat, 2=Downsloping")
        print("ca: Number of major vessels colored by fluoroscopy (0-3)")
        print("thal: Thalassemia - 0=Normal, 1=Fixed defect, 2=Reversible, 3=N/A")
        
        print("\n=== DATA ANALYSIS ===")
        print(f"Total records: {len(df)}")
        print(f"Target distribution: {df['target'].value_counts().to_dict()}")
        
        # Analyze low-risk vs high-risk patterns
        low_risk = df[df['target'] == 0]
        high_risk = df[df['target'] == 1]
        
        print(f"\nLow-risk records (target=0): {len(low_risk)}")
        print(f"High-risk records (target=1): {len(high_risk)}")
        
        # Show typical low-risk and high-risk profiles
        print("\n=== TYPICAL PROFILES ===")
        
        print("\nTypical LOW-RISK profile (target=0):")
        low_risk_sample = low_risk.iloc[0]
        for col in ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']:
            print(f"  {col}: {low_risk_sample[col]}")
        
        print("\nTypical HIGH-RISK profile (target=1):")
        high_risk_sample = high_risk.iloc[0]
        for col in ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']:
            print(f"  {col}: {high_risk_sample[col]}")
        
        # Test with truly low-risk values based on data analysis
        print("\n=== TESTING WITH CORRECT LOW-RISK VALUES ===")
        
        # Based on data analysis, truly low-risk values should be:
        # - Young age (20-40)
        # - Female (0)
        # - No chest pain (0)
        # - Normal BP (100-120)
        # - Normal cholesterol (150-200)
        # - Normal fasting sugar (0)
        # - Normal ECG (0)
        # - High max heart rate (160-200)
        # - No exercise angina (0)
        # - No ST depression (0.0)
        # - Normal slope (2)
        # - No major vessels (0)
        # - Normal thalassemia (2)
        
        truly_low_risk = [25, 0, 0, 110, 150, 0, 0, 180, 0, 0.0, 2, 0, 2]
        
        print("Truly low-risk input (based on data analysis):")
        feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        for name, value in zip(feature_names, truly_low_risk):
            print(f"  {name}: {value}")
        
        # Test the predictor
        predictor = HeartDiseasePredictor()
        
        medical_risk_score = predictor.calculate_medical_risk_score(truly_low_risk)
        print(f"\nMedical Risk Score: {medical_risk_score}")
        
        results = predictor.predict(truly_low_risk)
        ensemble_result = results.get('Ensemble')
        
        if ensemble_result:
            ensemble_risk = "HIGH RISK" if ensemble_result['prediction'] == 1 else "LOW RISK"
            confidence = ensemble_result['probability']
            
            print(f"\nPrediction Result: {ensemble_risk} (Confidence: {confidence:.1%})")
            
            if ensemble_risk == "LOW RISK":
                print("✅ CORRECT: System correctly identified low-risk input")
            else:
                print("❌ INCORRECT: System should have identified this as LOW RISK")
                print("This indicates the model needs retraining or the data interpretation is wrong")
        
        # Test with the problematic input from before
        print("\n=== TESTING PROBLEMATIC INPUT ===")
        problematic_input = [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2]
        
        print("Problematic input (moderate risk):")
        for name, value in zip(feature_names, problematic_input):
            print(f"  {name}: {value}")
        
        medical_risk_score_2 = predictor.calculate_medical_risk_score(problematic_input)
        print(f"\nMedical Risk Score: {medical_risk_score_2}")
        
        results_2 = predictor.predict(problematic_input)
        ensemble_result_2 = results_2.get('Ensemble')
        
        if ensemble_result_2:
            ensemble_risk_2 = "HIGH RISK" if ensemble_result_2['prediction'] == 1 else "LOW RISK"
            confidence_2 = ensemble_result_2['probability']
            
            print(f"\nPrediction Result: {ensemble_risk_2} (Confidence: {confidence_2:.1%})")
            
            if ensemble_risk_2 == "HIGH RISK":
                print("✅ CORRECT: System correctly identified moderate-to-high risk input")
            else:
                print("❌ INCORRECT: System should have identified this as HIGH RISK")
        
        print("\n=== RECOMMENDATIONS ===")
        print("1. Verify that the input values match the expected ranges")
        print("2. Check if the model was trained on the correct data")
        print("3. Ensure the medical risk score calculation is accurate")
        print("4. Consider retraining the model with balanced data")
        
    if __name__ == "__main__":
        test_field_validation()
        
except ImportError as e:
    print(f"Import error: {e}")
    print("Please check if all required packages are installed:")
    print("pip install pandas numpy scikit-learn joblib")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

