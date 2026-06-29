import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

# Rules based on crop_rules.pl to generate synthetic data
crop_rules = {
    'rice': {'N': (50, 140), 'P': (20, 140), 'K': (20, 140), 'T': (20, 35), 'H': (70, 100), 'R': (100, 300), 'PH': (5.5, 7.0), 'Soil': 'black'},
    'groundnut': {'N': (20, 140), 'P': (40, 140), 'K': (20, 140), 'T': (25, 35), 'H': (40, 100), 'R': (50, 100), 'PH': (6.0, 6.5), 'Soil': 'red'},
    'wheat': {'N': (40, 140), 'P': (40, 140), 'K': (30, 140), 'T': (15, 25), 'H': (50, 100), 'R': (40, 80), 'PH': (6.0, 7.5), 'Soil': 'clay'},
    'maize': {'N': (60, 140), 'P': (30, 140), 'K': (20, 140), 'T': (18, 30), 'H': (50, 100), 'R': (60, 120), 'PH': (5.8, 7.0), 'Soil': 'sandy'},
    'cotton': {'N': (30, 140), 'P': (30, 140), 'K': (30, 140), 'T': (21, 32), 'H': (50, 100), 'R': (70, 110), 'PH': (5.8, 8.0), 'Soil': 'loamy'},
    'sugarcane': {'N': (70, 140), 'P': (40, 140), 'K': (40, 140), 'T': (20, 35), 'H': (60, 100), 'R': (150, 250), 'PH': (6.5, 7.5), 'Soil': 'black'},
    'jute': {'N': (60, 140), 'P': (30, 140), 'K': (30, 140), 'T': (25, 35), 'H': (70, 100), 'R': (150, 250), 'PH': (6.0, 7.5), 'Soil': 'loamy'},
    'bajra': {'N': (20, 140), 'P': (20, 140), 'K': (10, 140), 'T': (25, 35), 'H': (30, 100), 'R': (20, 60), 'PH': (5.5, 8.0), 'Soil': 'sandy'},
    'barley': {'N': (30, 140), 'P': (20, 140), 'K': (20, 140), 'T': (10, 20), 'H': (40, 100), 'R': (20, 50), 'PH': (6.0, 8.0), 'Soil': 'clay'},
    'ragi': {'N': (20, 140), 'P': (20, 140), 'K': (10, 140), 'T': (20, 30), 'H': (40, 100), 'R': (50, 100), 'PH': (5.5, 7.0), 'Soil': 'red'}
}

SAMPLES_PER_CROP = 500

print("Generating synthetic agricultural data...")
data = []

for crop, rules in crop_rules.items():
    for _ in range(SAMPLES_PER_CROP):
        sample = {
            'N': np.random.randint(rules['N'][0], rules['N'][1] + 1),
            'P': np.random.randint(rules['P'][0], rules['P'][1] + 1),
            'K': np.random.randint(rules['K'][0], rules['K'][1] + 1),
            'T': np.random.randint(rules['T'][0], rules['T'][1] + 1),
            'H': np.random.randint(rules['H'][0], rules['H'][1] + 1),
            'R': np.random.randint(rules['R'][0], rules['R'][1] + 1),
            'PH': round(np.random.uniform(rules['PH'][0], rules['PH'][1]), 2),
            'Soil': rules['Soil'],
            'Crop': crop
        }
        data.append(sample)

df = pd.DataFrame(data)

# Encode Soil
soil_encoder = LabelEncoder()
df['Soil_Encoded'] = soil_encoder.fit_transform(df['Soil'])

# Features and target
X = df[['N', 'P', 'K', 'T', 'H', 'R', 'PH', 'Soil_Encoded']]
y = df['Crop']

print("Training Random Forest Classifier...")
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X, y)

print("Training complete. Accuracy on training set:", rf_model.score(X, y))

# Save models
joblib.dump(rf_model, 'rf_model.pkl')
joblib.dump(soil_encoder, 'soil_encoder.pkl')
print("Model and encoder saved to rf_model.pkl and soil_encoder.pkl.")
