import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from predictor import HeartDiseasePredictor

def test_medical_risk():
    print("=== TESTING MEDICAL RISK SCORE ===\n")
    
    # Create predictor instance
    predictor = HeartDiseasePredictor()
    
    # Test with the exact values from the image
    test_input = [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2]
    
    print("Testing with terminal output values:")
    feature_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
    for name, value in zip(feature_names, test_input):
        print(f"  {name}: {value}")
    
    # Calculate medical risk score
    medical_risk_score = predictor.calculate_medical_risk_score(test_input)
    print(f"\nMedical Risk Score: {medical_risk_score}")
    
    # Analyze each component
    age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal = test_input
    
    print("\n=== RISK SCORE BREAKDOWN ===")
    
    # Age risk
    age_risk = 0
    if age >= 65:
        age_risk = 3
    elif age >= 55:
        age_risk = 2
    elif age >= 45:
        age_risk = 1
    print(f"Age ({age}): +{age_risk}")
    
    # Gender risk
    gender_risk = 1 if sex == 1 else 0
    print(f"Gender ({sex}): +{gender_risk}")
    
    # Chest pain
    cp_risk = 0
    if cp >= 2:
        cp_risk = 3
    elif cp == 1:
        cp_risk = 1
    print(f"Chest Pain ({cp}): +{cp_risk}")
    
    # Blood pressure
    bp_risk = 0
    if trestbps >= 160:
        bp_risk = 3
    elif trestbps >= 140:
        bp_risk = 2
    elif trestbps >= 120:
        bp_risk = 1
    print(f"Blood Pressure ({trestbps}): +{bp_risk}")
    
    # Cholesterol
    chol_risk = 0
    if chol >= 300:
        chol_risk = 3
    elif chol >= 240:
        chol_risk = 2
    elif chol >= 200:
        chol_risk = 1
    print(f"Cholesterol ({chol}): +{chol_risk}")
    
    # Fasting blood sugar
    fbs_risk = 1 if fbs == 1 else 0
    print(f"Fasting Blood Sugar ({fbs}): +{fbs_risk}")
    
    # Resting ECG
    ecg_risk = 1 if restecg >= 1 else 0
    print(f"Resting ECG ({restecg}): +{ecg_risk}")
    
    # Max heart rate
    hr_risk = 0
    if thalach < 120:
        hr_risk = 2
    elif thalach < 140:
        hr_risk = 1
    print(f"Max Heart Rate ({thalach}): +{hr_risk}")
    
    # Exercise angina
    exang_risk = 2 if exang == 1 else 0
    print(f"Exercise Angina ({exang}): +{exang_risk}")
    
    # ST depression
    st_risk = 0
    if oldpeak >= 2:
        st_risk = 3
    elif oldpeak >= 1:
        st_risk = 1
    print(f"ST Depression ({oldpeak}): +{st_risk}")
    
    # Slope
    slope_risk = 0
    if slope == 0:
        slope_risk = 2
    elif slope == 1:
        slope_risk = 1
    print(f"Slope ({slope}): +{slope_risk}")
    
    # Major vessels
    vessels_risk = 0
    if ca >= 2:
        vessels_risk = 3
    elif ca == 1:
        vessels_risk = 1
    print(f"Major Vessels ({ca}): +{vessels_risk}")
    
    # Thalassemia
    thal_risk = 2 if thal <= 1 else 0
    print(f"Thalassemia ({thal}): +{thal_risk}")
    
    total_calculated = age_risk + gender_risk + cp_risk + bp_risk + chol_risk + fbs_risk + ecg_risk + hr_risk + exang_risk + st_risk + slope_risk + vessels_risk + thal_risk
    
    print(f"\nTotal Calculated Risk Score: {total_calculated}")
    print(f"Method Calculated Risk Score: {medical_risk_score}")
    
    if total_calculated == medical_risk_score:
        print("✅ Medical risk score calculation is CORRECT!")
    else:
        print("❌ Medical risk score calculation is INCORRECT!")
        print(f"Expected: {total_calculated}, Got: {medical_risk_score}")

if __name__ == "__main__":
    test_medical_risk()

