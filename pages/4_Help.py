import streamlit as st

st.set_page_config(page_title="Help", page_icon="❓", layout="centered")

st.title("Help")

st.markdown(
    """
    - Register New Case: Enter details and upload a photo.
    - All Cases: Browse all registered cases.
    - Match Cases: Search by keywords like location, clothing, or features to find similar cases.

    This MVP uses a simple keyword-based matching. Future versions will include AI-powered visual and textual matching.
    """
)