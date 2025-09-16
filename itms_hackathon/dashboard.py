import streamlit as st
import pandas as pd
import folium
from streamlit_folium import folium_static
from PIL import Image
import os

# Use a wide layout
st.set_page_config(layout="wide")

st.title("ITMS: Intelligent Track Monitoring System")

# Load processed data
df = pd.read_csv('data/processed_sensor_data.csv')
df['chainage'] = df['chainage'] * 10 # Scale chainage for better visualization

# Sidebar for controls
st.sidebar.header("System Controls")
view_mode = st.sidebar.selectbox("Select View Mode", ["Dashboard", "Raw Data"])

if view_mode == "Dashboard":
    # Main dashboard view
    
    st.header("Real-Time Condition Monitoring Dashboard")
    
    # Columns for different visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Rail Geometry Trends")
        st.line_chart(df, x='chainage', y=['gauge_filtered', 'cross_level_filtered', 'alignment_filtered'])
        st.caption("Graphs show filtered values. Normal gauge is 1435mm.")
    
    with col2:
        st.subheader("AI-Powered Rail Crack Detection")
        
        # Display the annotated video
        gif_path = "data/annotated_video.gif"
        if os.path.exists(gif_path):
            st.image(gif_path, use_container_width=True, caption="AI-detected cracks and wear")
        else:
            st.warning("Annotated GIF not found. Please run the conversion script.")

    st.markdown("---")
    
    # Map visualization
    st.subheader("Track Location and Condition Map")
    
    # Create a base map
    m = folium.Map(location=[28.6, 77.2], zoom_start=12) # Centered around a generic location in India
    
    # Add markers for simulated "defects" based on data
    # In a real system, you would get lat/lon from GPS
    defect_points = df[(df['gauge_filtered'] > 1436) | (df['gauge_filtered'] < 1434)]
    
    if not defect_points.empty:
        for idx, row in defect_points.iterrows():
            # Simulate a location based on chainage (for visualization)
            lat = 28.6 + (row['chainage'] / 100000)
            lon = 77.2 + (row['chainage'] / 100000)
            
            folium.Marker(
                [lat, lon],
                popup=f"Chainage: {row['chainage']}m\nGauge: {row['gauge_filtered']:.2f}mm",
                icon=folium.Icon(color="red", icon="exclamation-sign")
            ).add_to(m)

    folium_static(m, width=700, height=500)
    
else:
    st.header("Raw and Processed Data")
    st.subheader("Simulated Raw Sensor Data")
    st.write(pd.read_csv('data/sensor_data.csv'))
    
    st.subheader("Processed and Filtered Data")
    st.write(df)