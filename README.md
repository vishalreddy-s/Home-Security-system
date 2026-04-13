System for Smart Home Security

A smart home security system that uses both rule-based intelligence and a real-world Kaggle dataset to find strange activities.

   🚀 Features 🔍 System for Keeping an Eye on Events
-> It can tell when things are moving, doors are opening, and people are acting strangely.
   🧠 Risk Assessment Engine
-> Logic with more than one layer:
Analysis of occupancy behaviour
Intelligence of motion
Finding strange things that happen at certain times
Checks for the integrity of devices
Finding voltage problems 
   📊 Dataset Integration
Utilises a real-world dataset from Kaggle
Instead of random inputs, it simulates real smart home events
   ⚠️ Alert System
-> Classifying risk:
🟢 Safe 🟡 Suspicious 🔴 Critical Console alerts
Notifications on the desktop 📴 
Ability to work offline
Works perfectly without the internet
Optional mobile alerts (can be turned on) 
   💾 Database Logging (DBMS Integration)
Keeps track of event logs for later studySmart Home Security System.
-> System Architecture:
Dataset → Event Processing → Risk Engine → Alert System → Database
-> Project Structure:
home-security-system/
│
├── app/
│   ├── main.py          # Entry point
│   ├── engine.py        # Event processing
│   ├── patterns.py      # Risk evaluation logic
│   ├── alerts.py        # Alert handling
│
├── data/
│   └── dataset.csv      # Kaggle dataset
│
├── README.md
├── requirements.txt
   📊 Dataset Source: Kaggle
-> Has:
Data on motion detection
Conditions in the environment
Anomaly labels (like "Intrusion," "Normal," etc.) are used to show what happens in a smart home in real life.

   ⚙️ What technologies were used
SQLite, Pandas, and Python
Plyer (Notifications on the Desktop)
Requests (for optional alerts on mobile devices)
   🔐 Design and Security
Architecture that works offline first
Optional alert system for talking to people outside
No hard-coded sensitive information
Design that can be changed and grown
   💡 Main Idea

This project makes a hybrid intelligent system:

Anomaly detection based on rules
Validation based on datasets

👉 Making sure that both logic and real-world use are possible

   📌 Improvements in the Future
Web dashboard for seeing things
Prediction based on machine learning
Connecting IoT devices
Support for mobile apps License

This project is for school and learning purposes.

   ⭐ Final Thoughts

This system shows how to make data-driven security solutions using easy, scalable, and efficient methods that don't need complicated infrastructure.