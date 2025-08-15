import os
import streamlit as st

from db_queries import add_missing_person, init_db
from streamlit_helpers import save_uploaded_image

st.set_page_config(page_title="Register New Case", page_icon="➕", layout="centered")

init_db()

st.title("Register New Case")

with st.form("register_case_form", clear_on_submit=False):
    name = st.text_input("Full Name", max_chars=200)
    age = st.number_input("Age", min_value=0, max_value=130, step=1, value=0)
    description = st.text_area("Description", help="Provide identifying details, last seen location, clothing, etc.")
    uploaded_image = st.file_uploader("Upload Photo", type=["jpg", "jpeg", "png", "bmp", "gif"])
    submitted = st.form_submit_button("Save Case")

if submitted:
    if not name.strip():
        st.error("Name is required")
    else:
        img_path = save_uploaded_image(uploaded_image) if uploaded_image else None
        age_value = int(age) if age and int(age) > 0 else None
        try:
            person_id = add_missing_person(name=name.strip(), age=age_value, description=description.strip(), image_path=img_path)
            st.success(f"Case saved with ID {person_id}")
            if img_path:
                st.image(img_path, caption="Saved image", use_column_width=True)
        except Exception as e:
            st.error(f"Failed to save case: {e}")