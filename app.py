import io
from pathlib import Path
from datetime import datetime

import streamlit as st

from text_utils import (
    to_upper, to_lower, strip_text, replace_text,
    count_substring, text_stats, preview_lines
)

st.set_page_config(page_title="Text Helper", page_icon="📝", layout="centered")
st.title("📝 Text Helper")

# --- Sidebar: Mode selector ---
mode = st.sidebar.radio("Mode", ["Read", "Append"], horizontal=False)

# --- File uploader ---
uploaded = st.file_uploader("Upload a .txt file", type=["txt"])

# Initialize session state for the working text
if "current_text" not in st.session_state:
    st.session_state.current_text = ""

def load_text_from_upload(uploaded_file) -> str:
    bytes_data = uploaded_file.read()
    try:
        # Try utf-8 first; if it fails, replace invalid chars
        return bytes_data.decode("utf-8", errors="replace")
    finally:
        uploaded_file.seek(0)

# Validate extension explicitly (defensive, even though type filter is set)
def is_txt(filename: str) -> bool:
    return Path(filename).suffix.lower() == ".txt"

if uploaded is None:
    st.info("Please upload a .txt file to begin.")
else:
    if not is_txt(uploaded.name):
        st.error("Only .txt files are supported.")
        st.stop()

    original_text = load_text_from_upload(uploaded)

    # First-time load or if user uploads a different file, reset working text
    if st.session_state.current_text == "" or st.session_state.get("last_filename") != uploaded.name:
        st.session_state.current_text = original_text
        st.session_state.last_filename = uploaded.name

    # --- Transform tools ---
    with st.expander("String tools", expanded=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("UPPERCASE"):
                st.session_state.current_text = to_upper(st.session_state.current_text)
        with col2:
            if st.button("lowercase"):
                st.session_state.current_text = to_lower(st.session_state.current_text)
        with col3:
            if st.button("strip"):
                st.session_state.current_text = strip_text(st.session_state.current_text)

        st.divider()

        # Replace
        st.subheader("Replace")
        r1, r2, r3 = st.columns([1, 1, 1])
        with r1:
            old = st.text_input("old", key="replace_old")
        with r2:
            new = st.text_input("new", key="replace_new")
        with r3:
            if st.button("Apply replace"):
                st.session_state.current_text = replace_text(st.session_state.current_text, old, new)

        # Count
        st.subheader("Count substring")
        c1, c2 = st.columns([2, 1])
        with c1:
            sub = st.text_input("substring", key="count_sub")
        with c2:
            if st.button("Count"):
                occurrences = count_substring(st.session_state.current_text, sub)
                st.info(f"Occurrences of '{sub}': {occurrences}")

    # --- Preview + Stats ---
    st.subheader("Preview (first 20 lines)")
    preview = preview_lines(st.session_state.current_text, n=20)
    if preview.strip() == "":
        st.code("(No content)")
    else:
        st.code(preview)

    lines, words, chars = text_stats(st.session_state.current_text)
    st.caption(f"Lines: {lines} | Words: {words} | Characters: {chars}")

    # --- Append mode / Save ---
    st.divider()
    if mode == "Read":
        st.warning("Saving is disabled in Read mode.")
    else:
        st.subheader("Append & Save")
        extra = st.text_area("Extra text to append", height=120, key="extra_append")

        # Compose downloadable content on click
        if st.button("Save edited file"):
            ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            combined = st.session_state.current_text
            if extra and extra.strip():
                combined = f"{combined}\n{extra}"
            combined = f"{combined}\n\nProcessed on: {ts}"

            # Create a BytesIO for download_button
            buffer = io.BytesIO(combined.encode("utf-8"))
            out_name = f"{Path(uploaded.name).stem}_edited.txt"
            st.download_button(
                label=f"Download {out_name}",
                data=buffer.getvalue(),
                file_name=out_name,
                mime="text/plain",
            )
            st.success("File is ready to download.")
