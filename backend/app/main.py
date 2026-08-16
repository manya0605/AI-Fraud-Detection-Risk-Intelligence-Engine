from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import joblib
import sys
from pathlib import Path
from ml.sequence_analyzer import analyze_transaction_sequence
from ml.device_risk import analyze_device_risk
from ml.location_risk import analyze_location_risk
from ml.unified_risk_engine import calculate_unified_risk

# ------------------------------------------------------------
# Allow imports from ml folder
# ------------------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parents[2]

sys.path.append(str(ROOT_DIR / "ml"))

from features import create_features
from risk_engine import calculate_risk


# ------------------------------------------------------------
# FastAPI
# ------------------------------------------------------------

app = FastAPI(
    title="AI Fraud Detection & Risk Intelligence API",
    description="Real-time AI-powered transaction fraud analysis",
    version="1.0.0"
)


# ------------------------------------------------------------
# Load model
# ------------------------------------------------------------

MODEL_PATH = ROOT_DIR / "models" / "fraud_model.pkl"

saved_model = joblib.load(MODEL_PATH)

model = saved_model["model"]
feature_columns = saved_model["features"]

DATA_PATH = ROOT_DIR / "data" / "processed" / "transactions_20days.csv"

historical_data = pd.read_csv(DATA_PATH)

historical_data["TX_DATETIME"] = pd.to_datetime(
    historical_data["TX_DATETIME"]
)


# ------------------------------------------------------------
# Request schema
# ------------------------------------------------------------

class TransactionRequest(BaseModel):

    transaction_id: int
    customer_id: int
    terminal_id: int
    amount: float

    tx_time_seconds: int = 0
    tx_time_days: int = 0

    during_weekend: int = 0
    during_night: int = 0

    customer_nb_tx_1day: float = 0
    customer_avg_amount_1day: float = 0

    customer_nb_tx_7day: float = 0
    customer_avg_amount_7day: float = 0

    customer_nb_tx_30day: float = 0
    customer_avg_amount_30day: float = 0

    terminal_nb_tx_1day: float = 0
    terminal_risk_1day: float = 0

    terminal_nb_tx_7day: float = 0
    terminal_risk_7day: float = 0

    terminal_nb_tx_30day: float = 0
    terminal_risk_30day: float = 0


# ------------------------------------------------------------
# Health check
# ------------------------------------------------------------

@app.get("/")
def home():

    return {
        "status": "online",
        "service": "AI Fraud Detection & Risk Intelligence",
        "version": "1.0.0"
    }


# ------------------------------------------------------------
# Fraud analysis endpoint
# ------------------------------------------------------------

@app.post("/fraud/analyze")
def analyze_transaction(
    transaction: TransactionRequest
):

    try:

        # ----------------------------------------------------
        # Convert request into dataset-compatible row
        # ----------------------------------------------------

        row = {
            "TRANSACTION_ID": transaction.transaction_id,

            "TX_DATETIME": pd.Timestamp.now(),

            "CUSTOMER_ID": transaction.customer_id,

            "TERMINAL_ID": transaction.terminal_id,

            "TX_AMOUNT": transaction.amount,

            "TX_TIME_SECONDS":
                transaction.tx_time_seconds,

            "TX_TIME_DAYS":
                transaction.tx_time_days,

            "TX_FRAUD": 0,

            "TX_FRAUD_SCENARIO": 0,

            "TX_DURING_WEEKEND":
                transaction.during_weekend,

            "TX_DURING_NIGHT":
                transaction.during_night,

            "CUSTOMER_ID_NB_TX_1DAY_WINDOW":
                transaction.customer_nb_tx_1day,

            "CUSTOMER_ID_AVG_AMOUNT_1DAY_WINDOW":
                transaction.customer_avg_amount_1day,

            "CUSTOMER_ID_NB_TX_7DAY_WINDOW":
                transaction.customer_nb_tx_7day,

            "CUSTOMER_ID_AVG_AMOUNT_7DAY_WINDOW":
                transaction.customer_avg_amount_7day,

            "CUSTOMER_ID_NB_TX_30DAY_WINDOW":
                transaction.customer_nb_tx_30day,

            "CUSTOMER_ID_AVG_AMOUNT_30DAY_WINDOW":
                transaction.customer_avg_amount_30day,

            "TERMINAL_ID_NB_TX_1DAY_WINDOW":
                transaction.terminal_nb_tx_1day,

            "TERMINAL_ID_RISK_1DAY_WINDOW":
                transaction.terminal_risk_1day,

            "TERMINAL_ID_NB_TX_7DAY_WINDOW":
                transaction.terminal_nb_tx_7day,

            "TERMINAL_ID_RISK_7DAY_WINDOW":
                transaction.terminal_risk_7day,

            "TERMINAL_ID_NB_TX_30DAY_WINDOW":
                transaction.terminal_nb_tx_30day,

            "TERMINAL_ID_RISK_30DAY_WINDOW":
                transaction.terminal_risk_30day
        }

        df = pd.DataFrame([row])

        # ----------------------------------------------------
        # Feature engineering
        # ----------------------------------------------------

        df = create_features(df)

        # ----------------------------------------------------
        # ML prediction
        # ----------------------------------------------------

        X = df[feature_columns]

        fraud_probability = model.predict_proba(
            X
        )[0][1]

        # ----------------------------------------------------
        # TRANSACTION SEQUENCE ANALYSIS
        # ----------------------------------------------------

        customer_history = historical_data[
            historical_data["CUSTOMER_ID"] == transaction.customer_id
        ].sort_values(
            "TX_DATETIME"
        )

        sequence_result = analyze_transaction_sequence(
            customer_history,
            transaction.amount
        )

        # ----------------------------------------------------
        # DEVICE RISK INTELLIGENCE
        # ----------------------------------------------------

        device_result = analyze_device_risk(
            historical_data,
            transaction.customer_id,
            transaction.transaction_id
        )

        # ----------------------------------------------------
        # LOCATION RISK INTELLIGENCE
        # ----------------------------------------------------

        location_result = analyze_location_risk(
            previous_lat=12.9716,
            previous_lon=77.5946,
            previous_time="2026-08-11 10:00:00",

           current_lat=28.6139,
           current_lon=77.2090,
           current_time="2026-08-11 10:08:00"
        )


        # ----------------------------------------------------
        # Risk engine
        # ----------------------------------------------------

        risk_result = calculate_risk(
            df.iloc[0],
            fraud_probability,
            sequence_result,
        )

        # ============================================================
        # UNIFIED RISK INTELLIGENCE
        # ============================================================

        unified_result = calculate_unified_risk(
          fraud_probability=fraud_probability,
          behavioral_risk=risk_result["risk_score"],
          sequence_risk=sequence_result["sequence_risk_score"],
          device_risk=device_result["device_risk_score"],
          location_risk=location_result["location_risk_score"]
        )

        # ----------------------------------------------------
        # Final response
        # ----------------------------------------------------

        return {

            "status": "analysis_complete",

            "transaction_id":
                transaction.transaction_id,

            "customer_id":
                transaction.customer_id,

            "terminal_id":
                transaction.terminal_id,

            "amount":
                transaction.amount,

            "fraud_probability":
                round(
                    float(fraud_probability),
                    4
                ),

            "fraud_probability_percent":
                round(
                    float(fraud_probability * 100),
                    2
                ),

            "risk_score":
                unified_result["final_risk_score"],

            "severity":
                unified_result["severity"],

            "decision":
                unified_result["decision"],

            "reasons":
                unified_result["explanation"],

            "sequence_analysis": {
                "risk_score":
                    sequence_result[
                        "sequence_risk_score"
                    ],

                "pattern":
                    sequence_result[
                        "pattern"
                    ],

                "alert":
                    sequence_result[
                        "alert"
                    ],

                "recent_average_amount":
                    sequence_result[
                        "recent_average_amount"
                    ],

                "current_amount_ratio":
                    sequence_result[
                        "current_amount_ratio"
                    ],

                "reasons":
                    sequence_result[
                        "reasons"
                    ]
            },

            "device_risk": {
        "device_id": device_result["device_id"],
        "risk_score": device_result["device_risk_score"],
        "status": device_result["device_status"],
        "unique_customers": device_result["unique_customers"],
        "total_transactions": device_result["total_transactions"],
        "fraud_transactions": device_result["fraud_transactions"],
        "fraud_rate": device_result["fraud_rate"],
        "new_device_for_customer": device_result["new_device_for_customer"],
        "reasons": device_result["reasons"]
            },

            "location_risk": {
                "risk_score":
            location_result["location_risk_score"],
                "status": 
            location_result["location_status"],
                "distance_km": 
            location_result["distance_km"],
                "time_difference_minutes":
            location_result["time_difference_minutes"],
                "required_speed_kmh":
            location_result["required_speed_kmh"],
                "impossible_travel":
        location_result["impossible_travel"],
                "reasons":
                    location_result["reasons"]
            },

            "unified_risk_intelligence": {
               "final_score":
            unified_result["final_risk_score"],

               "severity":
            unified_result["severity"],

               "decision":
            unified_result["decision"],

               "risk_contributors":
            unified_result["risk_contributors"],

               "top_risk_signals":
            unified_result["top_risk_signals"],

               "explanation":
            unified_result["explanation"]
            },

            "model":
                "Random Forest",

            "risk_engine":
                "Unified ML + Behavioral + Sequence + Device + Location Intelligence"
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )