import os
import pandas as pd

DATA_PATH = os.path.join(os.path.dirname(__file__), '../data/heart.csv')

FEATURES = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']

def load_heart_data():
    return pd.read_csv(DATA_PATH)

def get_feature_names():
    return FEATURES

















