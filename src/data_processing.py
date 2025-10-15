"""
Data processing utilities for Vietnam Air Quality analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class AirQualityProcessor:
    """Class for processing air quality data"""
    
    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
        
    def load_data(self):
        """Load air quality data"""
        try:
            self.df = pd.read_csv(self.data_path)
            print(f"Data loaded successfully: {self.df.shape}")
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def clean_data(self):
        """Clean and preprocess the data"""
        if self.df is None:
            print("No data loaded. Please load data first.")
            return False
        
        # Convert date column
        if 'date' in self.df.columns:
            self.df['date'] = pd.to_datetime(self.df['date'])
        
        # Handle missing values
        numeric_columns = self.df.select_dtypes(include=[np.number]).columns
        self.df[numeric_columns] = self.df[numeric_columns].fillna(self.df[numeric_columns].mean())
        
        # Remove outliers using IQR method
        for col in ['pm25', 'pm10', 'co', 'no2', 'so2']:
            if col in self.df.columns:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                self.df = self.df[(self.df[col] >= lower_bound) & (self.df[col] <= upper_bound)]
        
        print("Data cleaning completed!")
        return True
    
    def create_features(self):
        """Create engineered features"""
        if self.df is None:
            print("No data loaded. Please load data first.")
            return False
        
        # Sort by date and city
        self.df = self.df.sort_values(['city', 'date'])
        
        # Create temporal features
        self.df['year'] = self.df['date'].dt.year
        self.df['month'] = self.df['date'].dt.month
        self.df['day'] = self.df['date'].dt.day
        self.df['dayofweek'] = self.df['date'].dt.dayofweek
        self.df['dayofyear'] = self.df['date'].dt.dayofyear
        self.df['is_weekend'] = (self.df['dayofweek'] >= 5).astype(int)
        
        # Create lag features
        for lag in [1, 2, 3, 7]:
            self.df[f'pm25_lag_{lag}'] = self.df.groupby('city')['pm25'].shift(lag)
            self.df[f'pm10_lag_{lag}'] = self.df.groupby('city')['pm10'].shift(lag)
        
        # Create rolling averages
        for window in [3, 7, 14]:
            self.df[f'pm25_rolling_{window}'] = self.df.groupby('city')['pm25'].rolling(window=window).mean().reset_index(0, drop=True)
            self.df[f'pm10_rolling_{window}'] = self.df.groupby('city')['pm10'].rolling(window=window).mean().reset_index(0, drop=True)
        
        # Create weather interaction features
        if 'temperature' in self.df.columns and 'humidity' in self.df.columns:
            self.df['temp_humidity_interaction'] = self.df['temperature'] * self.df['humidity']
            self.df['temp_squared'] = self.df['temperature'] ** 2
        
        # Create pollution ratios
        if 'pm10' in self.df.columns and 'pm25' in self.df.columns:
            self.df['pm_ratio'] = self.df['pm25'] / (self.df['pm10'] + 1e-6)
        
        # Create seasonal features
        self.df['season'] = self.df['month'].map({
            12: 'Winter', 1: 'Winter', 2: 'Winter',
            3: 'Spring', 4: 'Spring', 5: 'Spring',
            6: 'Summer', 7: 'Summer', 8: 'Summer',
            9: 'Fall', 10: 'Fall', 11: 'Fall'
        })
        
        print("Feature engineering completed!")
        return True
    
    def get_processed_data(self):
        """Return the processed dataframe"""
        return self.df
    
    def save_processed_data(self, output_path):
        """Save processed data to CSV"""
        if self.df is not None:
            self.df.to_csv(output_path, index=False)
            print(f"Processed data saved to {output_path}")
            return True
        return False

def create_weather_correlation_features(df):
    """Create weather correlation features"""
    if 'temperature' in df.columns and 'humidity' in df.columns:
        # Temperature-humidity index
        df['temp_humidity_index'] = df['temperature'] - 0.55 * (1 - df['humidity']/100) * (df['temperature'] - 14.5)
        
        # Wind chill factor
        if 'wind_speed' in df.columns:
            df['wind_chill'] = 13.12 + 0.6215 * df['temperature'] - 11.37 * (df['wind_speed'] ** 0.16) + 0.3965 * df['temperature'] * (df['wind_speed'] ** 0.16)
    
    return df

def create_pollution_categories(df):
    """Create pollution level categories based on PM2.5"""
    def categorize_pm25(pm25):
        if pm25 <= 12:
            return 'Good'
        elif pm25 <= 35:
            return 'Moderate'
        elif pm25 <= 55:
            return 'Unhealthy for Sensitive Groups'
        elif pm25 <= 150:
            return 'Unhealthy'
        else:
            return 'Hazardous'
    
    df['pm25_category'] = df['pm25'].apply(categorize_pm25)
    return df

def main():
    """Main processing function"""
    # Initialize processor
    processor = AirQualityProcessor('../data/raw/vietnam_air_quality_sample.csv')
    
    # Load and process data
    if processor.load_data():
        processor.clean_data()
        processor.create_features()
        
        # Additional processing
        df = processor.get_processed_data()
        df = create_weather_correlation_features(df)
        df = create_pollution_categories(df)
        
        # Save processed data
        processor.save_processed_data('../data/processed/vietnam_air_quality_processed.csv')
        
        print("Data processing completed successfully!")
        print(f"Final dataset shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")

if __name__ == "__main__":
    main()
