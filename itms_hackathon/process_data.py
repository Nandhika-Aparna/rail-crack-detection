import pandas as pd
from scipy import signal
import numpy as np

def apply_kalman_filter(df):
    """Applies a simple Kalman filter for smoothing IMU data."""
    # For a simple 1D Kalman filter (e.g., on acceleration)
    state_est = df['accel_x'].iloc[0]
    error_cov = 1.0
    
    Q = 0.01  # Process noise
    R = 0.1   # Measurement noise
    
    filtered_data = []
    
    for measurement in df['accel_x']:
        # Prediction
        state_pred = state_est
        error_cov_pred = error_cov + Q
        
        # Update
        kalman_gain = error_cov_pred / (error_cov_pred + R)
        state_est = state_pred + kalman_gain * (measurement - state_pred)
        error_cov = (1 - kalman_gain) * error_cov_pred
        
        filtered_data.append(state_est)
        
    df['accel_x_filtered'] = filtered_data
    return df

def apply_butterworth_filter(df, column_name, cutoff_freq=0.1, fs=1.0, order=4):
    """Applies a Butterworth low-pass filter to a signal."""
    nyq = 0.5 * fs
    cutoff = cutoff_freq / nyq
    b, a = signal.butter(order, cutoff, btype='low', analog=False)
    df[f'{column_name}_filtered'] = signal.filtfilt(b, a, df[column_name])
    return df

def calculate_geometry(df):
    """Calculates geometry parameters (simulated)."""
    # Simply use the filtered data
    df['gauge_filtered'] = df['gauge']
    df['cross_level_filtered'] = df['cross_level']
    df['alignment_filtered'] = df['alignment']
    return df

if __name__ == "__main__":
    df = pd.read_csv('data/sensor_data.csv')
    
    # Apply filters to different columns
    df = apply_kalman_filter(df)
    df = apply_butterworth_filter(df, 'gauge')
    df = apply_butterworth_filter(df, 'cross_level')
    df = apply_butterworth_filter(df, 'alignment')
    
    # Save the processed data
    df.to_csv('data/processed_sensor_data.csv', index=False)
    print("Data processed and saved to data/processed_sensor_data.csv")