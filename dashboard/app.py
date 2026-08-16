import streamlit as st
import requests
import pandas as pd
from pathlib import Path


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI Fraud Intelligence Center",
    page_icon="🛡️",
    layout="wide"
)


# ============================================================
# PATHS
# ============================================================

ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    ROOT_DIR /
    "data" /
    "processed" /
    "transactions_20days.csv"
)

API_URL = "http://127.0.0.1:8000/fraud/analyze"


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    df = pd.read_csv(
        DATA_PATH
    )

    df["TX_DATETIME"] = pd.to_datetime(
        df["TX_DATETIME"]
    )

    return df


try:

    df = load_data()

except Exception as e:

    st.error(
        f"Unable to load transaction dataset: {e}"
    )

    st.stop()


# ============================================================
# HEADER
# ============================================================

st.title(
    "🛡️ AI Fraud Intelligence Center"
)

st.caption(
    "AI-powered fraud monitoring, investigation and risk intelligence"
)


# ============================================================
# TOP STATISTICS
# ============================================================

total_transactions = len(df)

fraud_transactions = int(
    df["TX_FRAUD"].sum()
)

fraud_rate = (
    fraud_transactions /
    total_transactions *
    100
)

avg_amount = df[
    "TX_AMOUNT"
].mean()

total_amount = df[
    "TX_AMOUNT"
].sum()


col1, col2, col3, col4, col5 = st.columns(5)


with col1:

    st.metric(
        "Transactions",
        f"{total_transactions:,}"
    )


with col2:

    st.metric(
        "Fraud Cases",
        f"{fraud_transactions:,}"
    )


with col3:

    st.metric(
        "Fraud Rate",
        f"{fraud_rate:.2f}%"
    )


with col4:

    st.metric(
        "Avg Transaction",
        f"₹{avg_amount:,.2f}"
    )


with col5:

    st.metric(
        "Transaction Volume",
        f"₹{total_amount:,.0f}"
    )


st.divider()


# ============================================================
# TABS
# ============================================================

tab1, tab2, tab3 = st.tabs(
    [
        "🚨 Real-Time Analysis",
        "📊 Fraud Analytics",
        "🔍 Investigation"
    ]
)


# ============================================================
# TAB 1 — REAL TIME ANALYSIS
# ============================================================

with tab1:

    st.subheader(
        "Real-Time Transaction Analysis"
    )

    st.sidebar.header(
        "Transaction Input"
    )

    transaction_id = st.sidebar.number_input(
        "Transaction ID",
        min_value=1,
        value=999999
    )

    customer_id = st.sidebar.number_input(
        "Customer ID",
        min_value=1,
        value=3312
    )

    terminal_id = st.sidebar.number_input(
        "Terminal ID",
        min_value=1,
        value=3224
    )

    amount = st.sidebar.number_input(
        "Transaction Amount",
        min_value=0.01,
        value=50000.0,
        step=100.0
    )

    st.sidebar.subheader(
        "Behavior"
    )

    customer_velocity = st.sidebar.number_input(
        "Transactions in 1 Day",
        min_value=0.0,
        value=20.0
    )

    customer_avg_amount = st.sidebar.number_input(
        "Customer Average Amount",
        min_value=0.0,
        value=100.0
    )

    terminal_risk = st.sidebar.slider(
        "Terminal Risk",
        0.0,
        1.0,
        0.8
    )

    night_transaction = st.sidebar.checkbox(
        "Night Transaction",
        value=True
    )

    weekend_transaction = st.sidebar.checkbox(
        "Weekend Transaction",
        value=False
    )

    analyze = st.sidebar.button(
        "🔍 ANALYZE TRANSACTION",
        use_container_width=True
    )

    if analyze:

        payload = {

            "transaction_id":
                transaction_id,

            "customer_id":
                customer_id,

            "terminal_id":
                terminal_id,

            "amount":
                amount,

            "tx_time_seconds":
                500000,

            "tx_time_days":
                20,

            "during_weekend":
                int(weekend_transaction),

            "during_night":
                int(night_transaction),

            "customer_nb_tx_1day":
                customer_velocity,

            "customer_avg_amount_1day":
                customer_avg_amount,

            "customer_nb_tx_7day":
                customer_velocity + 10,

            "customer_avg_amount_7day":
                customer_avg_amount * 1.5,

            "customer_nb_tx_30day":
                customer_velocity + 30,

            "customer_avg_amount_30day":
                customer_avg_amount * 2,

            "terminal_nb_tx_1day":
                50,

            "terminal_risk_1day":
                terminal_risk,

            "terminal_nb_tx_7day":
                100,

            "terminal_risk_7day":
                terminal_risk,

            "terminal_nb_tx_30day":
                200,

            "terminal_risk_30day":
                terminal_risk
        }

        try:

            with st.spinner(
                "Analyzing transaction..."
            ):

                response = requests.post(
                    API_URL,
                    json=payload,
                    timeout=10
                )

            if response.status_code != 200:

                st.error(
                    response.text
                )

            else:

                result = response.json()

                col1, col2, col3, col4 = st.columns(4)

                with col1:

                    st.metric(
                        "Risk Score",
                        f"{result['risk_score']}/100"
                    )

                with col2:

                    st.metric(
                        "Fraud Probability",
                        f"{result['fraud_probability_percent']}%"
                    )

                with col3:

                    st.metric(
                        "Severity",
                        result["severity"]
                    )

                with col4:

                    st.metric(
                        "Decision",
                        result["decision"]
                    )

                if result["decision"] == "BLOCK":

                    st.error(
                        "🚫 TRANSACTION BLOCKED"
                    )

                elif result["decision"] == "REVIEW":

                    st.warning(
                        "⚠️ TRANSACTION REQUIRES REVIEW"
                    )

                else:

                    st.success(
                        "✅ TRANSACTION ALLOWED"
                    )

                st.progress(
                    result["risk_score"] / 100
                )

                st.subheader(
                    "🧠 Explainable Risk Factors"
                )

                for reason in result.get("reasons", []):

                    st.write(
                        f"🔸 {reason}"
                    )

                # =====================================================
                # UNIFIED RISK INTELLIGENCE
                # =====================================================

                if "unified_risk_intelligence" in result:

                    unified = result["unified_risk_intelligence"]

                    st.subheader(
                        "🧠 Unified Risk Intelligence"
                    )

                    ucol1, ucol2, ucol3 = st.columns(3)

                    with ucol1:
                        st.metric(
                            "Final Risk Score",
                            f"{unified.get('final_score', 0)}/100"
                        )

                    with ucol2:
                        st.metric(
                            "Severity",
                            unified.get("severity", "UNKNOWN")
                        )

                    with ucol3:
                        st.metric(
                            "Decision",
                            unified.get("decision", "UNKNOWN")
                        )

                    st.write("### Risk Contributors")

                    contributors = unified.get(
                        "risk_contributors",
                        {}
                    )

                    for signal, score in contributors.items():

                        st.write(
                            f"🔸 {signal.replace('_', ' ').title()}: "
                            f"{score}"
                        )

                    st.write("### Top Risk Signals")

                    for signal in unified.get(
                        "top_risk_signals",
                        []
                    ):

                        st.write(
                            f"🚨 {signal.get('signal', 'Unknown').replace('_', ' ').title()}: "
                            f"{signal.get('score', 0)}"
                        )

                    st.write("### Explanation")

                    for explanation in unified.get(
                        "explanation",
                        []
                    ):

                        st.write(
                            f"🔸 {explanation}"
                        )

        except Exception as e:

            st.error(
                f"API connection error: {e}"
            )


# ============================================================
# TAB 2 — FRAUD ANALYTICS
# ============================================================

with tab2:

    st.header("📊 Fraud Analytics Dashboard")

    st.write(
        "Analyze transaction risk patterns and fraud intelligence."
    )

    # --------------------------------------------------------
    # DEMO ANALYTICS DATA
    # --------------------------------------------------------

    import pandas as pd

    analytics_data = pd.DataFrame({
        "Transaction": [
            1001, 1002, 1003, 1004, 1005,
            1006, 1007, 1008, 1009, 1010
        ],
        "Fraud Probability": [
            12.4, 78.2, 91.5, 23.7, 65.8,
            88.1, 15.3, 72.6, 94.2, 31.5
        ],
        "Risk Score": [
            18, 82, 95, 27, 69,
            91, 20, 76, 97, 35
        ],
        "Status": [
            "ALLOW",
            "REVIEW",
            "BLOCK",
            "ALLOW",
            "REVIEW",
            "BLOCK",
            "ALLOW",
            "REVIEW",
            "BLOCK",
            "ALLOW"
        ]
    })

    # --------------------------------------------------------
    # SUMMARY METRICS
    # --------------------------------------------------------

    total_transactions = len(analytics_data)

    blocked_transactions = len(
        analytics_data[
            analytics_data["Status"] == "BLOCK"
        ]
    )

    review_transactions = len(
        analytics_data[
            analytics_data["Status"] == "REVIEW"
        ]
    )

    allowed_transactions = len(
        analytics_data[
            analytics_data["Status"] == "ALLOW"
        ]
    )

    average_risk = round(
        analytics_data["Risk Score"].mean(),
        2
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Transactions",
            total_transactions
        )

    with col2:
        st.metric(
            "Blocked",
            blocked_transactions
        )

    with col3:
        st.metric(
            "Under Review",
            review_transactions
        )

    with col4:
        st.metric(
            "Average Risk",
            f"{average_risk}/100"
        )

    st.divider()

    # --------------------------------------------------------
    # RISK SCORE CHART
    # --------------------------------------------------------

    st.subheader("📈 Transaction Risk Scores")

    risk_chart = analytics_data[
        ["Transaction", "Risk Score"]
    ].set_index("Transaction")

    st.bar_chart(risk_chart)

    # --------------------------------------------------------
    # FRAUD PROBABILITY
    # --------------------------------------------------------

    st.subheader("🤖 Fraud Probability")

    fraud_chart = analytics_data[
        ["Transaction", "Fraud Probability"]
    ].set_index("Transaction")

    st.line_chart(fraud_chart)

    # --------------------------------------------------------
    # TRANSACTION STATUS
    # --------------------------------------------------------

    st.subheader("🚨 Transaction Decisions")

    status_counts = analytics_data[
        "Status"
    ].value_counts()

    st.bar_chart(status_counts)

    # --------------------------------------------------------
    # TRANSACTION TABLE
    # --------------------------------------------------------

    st.subheader("📋 Transaction Risk History")

    st.dataframe(
        analytics_data,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# TAB 3 — INVESTIGATION
# ============================================================

with tab3:

    st.subheader(
        "🔍 Transaction Investigation"
    )

    fraud_only = df[
        df["TX_FRAUD"] == 1
    ]

    if len(fraud_only) == 0:

        st.info(
            "No fraud transactions available."
        )

    else:

        selected_id = st.selectbox(
            "Select Transaction",
            fraud_only[
                "TRANSACTION_ID"
            ].tolist()
        )

        selected = df[
            df["TRANSACTION_ID"]
            == selected_id
        ].iloc[0]

        st.write(
            "### Transaction Profile"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.write(
                f"*Transaction ID:* "
                f"{selected['TRANSACTION_ID']}"
            )

            st.write(
                f"*Customer ID:* "
                f"{selected['CUSTOMER_ID']}"
            )

        with col2:

            st.write(
                f"*Terminal ID:* "
                f"{selected['TERMINAL_ID']}"
            )

            st.write(
                f"*Amount:* "
                f"₹{selected['TX_AMOUNT']:,.2f}"
            )

        with col3:

            st.write(
                f"*Timestamp:* "
                f"{selected['TX_DATETIME']}"
            )

            st.write(
                f"*Fraud Label:* "
                f"{int(selected['TX_FRAUD'])}"
            )

        st.write(
            "### 👤 Customer Behavior"
        )

        behavior = pd.DataFrame({

            "Metric": [
                "1-Day Transactions",
                "7-Day Transactions",
                "30-Day Transactions",
                "1-Day Avg Amount",
                "7-Day Avg Amount",
                "30-Day Avg Amount"
            ],

            "Value": [

                selected[
                    "CUSTOMER_ID_NB_TX_1DAY_WINDOW"
                ],

                selected[
                    "CUSTOMER_ID_NB_TX_7DAY_WINDOW"
                ],

                selected[
                    "CUSTOMER_ID_NB_TX_30DAY_WINDOW"
                ],

                selected[
                    "CUSTOMER_ID_AVG_AMOUNT_1DAY_WINDOW"
                ],

                selected[
                    "CUSTOMER_ID_AVG_AMOUNT_7DAY_WINDOW"
                ],

                selected[
                    "CUSTOMER_ID_AVG_AMOUNT_30DAY_WINDOW"
                ]
            ]
        })

        st.dataframe(
            behavior,
            use_container_width=True
        )

        st.write(
            "### 🏪 Terminal Intelligence"
        )

        terminal_data = pd.DataFrame({

            "Window": [
                "1 Day",
                "7 Days",
                "30 Days"
            ],

            "Transactions": [

                selected[
                    "TERMINAL_ID_NB_TX_1DAY_WINDOW"
                ],

                selected[
                    "TERMINAL_ID_NB_TX_7DAY_WINDOW"
                ],

                selected[
                    "TERMINAL_ID_NB_TX_30DAY_WINDOW"
                ]
            ],

            "Risk": [

                selected[
                    "TERMINAL_ID_RISK_1DAY_WINDOW"
                ],

                selected[
                    "TERMINAL_ID_RISK_7DAY_WINDOW"
                ],

                selected[
                    "TERMINAL_ID_RISK_30DAY_WINDOW"
                ]
            ]
        })

        st.dataframe(
            terminal_data,
            use_container_width=True
        )

        st.write(
            "### 🧠 AI Investigation Summary"
        )

        investigation_reasons = []

        if selected["TX_AMOUNT"] > selected[
            "CUSTOMER_ID_AVG_AMOUNT_30DAY_WINDOW"
        ] * 5:

            investigation_reasons.append(
                "Transaction amount is much higher than the customer's normal behavior."
            )

        if selected[
            "TERMINAL_ID_RISK_30DAY_WINDOW"
        ] > 0.5:

            investigation_reasons.append(
                "Terminal shows elevated fraud risk."
            )

        if selected[
            "CUSTOMER_ID_NB_TX_1DAY_WINDOW"
        ] > 10:

            investigation_reasons.append(
                "Customer has unusually high transaction activity."
            )

        if len(investigation_reasons) == 0:

            st.success(
                "No major suspicious indicators detected."
            )

        else:

            for reason in investigation_reasons:

                st.warning(
                    reason
                )

        st.write(
            "### 📄 Raw Transaction"
        )

        st.dataframe(
            selected.to_frame().T,
            use_container_width=True
        )