import streamlit as st
import base64

def set_bg(image_file="assets/background.png"):
    """Encodes a local image to base64 and injects custom CSS for styling."""
    try:
        with open(image_file, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()

        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url("data:image/png;base64,{encoded}");
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
                background-attachment: fixed;
            }}

            [data-testid="stHeader"] {{
                background: transparent;
            }}

            [data-testid="stSidebar"] {{
                background: rgba(0,0,0,0.7);
            }}

            .block-container {{
                background: rgba(0,0,0,0.35);
                border-radius: 15px;
                padding: 2rem;
            }}

            h1,h2,h3,h4,h5,h6,p,label {{
                color: white !important;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )
    except FileNotFoundError:
        st.warning(f"Background image '{image_file}' not found. Defaulting to standard style.")