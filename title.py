import streamlit as st

st.set_page_config(page_title="EqualWorld", layout="wide")

# ---- HEADER STYLE ----
st.markdown("""
    <style>
        .top-bar {
            display: flex;
            align-items: center;
            padding: 18px 25px;
            background-color: #0A1A2F;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        .top-bar img {
            width: 45px;
            margin-right: 15px;
        }
        .top-bar-title {
            color: white;
            font-size: 28px;
            font-weight: 700;
        }
    </style>
""", unsafe_allow_html=True)

# ---- LOGO + TITLE (Paste this ABOVE iframe) ----
st.markdown(
    f"""
    <div class="top-bar">
        <img src="https://raw.githubusercontent.com/YOUR_USERNAME/YOUR_REPO/main/assets/logo.png">
        <div class="top-bar-title">EqualWorld</div>
    </div>
    """,
    unsafe_allow_html=True
)
st.components.v1.iframe(
    "https://app.powerbi.com/view?r=eyJrIjoiZTM1NzI4MzMtNThkZS00MDI4LWJkMGYtNjFhMzAzNDMyZjEwIiwidCI6ImZiM2Y3MDI4LTdhZTgtNDE5Zi05YWJmLWNhNjFiZDhkMWNlZCJ9",
    width=1000,
    height=600
)
