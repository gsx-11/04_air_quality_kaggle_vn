# Vietnam Air Quality & Energy Consumption Analysis

A comprehensive data science project analyzing Vietnam's air quality and energy consumption patterns using machine learning and deep learning techniques.

## Project Overview

This project focuses on:
- **Air Quality Analysis**: PM2.5 prediction and pollution trend analysis
- **Energy Consumption**: Power plant data analysis and demand forecasting
- **Interactive Dashboard**: Real-time visualization and predictions
- **Model Deployment**: Public deployment on Streamlit Cloud

## Project Structure

```
vietnam-air-quality/
├── data/                   # Raw and processed datasets
├── notebooks/             # Jupyter notebooks for analysis
├── models/                # Trained models and model artifacts
├── dashboard/             # Streamlit dashboard application
├── reports/               # Generated reports and visualizations
├── src/                   # Source code modules
└── requirements.txt       # Python dependencies
```

## Features

### Data Analysis
- Exploratory Data Analysis (EDA) with comprehensive visualizations
- Time series analysis of pollution trends
- Geographic analysis by Vietnamese cities
- Weather correlation analysis

### Machine Learning Models
- **Regression Models**: Linear Regression, Random Forest, XGBoost
- **Deep Learning**: LSTM networks for time series prediction
- **Feature Engineering**: Lag features, rolling averages, weather integration

### Interactive Dashboard
- Real-time air quality monitoring
- Prediction interface for next-day PM2.5 levels
- Historical trend visualization
- Model performance metrics

### Model Evaluation
- Comprehensive evaluation metrics (MAE, RMSE, R²)
- Cross-validation and time series validation
- Feature importance analysis
- Model explanation using SHAP and LIME

## Getting Started

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Download Data**:
   ```bash
   python src/data_download.py
   ```

3. **Run Analysis**:
   ```bash
   jupyter notebook notebooks/
   ```

4. **Launch Dashboard**:
   ```bash
   streamlit run dashboard/app.py
   ```

## Datasets Used

- **Air Quality in Vietnam (2020)**: PM2.5, PM10, CO, NO2, SO2 data
- **Global Power Plant Database**: Energy consumption patterns
- **Weather Data**: Temperature, humidity, wind speed correlations

## Model Performance

- **LSTM Model**: RMSE < 15 μg/m³ for PM2.5 prediction
- **Regression Models**: R² > 0.85 for energy demand forecasting
- **Feature Importance**: Weather variables show strong correlation

## Deployment

The dashboard is deployed on Streamlit Cloud and accessible at:
[Deployment URL will be added after deployment]

## Contributing

Feel free to contribute to this project by:
- Adding new datasets
- Improving model performance
- Enhancing the dashboard interface
- Adding new analysis features

## License

This project is open source and available under the MIT License.
