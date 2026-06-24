# 🚦 AcciAlert

AI Powered Road Risk Assessment System

## 📌 Overview

AcciAlert is a Python-based road risk assessment system that helps users evaluate the safety of a journey before travel.

The user selects a source and destination location. The system automatically calculates route distance and travel time using OSRM Routing Service and fetches real-time weather information using OpenWeather API.

Based on factors such as visibility, humidity, wind speed, temperature, and route distance, a risk score is calculated and classified into:

- 🟢 Low Risk
- 🟠 Moderate Risk
- 🔴 High Risk

The system also generates an interactive route map using Folium.

---

## ✨ Features

- Route Analysis
- Distance & Travel Time Calculation
- Real-Time Weather Analysis
- Risk Score Calculation
- Severity Prediction
- Route Map Visualization
- User-Friendly Tkinter Interface

---

## 🛠 Technologies Used

- Python
- Tkinter
- Requests
- OSRM Routing API
- OpenWeather API
- Folium

---

## 📊 System Workflow

User Selects Source & Destination

⬇️

Route Analysis using OSRM

⬇️

Distance & Travel Time Calculation

⬇️

Weather Data Collection

⬇️

Risk Assessment Engine

⬇️

Risk Score Calculation

⬇️

Severity Classification

⬇️

Route Map Generation

⬇️

Final Result Display

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/akshithakarlapudi/AcciAlert.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python display.py
```

---

## 📂 Project Structure

```text
AcciAlert/
│
├── display.py
├── requirements.txt
├── README.md
├── .gitignore
```

---

## 🔮 Future Enhancements

- Live Traffic Analysis
- Road Image Processing
- Accident Hotspot Detection
- Machine Learning Based Risk Prediction
- Mobile Application Development

---

## 👩‍💻 Author

Karlapudi Akshitha Sai

Computer Science Engineering Student