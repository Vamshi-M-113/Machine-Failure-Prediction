
import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from datetime import datetime
from pathlib import Path

# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="Machine Failure Intelligence",
    page_icon="⚙️",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background: #0b1120;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #111c30;
}
.block-container {
    padding-top: 2rem;
}
.metric-card {
    background: #162238;
    border: 1px solid #263750;
    padding: 20px;
    border-radius: 14px;
}
.main-title {
    font-size: 32px;
    font-weight: 750;
    color: #f8fafc;
}
.sub-title {
    color: #94a3b8;
    font-size: 15px;
}
div.stButton > button {
    background: #2563eb;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 600;
    width: 100%;
}
div.stButton > button:hover {
    background: #1d4ed8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD MODEL ----------------
@st.cache_resource
def load_model():
    return joblib.load("machine_failure_model.pkl")

try:
    model = load_model()
except Exception as e:
    st.error("Could not load the model. Check that machine_failure_model.pkl is in the project folder.")
    st.exception(e)
    st.stop()

# ---------------- SESSION HISTORY ----------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Machine Intelligence")
st.sidebar.caption("Predictive Maintenance System")

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "Prediction History", "About"]
)

st.sidebar.divider()
st.sidebar.caption("Model: Tuned Decision Tree")
st.sidebar.caption("Preprocessing: ColumnTransformer")

# ---------------- DASHBOARD ----------------
if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Machine Failure Prediction</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="sub-title">AI-powered machine condition monitoring and failure prediction</div>',
        unsafe_allow_html=True
    )

    st.divider()

    left, right = st.columns([1.1, 0.9], gap="large")

    with left:
        st.subheader("🔧 Machine Parameters")
        st.caption("Enter the current operating conditions.")

        with st.form("machine_input_form"):

            machine_type = st.selectbox(
                "Machine Type",
                ["L", "M", "H"],
                format_func=lambda x: {
                    "L": "L — Low",
                    "M": "M — Medium",
                    "H": "H — High"
                }[x]
            )

            col1, col2 = st.columns(2)

            with col1:
                air_temp = st.number_input(
                    "Air Temperature (K)",
                    min_value=250.0,
                    max_value=350.0,
                    value=300.0,
                    step=0.1
                )

                rotational_speed = st.number_input(
                    "Rotational Speed (rpm)",
                    min_value=0,
                    max_value=5000,
                    value=1500,
                    step=10
                )

                tool_wear = st.number_input(
                    "Tool Wear (min)",
                    min_value=0,
                    max_value=300,
                    value=100,
                    step=1
                )

            with col2:
                process_temp = st.number_input(
                    "Process Temperature (K)",
                    min_value=250.0,
                    max_value=400.0,
                    value=310.0,
                    step=0.1
                )

                torque = st.number_input(
                    "Torque (Nm)",
                    min_value=0.0,
                    max_value=150.0,
                    value=40.0,
                    step=0.1
                )

            submitted = st.form_submit_button(
                "⚡ Analyze Machine Condition"
            )

    with right:
        st.subheader("📊 Prediction Results")

        if submitted:

            # Feature names and order must match model training
            input_data = pd.DataFrame([{
                "Type": machine_type,
                "Air temperature [K]": air_temp,
                "Process temperature [K]": process_temp,
                "Rotational speed [rpm]": rotational_speed,
                "Torque [Nm]": torque,
                "Tool wear [min]": tool_wear
            }])

            prediction = int(model.predict(input_data)[0])

            probability = None
            if hasattr(model, "predict_proba"):
                probabilities = model.predict_proba(input_data)[0]
                classes = list(model.classes_)
                if 1 in classes:
                    probability = float(probabilities[classes.index(1)])

            result = "Failure Predicted" if prediction == 1 else "No Failure Predicted"

            if prediction == 1:
                st.error("⚠️ FAILURE RISK DETECTED")
                st.markdown("### Immediate inspection recommended")
            else:
                st.success("✅ MACHINE CONDITION NORMAL")
                st.markdown("### No failure predicted")

            if probability is not None:
                st.metric(
                    "Model-estimated Failure Probability",
                    f"{probability * 100:.2f}%"
                )

                fig = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=probability * 100,
                    number={"suffix": "%"},
                    title={"text": "Estimated Failure Probability"},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "#3b82f6"},
                        "steps": [
                            {"range": [0, 30], "color": "#183b35"},
                            {"range": [30, 70], "color": "#514321"},
                            {"range": [70, 100], "color": "#512b35"}
                        ]
                    }
                ))
                fig.update_layout(
                    height=260,
                    paper_bgcolor="#0b1120",
                    font={"color": "#f1f5f9"},
                    margin=dict(t=50, b=10, l=20, r=20)
                )
                st.plotly_chart(fig, use_container_width=True)

            if prediction == 1:
                st.warning(
                    "Suggested action: Inspect the machine, check tool wear "
                    "and operating conditions, and schedule maintenance if needed."
                )
            else:
                st.info(
                    "Suggested action: Continue routine monitoring and "
                    "follow the regular maintenance schedule."
                )

            # Save prediction in session history
            record = {
                "Date & Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Type": machine_type,
                "Air Temperature (K)": air_temp,
                "Process Temperature (K)": process_temp,
                "Rotational Speed (rpm)": rotational_speed,
                "Torque (Nm)": torque,
                "Tool Wear (min)": tool_wear,
                "Prediction": result,
                "Failure Probability": (
                    round(probability * 100, 2)
                    if probability is not None else None
                )
            }

            st.session_state.history.insert(0, record)

        else:
            st.info("Enter machine parameters and click Analyze Machine Condition.")
            st.markdown("""
            <div class="metric-card">
                <h3>System Ready</h3>
                <p>Waiting for machine operating parameters.</p>
                <p>Submit the form to generate a prediction.</p>
            </div>
            """, unsafe_allow_html=True)

    st.divider()
    st.caption(
        "Note: Predictions are generated by your trained machine-learning model. "
        "They are not a guarantee of actual machine condition."
    )

# ---------------- PREDICTION HISTORY ----------------
elif page == "Prediction History":

    st.title("📋 Prediction History")
    st.caption("Review predictions made during this app session.")

    if st.session_state.history:

        history_df = pd.DataFrame(st.session_state.history)

        total = len(history_df)
        failures = sum(
            history_df["Prediction"] == "Failure Predicted"
        )
        normal = total - failures

        c1, c2, c3 = st.columns(3)
        c1.metric("Total Predictions", total)
        c2.metric("Failure Predictions", failures)
        c3.metric("Normal Predictions", normal)

        st.divider()
        st.dataframe(history_df, use_container_width=True)

        csv = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Prediction Report",
            data=csv,
            file_name="machine_failure_report.csv",
            mime="text/csv"
        )

        if st.button("Clear Session History"):
            st.session_state.history = []
            st.rerun()

    else:
        st.info("No predictions have been recorded yet.")

# ---------------- ABOUT ----------------
elif page == "About":

    st.title("ℹ️ About This Project")

    st.markdown("""
    ### Machine Failure Prediction System

    This application uses a trained **Decision Tree Classifier**
    to predict whether a machine is likely to experience failure.

    **Machine parameters**
    - Machine Type
    - Air Temperature
    - Process Temperature
    - Rotational Speed
    - Torque
    - Tool Wear

    **Machine Learning workflow**
    1. Data preprocessing using ColumnTransformer.
    2. Categorical encoding using OneHotEncoder.
    3. Decision Tree classification.
    4. Hyperparameter tuning using GridSearchCV.
    5. Prediction using the complete trained pipeline.

    **Important:** The probability shown is the model's estimated probability,
    not a calibrated real-world failure risk.
    """)
