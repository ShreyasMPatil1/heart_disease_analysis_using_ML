import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, classification_report

DATA_PATH = os.path.join(os.path.dirname(__file__), '../data/heart.csv')
MODEL_PATH = os.path.join(os.path.dirname(__file__), '../data/heart_model.pkl')

FEATURES = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']
TARGET = 'target'

def train_and_save_model():
    df = pd.read_csv(DATA_PATH)
    # Remove rows where any feature column is not numeric (e.g., header rows)
    df = df[pd.to_numeric(df['age'], errors='coerce').notnull()]
    for col in FEATURES:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df = df.dropna(subset=FEATURES)
    X = df[FEATURES]
    y = df[TARGET]
    model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)
    return model

if __name__ == '__main__':
    df = pd.read_csv(DATA_PATH)
    df = df[pd.to_numeric(df['age'], errors='coerce').notnull()]
    for col in FEATURES:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df = df.dropna(subset=FEATURES)
    X = df[FEATURES]
    y = df[TARGET]
    models = {
        'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced'),
        'LogisticRegression': LogisticRegression(max_iter=1000, random_state=42),
        'DecisionTree': DecisionTreeClassifier(random_state=42, class_weight='balanced'),
        'KNeighbors': KNeighborsClassifier(n_neighbors=5)
    }
    for name, model in models.items():
        model.fit(X, y)
        preds = model.predict(X)
        print(f'\n=== {name} ===')
        print('Confusion Matrix:')
        print(confusion_matrix(y, preds))
        print('Classification Report:')
        print(classification_report(y, preds))
