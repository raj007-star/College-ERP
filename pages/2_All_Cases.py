import streamlit as st

from db_queries import count_missing_persons, get_all_missing_persons, init_db
from streamlit_helpers import display_person_grid, pagination_controls

st.set_page_config(page_title="All Cases", page_icon="📋", layout="wide")

init_db()

st.title("All Cases")

try:
    total = count_missing_persons()
    page, page_size, offset = pagination_controls(total_items=total, page_size_default=12)
    persons = get_all_missing_persons(offset=offset, limit=page_size)
    display_person_grid(persons)
except Exception as e:
    st.error(f"Failed to load cases: {e}")