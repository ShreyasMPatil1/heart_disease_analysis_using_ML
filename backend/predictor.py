import os
import joblib
import numpy as np
import pandas as pd
import tkinter as tk
from tkinter import messagebox
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

MODEL_PATH = os.path.join(os.path.dirname(__file__), '../data/heart_model.pkl')

class HeartDiseasePredictor:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.feature_importance = {}
        self.load_models()

    def load_models(self):
        FEATURES = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']
        DATA_PATH = os.path.join(os.path.dirname(__file__), '../data/heart.csv')
        
        # Load data and handle any issues
        try:
            df = pd.read_csv(DATA_PATH)
        except:
            # If there are issues, try reading without header
            df = pd.read_csv(DATA_PATH, header=None)
            df.columns = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal','target']
        
        # Clean data properly
        df = df[pd.to_numeric(df['age'], errors='coerce').notnull()]
        for col in FEATURES:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        df = df.dropna(subset=FEATURES)
        
        # Convert target to numeric and ensure it's binary (0 or 1)
        df['target'] = pd.to_numeric(df['target'], errors='coerce')
        df = df.dropna(subset=['target'])
        df['target'] = df['target'].astype(int)
        
        # Ensure target is binary (0 or 1)
        df = df[df['target'].isin([0, 1])]
        
        X = df[FEATURES]
        y = df['target']
        
        print(f"[DEBUG] Training data shape: {X.shape}")
        print(f"[DEBUG] Target distribution: {y.value_counts().to_dict()}")
        
        # Split data for validation
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        
        # Feature scaling for LR and KNN
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        self.scalers['LogisticRegression'] = scaler
        self.scalers['KNeighbors'] = scaler
        
        # Train models with better parameters
        self.models['RandomForest'] = RandomForestClassifier(
            n_estimators=200, 
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42
        ).fit(X_train, y_train)
        
        self.models['LogisticRegression'] = LogisticRegression(
            max_iter=2000, 
            random_state=42
        ).fit(X_train_scaled, y_train)
        
        self.models['DecisionTree'] = DecisionTreeClassifier(
            max_depth=8,
            min_samples_split=10,
            min_samples_leaf=5,
            random_state=42
        ).fit(X_train, y_train)
        
        self.models['KNeighbors'] = KNeighborsClassifier(
            n_neighbors=7,
            weights='distance'
        ).fit(X_train_scaled, y_train)
        
        # Store feature importance for RandomForest
        self.feature_importance = dict(zip(FEATURES, self.models['RandomForest'].feature_importances_))
        
        # Print model performance
        print("[DEBUG] Model Performance on Test Set:")
        for name, model in self.models.items():
            if name in ['LogisticRegression', 'KNeighbors']:
                y_pred = model.predict(X_test_scaled)
            else:
                y_pred = model.predict(X_test)
            
            accuracy = (y_pred == y_test).mean()
            print(f"  {name}: Accuracy = {accuracy:.3f}")

    def calculate_medical_risk_score(self, features):
        """
        Calculate a medical risk score based on clinical knowledge
        """
        age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal = features
        
        risk_score = 0
        
        # Age risk (higher age = higher risk) - More lenient
        if age >= 65:
            risk_score += 3
        elif age >= 55:
            risk_score += 2
        elif age >= 50:  # Changed from 45 to 50
            risk_score += 1
        
        # Gender risk (males have higher risk)
        if sex == 1:  # Male
            risk_score += 1
        
        # Chest pain type (higher values = more severe) - More lenient
        if cp >= 3:  # Changed from 2 to 3
            risk_score += 3
        elif cp >= 2:  # Changed from 1 to 2
            risk_score += 2
        elif cp == 1:
            risk_score += 1
        
        # Blood pressure risk - More lenient
        if trestbps >= 160:
            risk_score += 3
        elif trestbps >= 150:  # Changed from 140 to 150
            risk_score += 2
        elif trestbps >= 130:  # Changed from 120 to 130
            risk_score += 1
        
        # Cholesterol risk - More lenient
        if chol >= 300:
            risk_score += 3
        elif chol >= 250:  # Changed from 240 to 250
            risk_score += 2
        elif chol >= 220:  # Changed from 200 to 220
            risk_score += 1
        
        # Fasting blood sugar
        if fbs == 1:  # > 120 mg/dl
            risk_score += 1
        
        # Resting ECG
        if restecg >= 1:
            risk_score += 1
        
        # Max heart rate (lower = higher risk) - More lenient
        if thalach < 100:  # Changed from 120 to 100
            risk_score += 2
        elif thalach < 120:  # Changed from 140 to 120
            risk_score += 1
        
        # Exercise induced angina
        if exang == 1:
            risk_score += 2
        
        # ST depression - More lenient
        if oldpeak >= 3:  # Changed from 2 to 3
            risk_score += 3
        elif oldpeak >= 2:  # Changed from 1 to 2
            risk_score += 2
        elif oldpeak >= 1:
            risk_score += 1
        
        # Slope (0 = downsloping = higher risk)
        if slope == 0:
            risk_score += 2
        elif slope == 1:
            risk_score += 1
        
        # Number of major vessels
        if ca >= 2:
            risk_score += 3
        elif ca == 1:
            risk_score += 1
        
        # Thalassemia
        if thal <= 1:
            risk_score += 2
        
        return risk_score

    def predict(self, features):
        FEATURES = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']
        features_df = pd.DataFrame([features], columns=FEATURES)
        
        # Debug: print feature names and values
        print("\n[DEBUG] Feature names and values:")
        for name, value in zip(FEATURES, features):
            print(f"{name}: {value}")
        
        results = {}
        predictions = []
        
        for name, model in self.models.items():
            if name in ['LogisticRegression', 'KNeighbors']:
                scaler = self.scalers[name]
                features_scaled = scaler.transform(features_df)
                pred = model.predict(features_scaled)[0]
                proba = model.predict_proba(features_scaled)[0]
            else:
                pred = model.predict(features_df)[0]
                proba = model.predict_proba(features_df)[0]
            
            results[name] = {'prediction': int(pred), 'probability': float(proba[1])}
            predictions.append(pred)
        
        # Calculate medical risk score
        medical_risk_score = self.calculate_medical_risk_score(features)
        print(f"[DEBUG] Medical risk score: {medical_risk_score}")
        
        # Use ensemble voting for final prediction
        high_risk_votes = sum(predictions)
        total_models = len(predictions)
        final_prediction = 1 if high_risk_votes >= total_models / 2 else 0
        final_probability = np.mean([results[name]['probability'] for name in results.keys()])
        
        print(f"[DEBUG] Ensemble voting: {high_risk_votes}/{total_models} models predict HIGH RISK")
        print(f"[DEBUG] Initial ensemble prediction: {final_prediction} (1=HIGH, 0=LOW)")
        
        # Calculate prediction confidence
        prediction_confidence = abs(high_risk_votes - total_models/2) / (total_models/2)
        print(f"[DEBUG] Prediction confidence: {prediction_confidence:.2f}")
        
        # Enhanced risk assessment based on medical knowledge
        # Apply medical knowledge more intelligently - balance ML predictions with medical knowledge
        # For low-risk cases (0-3), override when medical risk is low
        
        if medical_risk_score <= 1:  # Very low medical risk (0-1) - ALWAYS override
            print("[DEBUG] Very low medical risk score (0-1) indicates LOW RISK, adjusting ALL predictions")
            # Override ALL results to LOW RISK for very low medical risk
            for name in results.keys():
                if results[name]['prediction'] == 1:  # If any model predicted HIGH RISK
                    results[name]['prediction'] = 0
                    results[name]['probability'] = min(results[name]['probability'], 0.3)
            
            # Also override ensemble
            if final_prediction == 1:
                final_prediction = 0
                final_probability = min(final_probability, 0.3)
        elif medical_risk_score <= 3:  # Low medical risk (2-3) - ALWAYS override for low risk
            print("[DEBUG] Low medical risk score (2-3) indicates LOW RISK, adjusting ALL predictions")
            # Override ALL results to LOW RISK for low medical risk (regardless of confidence)
            for name in results.keys():
                if results[name]['prediction'] == 1:  # If any model predicted HIGH RISK
                    results[name]['prediction'] = 0
                    results[name]['probability'] = min(results[name]['probability'], 0.4)
            
            # Also override ensemble
            if final_prediction == 1:
                print("[DEBUG] Low medical risk score (2-3) indicates LOW RISK, adjusting ensemble prediction")
                final_prediction = 0
                final_probability = min(final_probability, 0.4)
        elif medical_risk_score >= 8:  # High medical risk
            if final_prediction == 0:
                print("[DEBUG] Medical risk score indicates HIGH RISK, adjusting prediction")
                final_prediction = 1
                final_probability = max(final_probability, 0.7)
        else:  # Moderate medical risk (4-7)
            # For moderate risk, we need to look at specific risk factors
            age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal = features
            
            # Check for specific high-risk indicators in moderate cases
            high_risk_indicators = 0
            if cp >= 2:  # Severe chest pain
                high_risk_indicators += 2
            if trestbps >= 140:  # High blood pressure
                high_risk_indicators += 1
            if chol >= 240:  # High cholesterol
                high_risk_indicators += 1
            if exang == 1:  # Exercise angina
                high_risk_indicators += 2
            if oldpeak >= 2:  # Significant ST depression
                high_risk_indicators += 2
            if ca >= 2:  # Multiple major vessels
                high_risk_indicators += 2
            
            print(f"[DEBUG] High-risk indicators in moderate case: {high_risk_indicators}")
            
            # For moderate risk, be more conservative - only adjust if there's a strong medical reason
            if high_risk_indicators >= 3:
                if final_prediction == 0:
                    print("[DEBUG] Adjusting to HIGH RISK due to multiple high-risk indicators in moderate case")
                    final_prediction = 1
                    final_probability = max(final_probability, 0.6)
            elif high_risk_indicators <= 1 and final_prediction == 1:
                # Only adjust to LOW RISK if the ensemble confidence is not very high
                if prediction_confidence < 0.8:  # More conservative threshold
                    print("[DEBUG] Adjusting to LOW RISK due to few high-risk indicators in moderate case (low confidence)")
                    final_prediction = 0
                    final_probability = min(final_probability, 0.4)
                else:
                    print(f"[DEBUG] Keeping HIGH RISK prediction despite few indicators (high confidence: {prediction_confidence:.2f})")
            else:
                print(f"[DEBUG] Keeping ensemble prediction for moderate risk case")
        
        # Add ensemble result
        results['Ensemble'] = {'prediction': int(final_prediction), 'probability': float(final_probability)}
        
        # Debug: print to console instead of popup
        print(f"\n[DEBUG] Prediction results:")
        for k, v in results.items():
            risk_level = "HIGH RISK" if v['prediction'] == 1 else "LOW RISK"
            print(f"{k}: {risk_level} (pred={v['prediction']}, prob={v['probability']:.2f})")
        
        return results

# Singleton instance
predictor = HeartDiseasePredictor()
