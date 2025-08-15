import streamlit as st

from db_queries import init_db, search_missing_persons
from streamlit_helpers import display_person_card

st.set_page_config(page_title="Match Cases", page_icon="🧠", layout="wide")

init_db()

st.title("Match Cases")

query = st.text_input("Enter keywords (e.g., clothing color, last seen location, distinguishing marks)")

if st.button("Search"):
    try:
        results = search_missing_persons(query, limit=100)
        if not results:
            st.info("No matches found.")
        else:
            st.success(f"Found {len(results)} potential matches")
            cols = st.columns(3)
            for i, (person, score) in enumerate(results):
                with cols[i % 3]:
                    with st.container(border=True):
                        display_person_card(person)
                        st.caption(f"Similarity score: {score}")
    except Exception as e:
        st.error(f"Search failed: {e}")