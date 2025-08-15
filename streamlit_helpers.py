import os
import uuid
from typing import Iterable, List

import streamlit as st
from PIL import Image

from data_models import MissingPerson


DATA_DIR = os.getenv("APP_DATA_DIR", os.path.join(os.path.dirname(__file__), "data"))
IMAGES_DIR = os.path.join(DATA_DIR, "images")


def save_uploaded_image(uploaded_file) -> str | None:
    if uploaded_file is None:
        return None
    os.makedirs(IMAGES_DIR, exist_ok=True)

    suffix = os.path.splitext(uploaded_file.name or "")[1].lower()
    if suffix not in [".jpg", ".jpeg", ".png", ".bmp", ".gif"]:
        suffix = ".jpg"

    filename = f"{uuid.uuid4().hex}{suffix}"
    file_path = os.path.join(IMAGES_DIR, filename)

    try:
        # Validate it's an image by opening via PIL, then save
        uploaded_file.seek(0)
        image = Image.open(uploaded_file)
        image.convert("RGB")
        image.save(file_path)
        return file_path
    except Exception:
        # If PIL fails, fallback to raw write
        try:
            uploaded_file.seek(0)
            with open(file_path, "wb") as out:
                out.write(uploaded_file.read())
            return file_path
        except Exception as e:
            st.error(f"Failed to save image: {e}")
            return None


def display_person_card(person: MissingPerson, max_width: int = 280) -> None:
    st.markdown(f"**{person.name}**")
    if person.age is not None:
        st.caption(f"Age: {person.age}")
    if person.image_path and os.path.exists(person.image_path):
        st.image(person.image_path, use_column_width=True)
    if person.description:
        st.write(person.description)


def display_person_grid(persons: List[MissingPerson], columns: int = 3) -> None:
    if not persons:
        st.info("No cases to display.")
        return
    cols = st.columns(columns)
    for idx, person in enumerate(persons):
        with cols[idx % columns]:
            with st.container(border=True):
                display_person_card(person)


def pagination_controls(total_items: int, page_size_default: int = 12) -> tuple[int, int, int]:
    left, middle, right = st.columns([1, 2, 1])
    with left:
        page_size = st.selectbox("Page size", options=[6, 12, 24, 48], index=[6,12,24,48].index(page_size_default))
    total_pages = max(1, (total_items + page_size - 1) // page_size)
    with middle:
        page = st.number_input("Page", min_value=1, max_value=total_pages, value=1, step=1)
    with right:
        st.write(f"Total: {total_items}")
    offset = (int(page) - 1) * int(page_size)
    return int(page), int(page_size), int(offset)