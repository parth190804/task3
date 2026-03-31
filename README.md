# 🌦️ Automated Weather Monitoring & Analytics System

A professional Python-based ETL (Extract, Transform, Load) pipeline that monitors real-time weather data for **22 global cities** using the OpenWeatherMap API.

## 🚀 Key Features
* **Automated ETL Pipeline:** Synchronizes weather data every hour into a local SQLite database.
* **Multi-City Monitoring:** Tracks 22 major cities (including Mumbai, Surat, Delhi, London, Tokyo, etc.).
* **Real-Time Alerting:** * **CRITICAL:** High-heat alerts (>38°C) with audible system beeps.
    * **ADVISORY:** Visibility and high-temperature warnings.
    * **NOTICE:** Rain and precipitation detection.
* **Deep Analytics Engine:** A 12-point reporting system providing insights on temperature trends, humidity, wind speeds, and weather distribution.
* **Professional Logging:** All system activities and alerts are timestamped and saved to `data/pipeline.log`.

## 📂 Project Structure
```text
task3/
├── data/
│   ├── weather_system.db    # SQLite Database
│   └── pipeline.log         # System Logs
├── src/
│   ├── alerts.py            # Alert & Sound Logic
│   ├── analytics.py         # 12-Point Reporting System
│   ├── api_client.py        # API Interaction
│   ├── config.py            # City List & API Keys
│   ├── database.py          # SQL Schema & Persistence
│   ├── etl_pipeline.py      # Core Automation Loop
│   ├── processor.py         # Data Transformation
│   └── validators.py        # Data Integrity Checks
├── .env                     # API Key (Hidden)
├── requirements.txt         # Dependencies
└── README.md                # Project Documentation