import os
import streamlit as st

from db_queries import init_db


st.set_page_config(
    page_title="Missing Person Finder (MVP)",
    page_icon="🧭",
    layout="wide",
)

# Ensure required directories exist
DATA_DIR = os.getenv("APP_DATA_DIR", os.path.join(os.path.dirname(__file__), "data"))
os.makedirs(os.path.join(DATA_DIR, "images"), exist_ok=True)

# Initialize database on app start
init_db()

st.title("Missing Person Finder (MVP)")

st.markdown(
    "This is a minimal viable product to register cases, list them, and perform simple keyword-based matching."
)

st.divider()

st.subheader("Navigate")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.page_link("pages/1_Register_New_Case.py", label="Register New Case", icon="➕")
with col2:
    st.page_link("pages/2_All_Cases.py", label="All Cases", icon="📋")
with col3:
    st.page_link("pages/3_Match_Cases.py", label="Match Cases", icon="🧠")
with col4:
    st.page_link("pages/4_Help.py", label="Help", icon="❓")

st.divider()

st.info(
    "Tip: Use the sidebar to switch pages at any time. Start by registering a new case."
)