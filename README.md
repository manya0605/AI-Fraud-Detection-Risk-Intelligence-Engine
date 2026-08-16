# 🚨 AI Fraud Detection & Risk Intelligence Engine

An AI-powered fraud detection and risk intelligence platform that combines Machine Learning with behavioral, transaction sequence, device, and geographic intelligence to detect suspicious financial transactions.

The system produces an explainable risk score and recommends whether a transaction should be *ALLOWED, REVIEWED, or BLOCKED*.


## 🎯 Project Overview

Traditional fraud detection systems often rely on a single machine-learning prediction.

This project uses a *Hybrid Risk Intelligence Engine* that combines multiple independent risk signals:

- 🤖 Machine Learning fraud probability
- 📈 Behavioral transaction analysis
- 🔄 Transaction sequence analysis
- 📱 Device risk intelligence
- 🌍 Geographic / impossible-travel detection
- 🧠 Unified risk scoring
- 🔍 Explainable risk factors

This produces a more comprehensive assessment of transaction risk.


## 🧠 System Architecture

```text
                    Transaction
                         │
                         ▼
                ┌─────────────────┐
                │  Random Forest  │
                │  Fraud Model    │
                └────────┬────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
        ▼                ▼                ▼
   Behavioral       Sequence          Device
   Risk Engine      Analyzer          Risk
        │                │                │
        └────────────────┼────────────────┘
                         │
                         ▼
                Location Intelligence
                         │
                         ▼
              ┌─────────────────────┐
              │ Unified Risk Engine │
              └──────────┬──────────┘
                         │
                         ▼
               Final Risk Score
                         │
              ┌──────────┼──────────┐
              ▼          ▼          ▼
            ALLOW      REVIEW      BLOCK

🚀 Key Features

1. 🤖 Machine Learning Fraud Detection
A Random Forest classifier analyzes transaction features and produces a fraud probability.
Example:
Fraud Probability: 63.24%

2. 📈 Behavioral Risk Intelligence
The system analyzes historical customer behavior including:
Transaction frequency
Average transaction amount
Recent transaction activity
Customer spending patterns
Terminal activity
This helps identify transactions that deviate significantly from normal behavior.

3. 🔄 Transaction Sequence Intelligence
The system examines recent transactions to detect suspicious sequences.
Example:
Pattern: SUSPICIOUS_SEQUENCE
Sequence Risk: 60/100
Current Amount Ratio: 1538.65x
This helps detect sudden abnormal transaction behavior.

4. 📱 Device Risk Intelligence
Device behavior is analyzed using:
Number of customers using the device
Transaction count
Fraud transactions
Historical fraud rate
New-device behavior
Example:
Device Status: TRUSTED
Device Risk: 0/100
Fraud Rate: 0%

5. 🌍 Location Risk Intelligence
The platform analyzes geographic transaction behavior and detects impossible travel.
It calculates:
Distance between transactions
Time difference
Required travel speed
Geographic risk score
Example:
Distance: 1739.8 km
Time Difference: 8 minutes
Required Speed: 13048.52 km/h
Impossible Travel: TRUE
Risk Score: 90/100

6. 🧠 Unified Risk Intelligence
All risk signals are combined into a final risk assessment.
Example:
Final Risk Score: 69/100
Severity: HIGH
Decision: REVIEW
Risk contributors include:
Machine Learning
Behavioral Risk
Sequence Risk
Device Risk
Location Risk

7. 🔍 Explainable AI
Instead of returning only a prediction, the system explains why a transaction is considered suspicious.
Example:
* Behavioral transaction patterns indicate elevated risk
* Suspicious transaction sequence detected
* Location intelligence indicates suspicious geographic behavior

📊 Streamlit Dashboard

The project contains three dashboard sections.

Tab 1 — Transaction Analysis

Provides real-time transaction analysis including:
Fraud probability
Risk score
Severity
Decision
Behavioral risk
Sequence intelligence
Device intelligence
Location intelligence
Unified risk intelligence
Explainable risk factors

Tab 2 — Fraud Analytics

Provides an analytical overview containing:
Total transactions
Blocked transactions
Transactions under review
Average risk score
Risk score visualization
Fraud probability visualization
Transaction decision distribution
Transaction risk history

Tab 3 — Transaction Investigation

Provides detailed investigation of individual fraud transactions.
Includes:
Transaction profile
Customer behavior
Terminal intelligence
AI investigation summary
Raw transaction information

⚡ API

The backend is implemented using FastAPI.
The API provides transaction analysis through a REST endpoint.
Example response:
{
  "fraud_probability_percent": 63.24,
  "risk_score": 69,
  "severity": "HIGH",
  "decision": "REVIEW"
}
Interactive API documentation is available through FastAPI Swagger UI.

🛠️ Technologies Used

Machine Learning
Python
Scikit-learn
Random Forest
Pandas
NumPy
Backend
FastAPI
Uvicorn
Pydantic
Dashboard
Streamlit
Pandas
Data & Analysis
CSV transaction datasets
Behavioral feature engineering
Geographic calculations
Statistical analysis

📁 Project Structure

AI-Fraud-Detection-Risk-Intelligence-Engine/
│
├── backend/
│   └── app/
│       ├── routes/
│       ├── config.py
│       ├── database.py
│       ├── main.py
│       └── models.py
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── processed/
│   │   └── transactions_20days.csv
│   │
│   └── simulated-data/
│       └── data/
│           └── *.pkl
│
├── logs/
│
├── ml/
│   ├── device_risk.py
│   ├── features.py
│   ├── location_risk.py
│   ├── predict.py
│   ├── prepare_data.py
│   ├── risk_engine.py
│   ├── sequence_analyzer.py
│   ├── test_location.py
│   ├── test_sequence.py
│   ├── test_unified_risk.py
│   ├── train.py
│   └── unified_risk_engine.py
│
├── models/
│   └── fraud_model.pkl
│
├── tests/
│
├── .gitignore
├── README.md
└── requirements.txt

🧩 Main Modules

Module                          Purpose
ml/train.py                     Trains the fraud detection model
ml/predict.py                   Generates fraud predictions
ml/features.py                  Feature preparation and engineering
ml/prepare_data.py              Prepares transaction data
ml/risk_engine.py               Calculates behavioral risk
ml/sequence_analyzer.py         Detects suspicious transaction sequences
ml/device_risk.py               Calculates device-related risk
ml/location_risk.py             Detects suspicious geographic behavior
ml/unified_risk_engine.py       Combines all risk signals
dashboard/app.py                Streamlit dashboard
backend/app/main.py             FastAPI backend
backend/app/database.py         Database configuration
backend/app/models.py           Backend data models

⚙️ Installation

Clone the repository:
git clone <YOUR_GITHUB_REPOSITORY_URL>
Move into the project directory:
cd AI-Fraud-Detection-Risk-Intelligence-Engine
Create a virtual environment:
python -m venv venv
Activate it on Windows:
venv\Scripts\activate
Install dependencies:
pip install -r requirements.txt

▶️ Running the Backend

Start the FastAPI server:
uvicorn backend.app.main:app --reload
The API will be available at:
http://127.0.0.1:8000
Swagger documentation:
http://127.0.0.1:8000/docs

📊 Running the Dashboard

Open another terminal and activate the virtual environment.
Then run:
streamlit run dashboard/app.py
The Streamlit dashboard will open in your browser.

🧪 Example Fraud Scenario
A transaction with:
Amount: ₹50,000
Fraud Probability: 63.24%
Behavioral Risk: 97
Sequence Risk: 60
Device Risk: 0
Location Risk: 90
can produce:
Final Risk Score: 69/100
Severity: HIGH
Decision: REVIEW
The system also provides explanations for the decision.

🔐 Risk Decision Logic

The platform categorizes transactions into three major decisions:
Decision         Meaning
🟢 ALLOW        Low-risk transaction
🟡 REVIEW       Suspicious transaction requiring investigation
🔴 BLOCK        Extremely high-risk transaction

📸 Dashboard Screenshots

Add screenshots of the following sections here:
Transaction Analysis
screenshots/transaction_analysis.png

Fraud Analytics
screenshots/fraud_analytics.png

Transaction Investigation
screenshots/investigation.png

🎓 Skills Demonstrated

This project demonstrates practical experience in:
Machine Learning
Fraud Detection
Feature Engineering
Risk Scoring
Behavioral Analytics
Sequence Analysis
Anomaly Detection
Geographic Intelligence
Explainable AI
REST API Development
FastAPI
Streamlit
Data Visualization
Python
End-to-End AI Application Development

🔮 Future Improvements

Possible future extensions include:
Real-time transaction streaming
Deep learning fraud detection
Graph-based fraud detection
Advanced anomaly detection
Real device fingerprinting
Real-time alert notifications
PostgreSQL database integration
Authentication and role-based access
Cloud deployment
Automated fraud investigation reports

👩‍💻 Author

Manya M V
AI / Machine Learning Project

⭐ Project Highlights

AI-powered Hybrid Fraud Detection + Behavioral Intelligence + Sequence Analysis + Device Risk + Location Intelligence + Explainable Unified Risk Scoring
This project demonstrates how multiple AI and rule-based intelligence layers can work together to build a practical fraud detection system.