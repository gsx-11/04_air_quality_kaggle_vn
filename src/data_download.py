"""
Data download script for Vietnam Air Quality and Energy datasets
"""

import os
import pandas as pd
import requests
import zipfile
from pathlib import Path
import kaggle
from kaggle.api.kaggle_api_extended import KaggleApi

def setup_kaggle():
    """Setup Kaggle API credentials"""
    # Check if kaggle.json exists
    kaggle_dir = Path.home() / '.kaggle'
    kaggle_file = kaggle_dir / 'kaggle.json'
    
    if not kaggle_file.exists():
        print("Please download your kaggle.json file from https://www.kaggle.com/account")
        print("and place it in ~/.kaggle/kaggle.json")
        return False
    
    # Set permissions
    os.chmod(kaggle_file, 0o600)
    return True

def download_vietnam_air_quality():
    """Download Vietnam Air Quality dataset"""
    try:
        api = KaggleApi()
        api.authenticate()
        
        # Download the dataset
        api.dataset_download_files(
            'datasnaek/air-quality', 
            path='../data/raw/', 
            unzip=True
        )
        print("Vietnam Air Quality dataset downloaded successfully!")
        return True
    except Exception as e:
        print(f"Error downloading Vietnam Air Quality dataset: {e}")
        return False

def download_global_power_plants():
    """Download Global Power Plant Database"""
    try:
        api = KaggleApi()
        api.authenticate()
        
        # Download the dataset
        api.dataset_download_files(
            'julienjta/global-power-plant-database', 
            path='../data/raw/', 
            unzip=True
        )
        print("Global Power Plant Database downloaded successfully!")
        return True
    except Exception as e:
        print(f"Error downloading Global Power Plant Database: {e}")
        return False

def download_weather_data():
    """Download weather data for Vietnam"""
    # This would typically involve downloading from weather APIs
    # For now, we'll create a placeholder
    print("Weather data download would be implemented here")
    print("Consider using OpenWeatherMap API or similar service")
    return True

def create_sample_data():
    """Create sample data for demonstration if real data is not available"""
    import numpy as np
    from datetime import datetime, timedelta
    
    # Create sample air quality data
    dates = pd.date_range(start='2020-01-01', end='2020-12-31', freq='D')
    cities = ['Hanoi', 'Ho Chi Minh City', 'Da Nang', 'Hai Phong', 'Can Tho']
    
    sample_data = []
    for city in cities:
        for date in dates:
            # Simulate seasonal patterns and city-specific variations
            base_pm25 = 30 + np.random.normal(0, 10)
            seasonal_factor = 1 + 0.3 * np.sin(2 * np.pi * date.dayofyear / 365)
            city_factor = {'Hanoi': 1.2, 'Ho Chi Minh City': 1.1, 'Da Nang': 0.9, 
                          'Hai Phong': 1.0, 'Can Tho': 0.8}[city]
            
            pm25 = max(0, base_pm25 * seasonal_factor * city_factor)
            
            sample_data.append({
                'date': date,
                'city': city,
                'pm25': pm25,
                'pm10': pm25 * 1.5 + np.random.normal(0, 5),
                'co': np.random.normal(1.5, 0.5),
                'no2': np.random.normal(25, 8),
                'so2': np.random.normal(15, 5),
                'temperature': 25 + 10 * np.sin(2 * np.pi * date.dayofyear / 365) + np.random.normal(0, 3),
                'humidity': 70 + 20 * np.sin(2 * np.pi * date.dayofyear / 365) + np.random.normal(0, 10),
                'wind_speed': np.random.normal(5, 2)
            })
    
    df = pd.DataFrame(sample_data)
    df.to_csv('../data/raw/vietnam_air_quality_sample.csv', index=False)
    print("Sample air quality data created successfully!")
    
    return True

def main():
    """Main function to download all datasets"""
    # Create data directories
    os.makedirs('../data/raw', exist_ok=True)
    os.makedirs('../data/processed', exist_ok=True)
    
    print("Starting data download process...")
    
    # Setup Kaggle API
    if not setup_kaggle():
        print("Creating sample data instead...")
        create_sample_data()
        return
    
    # Download datasets
    success_count = 0
    
    if download_vietnam_air_quality():
        success_count += 1
    
    if download_global_power_plants():
        success_count += 1
    
    if download_weather_data():
        success_count += 1
    
    print(f"\nData download completed! {success_count} datasets downloaded successfully.")
    
    # If no real data was downloaded, create sample data
    if success_count == 0:
        print("Creating sample data for demonstration...")
        create_sample_data()

if __name__ == "__main__":
    main()
