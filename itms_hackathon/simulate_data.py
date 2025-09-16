import pandas as pd
import numpy as np
import cv2
import os

# Create a data directory if it doesn't exist
if not os.path.exists("data"):
    os.makedirs("data")

def simulate_lidar_imu_data(num_points=1000):
    """Simulates LiDAR and IMU data."""
    # Simulate a straight track with minor deviations
    chainage = np.arange(0, num_points, 1)
    
    # Simulate realistic sensor noise
    noise = np.random.normal(0, 0.005, num_points)
    
    # Simulate gauge (constant + noise)
    gauge = np.full(num_points, 1435) + noise * 10 
    
    # Simulate cross-level (flat track with slight tilt + noise)
    cross_level = np.random.normal(0, 0.003, num_points)
    
    # Simulate alignment (sinusoidal deviation + noise)
    alignment = np.sin(np.linspace(0, 2 * np.pi, num_points)) * 0.05 + np.random.normal(0, 0.01, num_points)
    
    # IMU data (accelerations and angular rates)
    accel_x = np.random.normal(0, 0.1, num_points)
    accel_y = np.random.normal(0, 0.1, num_points)
    accel_z = np.random.normal(9.8, 0.1, num_points)
    gyro_x = np.random.normal(0, 0.02, num_points)
    
    df = pd.DataFrame({
        'chainage': chainage,
        'gauge': gauge,
        'cross_level': cross_level,
        'alignment': alignment,
        'accel_x': accel_x,
        'accel_y': accel_y,
        'accel_z': accel_z,
        'gyro_x': gyro_x
    })
    
    df.to_csv('data/sensor_data.csv', index=False)
    print("LiDAR and IMU data simulated and saved to data/sensor_data.csv")

def create_mock_video(output_path='data/track_video.mp4', width=640, height=480, duration=10, fps=24):
    """Creates a mock video with a simulated rail crack."""
    out = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))
    total_frames = int(duration * fps)
    
    crack_start_frame = int(total_frames / 2)
    crack_end_frame = int(total_frames / 2) + 50
    
    for i in range(total_frames):
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        
        # Draw a simple rail track
        cv2.line(frame, (int(width*0.2), height), (int(width*0.4), 0), (100, 100, 100), 15)
        cv2.line(frame, (int(width*0.8), height), (int(width*0.6), 0), (100, 100, 100), 15)
        
        # Add a "wear" or "crack" for a few frames
        if crack_start_frame <= i <= crack_end_frame:
            # Draw a crack
            cv2.line(frame, (int(width*0.35), int(height/2)), (int(width*0.36), int(height/2) + 20), (0, 0, 255), 3)
            cv2.line(frame, (int(width*0.65), int(height/2)), (int(width*0.64), int(height/2) + 20), (0, 0, 255), 3)
            cv2.putText(frame, "CRACK DETECTED!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            
        out.write(frame)
    out.release()
    print("Mock video with simulated crack saved to data/track_video.mp4")

if __name__ == "__main__":
    simulate_lidar_imu_data()
    create_mock_video()