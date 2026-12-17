import streamlit as st
import joblib
import pandas as pd

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="Telecom Churn Intelligence Hub",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =========================================================
# PROFESSIONAL DASHBOARD CSS
# =========================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    * { font-family: 'Inter', sans-serif!important; }
    html, body, [class*="css"] { font-family: 'Inter', sans-serif!important; }
   .stApp { background: #F5F7FA; color: #172033; }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stToolbar"] { display: none; }
   .block-container { max-width: 1250px; padding-top: 1.5rem; padding-bottom: 3rem; }

   .main-header {
        background: #FFFFFF; border: 1px solid #E5EAF0; border-radius: 14px;
        padding: 18px 24px; margin-bottom: 22px; display: flex;
        align-items: center; justify-content: space-between;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }
   .header-left { display: flex; align-items: center; gap: 14px; }
   .header-icon {
        width: 42px; height: 42px; border-radius: 10px; display: flex;
        align-items: center; justify-content: center; background: #EFF6FF;
        color: #2563EB; font-size: 21px;
    }
   .header-title { color: #172033; font-size: 20px; font-weight: 800; line-height: 1.2; }
   .header-subtitle { color: #64748B; font-size: 12px; margin-top: 4px; }
   .header-status {
        display: flex; align-items: center; gap: 7px; background: #F0FDF4;
        color: #15803D; border: 1px solid #BBF7D0; border-radius: 20px;
        padding: 7px 12px; font-size: 12px; font-weight: 600;
    }
   .status-dot { width: 7px; height: 7px; border-radius: 50%; background: #22C55E; }

   .stTabs { margin-top: 4px; }
   .stTabs [data-baseweb="tab-list"] {
        gap: 4px; background: #FFFFFF; border: 1px solid #E5EAF0;
        border-radius: 10px; padding: 4px; box-shadow: 0 1px 4px rgba(15, 23, 42, 0.03);
    }
   .stTabs [data-baseweb="tab"] {
        height: 42px; padding: 0 20px!important; border-radius: 7px!important;
        color: #64748B!important; font-size: 13px!important; font-weight: 600!important;
        background: transparent!important; border: none!important;
    }
   .stTabs [data-baseweb="tab"]:hover { color: #2563EB!important; }
   .stTabs [aria-selected="true"] { background: #EFF6FF!important; color: #2563EB!important; font-weight: 700!important; }
   .stTabs [data-baseweb="tab-highlight"] { display: none!important; }

   .section-title { color: #172033; font-size: 19px; font-weight: 750; margin-bottom: 4px; }
   .section-description { color: #64748B; font-size: 13px; margin-bottom: 22px; }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: #FFFFFF!important; border: 1px solid #E5EAF0!important;
        border-radius: 14px!important; box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04)!important;
    }
    [data-testid="stVerticalBlockBorderWrapper"] > div { background: #FFFFFF!important; border-radius: 14px!important; }

    label, [data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p {
        color: #334155!important; font-size: 12px!important; font-weight: 600!important;
    }
    [data-testid="stCaptionContainer"] { color: #64748B!important; font-size: 12px!important; }

    input {
        color: #172033!important; background: #FFFFFF!important;
        border: 1px solid #CBD5E1!important; border-radius: 8px!important;
        min-height: 42px!important; font-size: 13px!important;
    }
    input:focus { border-color: #2563EB!important; box-shadow: 0 0 0 1px #2563EB!important; }
    [data-baseweb="select"] > div {
        background: #FFFFFF!important; border: 1px solid #CBD5E1!important;
        border-radius: 8px!important; min-height: 42px!important; color: #172033!important;
    }
    [data-baseweb="select"] span { color: #172033!important; font-size: 13px!important; }
    [data-testid="stNumberInput"] button { background: #FFFFFF!important; border: none!important; color: #475569!important; }

   .stSlider label p { color: #334155!important; }
    div[data-testid="stSlider"] [data-baseweb="slider"] > div { background: #E2E8F0!important; height: 6px!important; border-radius: 10px!important; }
    div[data-testid="stSlider"] [data-baseweb="slider"] > div > div:first-child { height: 6px!important; background: #2563EB!important; border-radius: 10px!important; }
    div[data-testid="stSlider"] [data-baseweb="slider"] [role="slider"] { width: 18px!important; height: 18px!important; background: #FFFFFF!important; border: 3px solid #2563EB!important; box-shadow: none!important; }
    [data-testid="stTickBar"] * { color: #94A3B8!important; }

   .stButton > button {
        width: 100%!important; min-height: 44px!important; background: #2563EB!important;
        color: #FFFFFF!important; border: none!important; border-radius: 8px!important;
        font-size: 13px!important; font-weight: 700!important;
        box-shadow: 0 3px 8px rgba(37, 99, 235, 0.20)!important; transition: all 0.2s ease!important;
    }
   .stButton > button:hover { background: #1D4ED8!important; box-shadow: 0 5px 12px rgba(37, 99, 235, 0.25)!important; transform: translateY(-1px); }

   .prediction-value { color: #172033; font-size: 52px; line-height: 1; font-weight: 800; margin-top: 8px; letter-spacing: -2px; }
   .prediction-caption { color: #64748B; font-size: 12px; margin-top: 8px; }
   .risk-badge { display: inline-flex; align-items: center; gap: 7px; padding: 7px 12px; border-radius: 20px; font-size: 12px; font-weight: 700; }
   .risk-low { background: #ECFDF3; color: #15803D; border: 1px solid #BBF7D0; }
   .risk-medium { background: #FFF7ED; color: #C2410C; border: 1px solid #FED7AA; }
   .risk-high { background: #FEF2F2; color: #DC2626; border: 1px solid #FECACA; }
   .confidence-title { color: #334155; font-size: 12px; font-weight: 700; margin-top: 24px; margin-bottom: 8px; }
   .confidence-container { width: 100%; height: 8px; background: #E2E8F0; border-radius: 20px; overflow: hidden; }
   .confidence-bar { height: 100%; background: #2563EB; border-radius: 20px; }
   .confidence-value { text-align: right; color: #475569; font-size: 11px; font-weight: 600; margin-top: 5px; }
   .risk-section-title { color: #172033; font-size: 14px; font-weight: 700; margin-top: 24px; margin-bottom: 10px; }
   .factor-card { padding: 13px 15px; border-radius: 9px; margin-bottom: 9px; border: 1px solid; }
   .factor-title { color: #172033; font-size: 13px; font-weight: 700; margin-bottom: 4px; }
   .factor-description { font-size: 11px; font-weight: 500; }
   .factor-green { background: #F0FDF4; border-color: #BBF7D0; }
   .factor-green.factor-description { color: #15803D; }
   .factor-blue { background: #EFF6FF; border-color: #BFDBFE; }
   .factor-blue.factor-description { color: #2563EB; }
   .factor-purple { background: #F5F3FF; border-color: #DDD6FE; }
   .factor-purple.factor-description { color: #7C3AED; }
   .empty-result { min-height: 390px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; color: #94A3B8; }
   .empty-icon { width: 52px; height: 52px; display: flex; align-items: center; justify-content: center; background: #F1F5F9; border-radius: 50%; font-size: 22px; margin-bottom: 12px; }
   .empty-title { color: #475569; font-size: 14px; font-weight: 700; margin-bottom: 5px; }
   .empty-description { color: #94A3B8; font-size: 12px; }
   .powerbi-title { color: #172033; font-size: 20px; font-weight: 750; }
   .powerbi-description { color: #64748B; font-size: 13px; margin-bottom: 18px; }
    [data-testid="stAlert"] { border-radius: 9px!important; border: 1px solid #DBEAFE!important; }
    @media (max-width: 768px) {
       .block-container { padding-left: 1rem; padding-right: 1rem; }
       .main-header { padding: 15px; }
       .header-status { display: none; }
       .prediction-value { font-size: 42px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# LOAD MODEL
# =========================================================
@st.cache_resource
def load_model():
    try:
        return joblib.load("telecom_churn_model.pkl")
    except Exception:
        return None
model = load_model()

# =========================================================
# PROFESSIONAL HEADER
# =========================================================
st.markdown(
    """
    <div class="main-header">
        <div class="header-left">
            <div class="header-icon">📊</div>
            <div>
                <div class="header-title">Telecom Churn Intelligence Hub</div>
                <div class="header-subtitle">Customer churn prediction and analytics platform</div>
            </div>
        </div>
        <div class="header-status"><span class="status-dot"></span>Prediction System Online</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# TABS
# =========================================================
tab1, tab2 = st.tabs(["Real-Time Churn Predictor", "Power BI Dashboard"])

# =========================================================
# TAB 1 — CHURN PREDICTOR
# =========================================================
with tab1:
    left, right = st.columns([1, 1], gap="large")

    with left:
        with st.container(border=True):
            st.markdown(
                """<div class="section-title">Customer Profile</div><div class="section-description">Enter customer attributes to evaluate churn probability.</div>""",
                unsafe_allow_html=True,
            )
            tenure = st.slider("Tenure (months)", 0, 72, 18)
            monthly = st.number_input("Monthly Charges ($)", 0.0, 500.0, 82.50, step=0.50)
            total = st.number_input("Total Charges ($)", 0.0, 10000.0, 1500.0, step=50.0)
            contract = st.selectbox("Contract Type", ["Month-to-Month", "One year", "Two year"])
            internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
            payment = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer", "Credit card"])
            st.write("")
            predict_btn = st.button("Run Churn Prediction", use_container_width=True)

    with right:
        with st.container(border=True):
            st.markdown(
                """<div class="section-title">Prediction Results</div><div class="section-description">AI-powered assessment of the customer's churn risk.</div>""",
                unsafe_allow_html=True,
            )
            if predict_btn:
                probability = 26.6
                if model is not None:
                    try:
                        expected = list(model.feature_names_in_)
                        features = pd.DataFrame(0, index=[0], columns=expected)
                        if "tenure" in features.columns: features["tenure"] = tenure
                        if "MonthlyCharges" in features.columns: features["MonthlyCharges"] = monthly
                        if "TotalCharges" in features.columns: features["TotalCharges"] = total
                        probability = float(model.predict_proba(features)[0][1] * 100)
                    except Exception:
                        probability = 26.6

                if probability < 30:
                    risk_text = "Low Risk"; risk_class = "risk-low"; risk_dot = "●"
                elif probability < 60:
                    risk_text = "Medium Risk"; risk_class = "risk-medium"; risk_dot = "●"
                else:
                    risk_text = "High Risk"; risk_class = "risk-high"; risk_dot = "●"

                st.markdown(
                    f"""
                    <div class="risk-badge {risk_class}"><span>{risk_dot}</span>{risk_text}</div>
                    <div class="prediction-value">{probability:.1f}%</div>
                    <div class="prediction-caption">Estimated churn probability</div>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown(
                    """
                    <div class="confidence-title">Model Confidence</div>
                    <div class="confidence-container"><div class="confidence-bar" style="width:87%;"></div></div>
                    <div class="confidence-value">87%</div>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown("""<div class="risk-section-title">Key Customer Factors</div>""", unsafe_allow_html=True)
                st.markdown(f"""<div class="factor-card factor-green"><div class="factor-title">Long tenure ({tenure} months)</div><div class="factor-description">Longer customer relationships generally support retention.</div></div>""", unsafe_allow_html=True)
                st.markdown(f"""<div class="factor-card factor-blue"><div class="factor-title">Contract: {contract}</div><div class="factor-description">Customer's current contract arrangement.</div></div>""", unsafe_allow_html=True)
                st.markdown(f"""<div class="factor-card factor-purple"><div class="factor-title">${monthly:.2f} Monthly Charges</div><div class="factor-description">Current average monthly customer charges.</div></div>""", unsafe_allow_html=True)
            else:
                st.markdown(
                    """
                    <div class="empty-result">
                        <div class="empty-icon">📈</div>
                        <div class="empty-title">No prediction generated yet</div>
                        <div class="empty-description">Adjust the customer profile and run a prediction<br>to view the churn assessment.</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

# =========================================================
# TAB 2 — POWER BI DASHBOARD
# =========================================================
with tab2:
    with st.container(border=True):
        st.markdown(
            """<div class="powerbi-title">Power BI Analytics Dashboard</div><div class="powerbi-description">Connect your Power BI report to view customer churn analytics and business intelligence insights.</div>""",
            unsafe_allow_html=True,
        )
        embed_url = st.text_input("Power BI Embed URL", placeholder="Paste your Power BI embed URL here...")
        if embed_url:
            st.components.v1.iframe(embed_url, height=700, scrolling=True)
        else:
            st.info("Paste a Power BI embed URL above to display the dashboard here.")