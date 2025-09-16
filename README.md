# 🧠 AI-Powered Intelligent Track Monitoring System (ITMS)

### A Smart India Hackathon Project

## 1. Core Idea

The "brain" of a modern railway network, our ITMS is a modular, AI-driven software engine designed for real-time railway track condition monitoring. It uses a fusion of simulated sensor data (LiDAR, IMU, and Camera) to detect and report track defects, enabling predictive maintenance and enhancing rail safety.

## 2. Features

* **Sensor Fusion:** Integrates data from simulated LiDAR (for geometry), IMU (for motion), and Cameras (for surface defects).
* **Noise Reduction:** Utilizes **Kalman** and **Butterworth** filters to ensure data accuracy and reliability.
* **Geometry Analysis:** Calculates key track geometry parameters like **gauge**, **cross-level**, and **alignment** in real-time, aligned with industry standards.
* **AI-Powered Detection:** An integrated AI model (YOLOv8) analyzes video frames to identify rail **cracks** and **wear**.
* **Chainage Mapping:** Accurately maps all sensor data and defects to a precise location on the track via simulated encoder input.
* **Interactive Dashboard:** A web-based dashboard visualizes the data on a map, with synchronized graphs and a live video feed, providing a comprehensive view of track health.

## 3. Technology Stack

* **Backend & Logic:** Python
* **AI/ML:** PyTorch, Ultralytics YOLOv8
* **Data Processing:** NumPy, Pandas, SciPy, OpenCV
* **Web Framework:** Streamlit
* **Mapping:** Folium
* **Version Control:** Git

## 4. Installation and Usage

To run this project locally, follow these steps:

1.  **Clone the Repository:**
    ```bash
    git clone [Your Git Repository URL]
    cd itms_hackathon
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Generate Simulated Data:**
    ```bash
    python simulate_data.py
    ```

4.  **Process Data and Run AI Model:**
    ```bash
    python process_data.py
    python ai_detection.py
    python convert_to_gif.py
    ```

5.  **Launch the Interactive Dashboard:**
    ```bash
    streamlit run dashboard.py
    ```
    This will open the dashboard in your default web browser.

## 5. Team Members

Our team of 6 members is a blend of hardware and software expertise:

* **Electronics (4 members):** Focused on simulating sensor data and creating hardware mockups.
* **Software (2 members):** Developed the data processing pipeline, AI model, and the interactive dashboard.

## 6. Project Vision

Our vision is to evolve this prototype into a full-scale, deployable solution for Indian Railways. This includes:

* **Real-time Hardware Integration:** Replacing simulated data with live feeds from physical sensors.
* **Predictive Analytics:** Developing a machine learning model to forecast track degradation and optimize maintenance schedules.
* **Cloud Integration:** Deploying the system on a cloud platform for centralized data management and remote monitoring.

---
**Compliance-First:** Our solution is designed with compliance in mind, producing output values aligned with **EN 13848** and **RDSO TM/IM/448** standards.
