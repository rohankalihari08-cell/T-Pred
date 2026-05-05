import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
import pickle
import random

class TravelPredictor:
    def __init__(self):
        self.destinations = [
            'Paris, France', 'Tokyo, Japan', 'New York, USA', 'Bali, Indonesia',
            'Rome, Italy', 'Dubai, UAE', 'London, UK', 'Bangkok, Thailand',
            'Barcelona, Spain', 'Sydney, Australia', 'Cape Town, South Africa',
            'Mumbai, India', 'Rio de Janeiro, Brazil', 'Istanbul, Turkey',
            'Amsterdam, Netherlands'
        ]
        
        self.model = self._train_model()
        self.scaler = StandardScaler()
        
    def _create_sample_data(self):
        """Generate sample training data"""
        np.random.seed(42)
        n_samples = 10000
        
        data = {
            'budget': np.random.choice([500, 1000, 2000, 5000, 10000], n_samples),
            'travelers': np.random.choice([1, 2, 3, 4], n_samples),
            'duration': np.random.choice([3, 7, 14, 21], n_samples),
            'season': np.random.choice(['summer', 'winter', 'spring', 'fall'], n_samples),
            'travel_style': np.random.choice(['adventure', 'relaxation', 'culture', 'food'], n_samples),
            'interests': np.random.choice(['history', 'beach', 'nature', 'nightlife', 'shopping'], n_samples)
        }
        
        df = pd.DataFrame(data)
        
        # Simple rule-based destination assignment
        def assign_destination(row):
            if row['budget'] < 1000:
                return random.choice(['Bangkok', 'Mumbai', 'Bali'])
            elif row['travel_style'] == 'beach':
                return random.choice(['Bali', 'Dubai', 'Rio'])
            elif row['interests'] == 'history':
                return random.choice(['Paris', 'Rome', 'Istanbul'])
            else:
                return random.choice(self.destinations)
        
        df['destination'] = df.apply(assign_destination, axis=1)
        return df
    
    def _train_model(self):
        """Train a simple ML model"""
        df = self._create_sample_data()
        
        # Encode categorical variables
        le_season = LabelEncoder()
        le_style = LabelEncoder()
        le_interests = LabelEncoder()
        le_dest = LabelEncoder()
        
        df['season_encoded'] = le_season.fit_transform(df['season'])
        df['style_encoded'] = le_style.fit_transform(df['travel_style'])
        df['interests_encoded'] = le_interests.fit_transform(df['interests'])
        df['destination_encoded'] = le_dest.fit_transform(df['destination'])
        
        # Features
        X = df[['budget', 'travelers', 'duration', 'season_encoded', 
                'style_encoded', 'interests_encoded']]
        y = df['destination_encoded']
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Train model
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_scaled, y)
        
        # Save encoders (in real app, save these)
        self.le_season = le_season
        self.le_style = le_style
        self.le_interests = le_interests
        self.le_dest = le_dest
        
        return model
    
    def predict_destinations(self, budget, travelers, duration, season, travel_style, interests):
        """Predict top destinations"""
        features = np.array([[budget, travelers, duration, 
                            self.le_season.transform([season])[0],
                            self.le_style.transform([travel_style])[0],
                            self.le_interests.transform([interests])[0]]])
        
        features_scaled = self.scaler.transform(features)
        predictions = self.model.predict_proba(features_scaled)[0]
        
        # Get top 5 destinations with probabilities
        top_indices = np.argsort(predictions)[-5:][::-1]
        top_destinations = [self.destinations[self.le_dest.inverse_transform([idx])[0]] 
                          for idx in top_indices]
        
        return top_destinations