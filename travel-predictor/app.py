from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import pickle
import os
from ml_model import TravelPredictor

app = Flask(__name__)

# Initialize ML model
model = TravelPredictor()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Extract features
        features = {
            'budget': float(data['budget']),
            'travelers': int(data['travelers']),
            'duration': int(data['duration']),
            'season': data['season'],
            'travel_style': data['travel_style'],
            'interests': data['interests']
        }
        
        # Predict destinations
        predictions = model.predict_destinations(**features)
        
        return jsonify({
            'success': True,
            'destinations': predictions[:5]  # Top 5 recommendations
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)