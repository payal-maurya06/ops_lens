import streamlit as st
import joblib
from pathlib import Path
from html import escape

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="OpsLens | AI Ticket Routing",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------------
# MODEL CONFIGURATION
# ---------------------------------

MODEL_PATH = (
    Path(__file__).resolve().parent
    / "artifacts"
    / "opslens_ticket_classifier.joblib"
)

TEAMS = {
    "application": "Application Support",
    "network": "Network Support",
    "database": "Database Support",
    "access": "Access Support"
}

ICONS = {
    "application": "💻",
    "network": "🌐",
    "database": "🗄️",
    "access": "🔐"
}

EXAMPLES = {
    "🌐 VPN Issue":
        "My VPN connection drops every time I join a video call.",

    "🔐 Login Issue":
        "My password reset link expired and I cannot sign in.",

    "💻 Application Issue":
        "The web application freezes when I submit a form.",

    "🗄️ Database Issue":
        "The database query is waiting for a locked table."
}

# ---------------------------------
# LOAD MODEL
# ---------------------------------

@st.cache_resource
def loaded_model(path, modified_ns):
    artifact = joblib.load(path)

    return (
        artifact["pipeline"]
        if isinstance(artifact, dict)
        else artifact
    )


def clear_prediction():
    st.session_state.pop("category", None)


def use_example(text):
    st.session_state.ticket = text
    clear_prediction()


# ---------------------------------
# CUSTOM CSS
# ---------------------------------

st.markdown("""
<style>

/* Main Background */

.stApp {
    background:
        radial-gradient(
            circle at top right,
            #123b36 0%,
            #0b1724 35%,
            #080f1c 100%
        );
    color: #e2e8f0;
}

/* Main Container */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Header */

.brand {
    color: #34d399;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-bottom: 15px;
}

.main-title {
    font-size: clamp(32px, 4vw, 52px);
    font-weight: 800;
    color: #ffffff;
    line-height: 1.2;
    margin-bottom: 15px;
}

.highlight {
    color: #34d399;
}

.subtitle {
    color: #94a3b8;
    font-size: 17px;
    margin-bottom: 25px;
}

/* Section Titles */

.section-title {
    color: #ffffff;
    font-size: 23px;
    font-weight: 700;
    margin-bottom: 10px;
}

.section-caption {
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 20px;
}

/* Input */

.stTextArea textarea {
    background-color: #111f30 !important;
    color: #ffffff !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
    padding: 15px !important;
    font-size: 15px !important;
}

.stTextArea textarea:focus {
    border-color: #34d399 !important;
    box-shadow: 0 0 0 1px #34d399 !important;
}

/* Buttons */

.stButton > button {
    background-color: #172638;
    color: #e2e8f0;
    border: 1px solid #334155;
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background-color: #1e3a3a;
    color: #34d399;
    border-color: #34d399;
}

/* Primary Button */

.stButton > button[kind="primary"] {
    background: linear-gradient(
        90deg,
        #10b981,
        #059669
    );
    color: white;
    border: none;
    font-weight: 700;
    padding: 12px 24px;
}

.stButton > button[kind="primary"]:hover {
    background: #047857;
    color: white;
}

/* Result Card */

.result-card {
    background: linear-gradient(
        145deg,
        #102c2b,
        #122236
    );
    border: 1px solid #10b981;
    border-radius: 18px;
    padding: 28px;
    margin-top: 20px;
}

.result-label {
    color: #34d399;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
}

.result-category {
    color: white;
    font-size: 30px;
    font-weight: 800;
    margin-top: 15px;
}

.result-team {
    color: #cbd5e1;
    font-size: 17px;
    margin-top: 12px;
}

.result-note {
    color: #94a3b8;
    font-size: 13px;
    margin-top: 25px;
}

/* Empty State */

.empty-card {
    background-color: #101e2e;
    border: 1px dashed #334155;
    border-radius: 18px;
    padding: 45px 25px;
    text-align: center;
    margin-top: 20px;
}

.empty-icon {
    font-size: 45px;
    margin-bottom: 15px;
}

.empty-text {
    color: #94a3b8;
    font-size: 15px;
}

/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    margin-top: 60px;
    padding-top: 20px;
    border-top: 1px solid #243244;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# HEADER
# ---------------------------------

st.markdown("""
<div class="brand">
    ◈ OPSLENS / INTELLIGENT IT SUPPORT
</div>

<div class="main-title">
    Smart Ticket Routing<br>
    <span class="highlight">Powered by AI</span>
</div>

<div class="subtitle">
    Automatically classify IT support tickets and
    identify the right team for faster issue resolution.
</div>
""", unsafe_allow_html=True)

st.divider()


# ---------------------------------
# MAIN DASHBOARD
# ---------------------------------

left_col, right_col = st.columns(
    [1.5, 1],
    gap="large"
)

# ---------------------------------
# LEFT PANEL
# ---------------------------------

with left_col:

    st.markdown("""
    <div class="section-title">
        📝 Ticket Details
    </div>

    <div class="section-caption">
        Describe your IT issue or select a sample ticket.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**⚡ Quick Examples**")

    example_cols = st.columns(2)

    for index, (label, text) in enumerate(EXAMPLES.items()):

        with example_cols[index % 2]:

            st.button(
                label,
                key=f"example_{index}",
                use_container_width=True,
                on_click=use_example,
                args=(text,)
            )

    st.write("")

    description = st.text_area(
        "Ticket Description",
        key="ticket",
        height=200,
        max_chars=2000,
        placeholder=(
            "Example: I am unable to connect to "
            "the company VPN since this morning..."
        ),
        on_change=clear_prediction
    )

    st.caption(
        "💡 Tip: Include error messages, affected systems "
        "and relevant details for better classification."
    )

    predict_button = st.button(
        "🚀 Analyze & Route Ticket",
        type="primary",
        use_container_width=True
    )

    if predict_button:

        clear_prediction()

        if not description.strip():

            st.warning(
                "⚠️ Please enter a ticket description."
            )

        elif not MODEL_PATH.is_file():

            st.error(
                f"Model file not found: {MODEL_PATH}"
            )

        else:

            try:

                with st.spinner(
                    "Analyzing ticket..."
                ):

                    model = loaded_model(
                        str(MODEL_PATH),
                        MODEL_PATH.stat().st_mtime_ns
                    )

                    prediction = model.predict(
                        [description.strip()]
                    )[0]

                    st.session_state.category = (
                        str(prediction).strip().lower()
                    )

            except Exception as e:

                st.error(
                    f"Prediction failed: {e}"
                )


# ---------------------------------
# RIGHT PANEL
# ---------------------------------

with right_col:

    st.markdown("""
    <div class="section-title">
        🎯 Routing Suggestion
    </div>

    <div class="section-caption">
        AI-powered ticket classification result.
    </div>
    """, unsafe_allow_html=True)

    category = st.session_state.get("category")

    if category:

        team = TEAMS.get(
            category,
            "Manual Review Required"
        )

        icon = ICONS.get(
            category,
            "🎫"
        )

        safe_category = escape(category.title())
        safe_team = escape(team)

        st.markdown(f"""
        <div class="result-card">

            <div class="result-label">
                ✓ CLASSIFICATION COMPLETE
            </div>

            <div class="result-category">
                {icon} {safe_category}
            </div>

            <div class="result-team">
                Recommended Team:<br>
                <strong>{safe_team}</strong>
            </div>

            <div class="result-note">
                ✓ Ticket analyzed successfully.<br><br>
                Please review the recommendation
                before assigning the ticket.
            </div>

        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="empty-card">

            <div class="empty-icon">
                🎯
            </div>

            <h3 style="color:white;">
                Ready to Analyze
            </h3>

            <div class="empty-text">
                Enter your ticket details and click
                Analyze & Route Ticket.<br><br>

                Your recommended support team
                will appear here.
            </div>

        </div>
        """, unsafe_allow_html=True)


# ---------------------------------
# FOOTER
# ---------------------------------

st.markdown("""
<div class="footer">
    ◈ OpsLens | AI-Powered IT Ticket Classification
    <br>
    Developed by Imarticus
</div>
""", unsafe_allow_html=True)
