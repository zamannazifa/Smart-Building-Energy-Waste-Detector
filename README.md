# Smart Building Energy Waste Detector

## Project Overview

The AI Energy Waste Detection System is a smart energy monitoring dashboard that detects abnormal electricity usage in offices, buildings, or facilities. The system identifies possible energy waste during after-hours and weekend periods, calculates estimated cost impact, estimates carbon emissions, and generates recommendations for reducing unnecessary energy consumption.

## Problem Statement

Companies often waste electricity because equipment, lighting, air conditioning, or server room cooling may continue running after working hours or during weekends. This can increase electricity bills and negatively affect sustainability goals.

This project helps detect abnormal energy usage patterns and supports better decision-making for facility managers.

## Objectives

- Detect unusual electricity usage patterns
- Identify after-hours and weekend energy waste
- Calculate estimated wasted energy
- Estimate cost impact based on tariff rate
- Estimate carbon emission impact
- Generate smart recommendations
- Provide downloadable energy waste reports
- Help companies reduce operational cost and support sustainability

## Features

- CSV upload for energy data
- Energy usage trend chart
- Red marker highlighting for detected waste events
- Risk level classification: Low, Medium, High
- Energy waste score
- Estimated wasted energy calculation
- Estimated cost waste calculation
- Carbon impact estimation
- Weekday vs weekend energy usage chart
- Average energy usage by hour chart
- Smart recommendation summary
- Automatic energy waste alert message
- Top energy waste events table
- Estimated savings calculation
- Downloadable energy waste report

## Project Screenshots
### Energy Usage Over Time
![Energy Usage Over Time](screenshots/energy_trend.png)

### Energy Waste Summary
![Energy Waste Summary](screenshots/energy_waste_summary.png)

### Risk Level Distribution
![Risk Level Distribution](screenshots/risk_distribution.png)

### Weekday vs Weekend Energy Usage
![Weekday vs Weekend Energy Usage](screenshots/weekday_weekend_usage.png)

### Automatic Energy Waste Alert
![Automatic Energy Waste Alert](screenshots/energy_alert.png)

### Top Energy Waste Events
![Top Energy Waste Events](screenshots/top_waste_events.png)

### Detected Energy Waste Events
![Detected Energy Waste Events](screenshots/detected_waste_events.png)

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- NumPy
- Scikit-learn

## Dataset

This project currently uses a sample building energy dataset with the following columns:

- timestamp
- building
- zone
- energy_kwh
- temperature
- occupancy

The dataset includes normal office electricity usage, after-hours usage, and weekend abnormal usage patterns.

## How the System Works

1. The user uploads an energy usage CSV file.
2. The system reads and cleans the data.
3. Time-based features are created, such as hour, day name, weekend status, and after-hours status.
4. Rule-based anomaly detection identifies abnormal energy usage.
5. The system assigns risk levels based on the severity of energy usage.
6. It calculates estimated wasted energy, cost impact, carbon impact, and possible savings.
7. The dashboard displays charts, alerts, recommendations, and downloadable reports.

## Example Detection Rule

The system flags energy waste when:

- Electricity usage is high after working hours
- Occupancy is 0
- Energy usage is above the average usage level
- Weekend energy usage is unusually high

## Business Value

This project can help companies:

- Reduce electricity cost
- Detect waste early
- Improve facility monitoring
- Support sustainability goals
- Identify abnormal energy patterns
- Make data-driven maintenance decisions

## Future Improvements

- Add machine learning anomaly detection using Isolation Forest
- Add real-time smart meter data integration
- Add Malaysia public electricity dataset overview
- Add monthly forecasting
- Add email alert system
- Add user login for facility managers
- Add PDF report generation
- Deploy the app online

## How to Run the Project

Install the required libraries:

```bash
pip install -r requirements.txt