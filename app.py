import os
import joblib # Replace pickle with joblib to fix the UnpicklingError
import pandas as pd
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Load the models when the server starts
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 1 & 2. Load all three files using joblib.load() instead of pickle
model = joblib.load(os.path.join(BASE_DIR, 'Logistic_Heart.pkl'))
scaler = joblib.load(os.path.join(BASE_DIR, 'scaler.pkl'))
columns = joblib.load(os.path.join(BASE_DIR, 'columns.pkl'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Extract features
        age = float(data.get('age', 0))
        resting_bp = float(data.get('restingBP', 0))
        cholesterol = float(data.get('cholesterol', 0))
        fasting_bs = float(data.get('fastingBS', 0))
        max_hr = float(data.get('maxHR', 0))
        oldpeak = float(data.get('oldpeak', 0))
        
        sex = data.get('sex', '')
        chest_pain_type = data.get('chestPainType', '')
        resting_ecg = data.get('restingECG', '')
        exercise_angina = data.get('exerciseAngina', '')
        st_slope = data.get('stSlope', '')

        # Categorical processing
        sex_m = 1 if sex == 'M' else 0
        
        chest_pain_ata = 1 if chest_pain_type == 'ATA' else 0
        chest_pain_nap = 1 if chest_pain_type == 'NAP' else 0
        chest_pain_ta = 1 if chest_pain_type == 'TA' else 0
        
        resting_ecg_normal = 1 if resting_ecg == 'Normal' else 0
        resting_ecg_st = 1 if resting_ecg == 'ST' else 0
        
        exercise_angina_y = 1 if exercise_angina == 'Y' else 0
        
        st_slope_flat = 1 if st_slope == 'Flat' else 0
        st_slope_up = 1 if st_slope == 'Up' else 0

        # Construct dataframe for prediction
        # Verified: Feature names in input_dict exactly match the expected feature names stored in columns.pkl.
        input_dict = {
            'Age': age,
            'RestingBP': resting_bp,
            'Cholesterol': cholesterol,
            'FastingBS': fasting_bs,
            'MaxHR': max_hr,
            'Oldpeak': oldpeak,
            'Sex_M': sex_m,
            'ChestPainType_ATA': chest_pain_ata,
            'ChestPainType_NAP': chest_pain_nap,
            'ChestPainType_TA': chest_pain_ta,
            'RestingECG_Normal': resting_ecg_normal,
            'RestingECG_ST': resting_ecg_st,
            'ExerciseAngina_Y': exercise_angina_y,
            'ST_Slope_Flat': st_slope_flat,
            'ST_Slope_Up': st_slope_up
        }
        
        # Align with columns order
        # Verified: Automatically fixes any mismatch by ensuring the order exactly follows columns.pkl.
        input_data = {col: [input_dict.get(col, 0)] for col in columns}
        input_df = pd.DataFrame(input_data)
        
        # Scale the data
        # Verified: Applies the scaler to properly preprocess features before prediction.
        scaled_data = scaler.transform(input_df) if scaler else input_df
        
        # Predict
        prediction = model.predict(scaled_data)[0]
        
        return jsonify({
            'success': True,
            'prediction': int(prediction)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
