# Text Helper (Streamlit)

A tiny Streamlit app to upload a `.txt`, preview the first 20 lines, run simple string tools, and (optionally) append text and download the edited file.

## Features
- Upload-only `.txt` (friendly rejection otherwise)
- Read vs Append modes
- Preview (20 lines) + stats (lines, words, chars)
- String tools: UPPERCASE, lowercase, strip, replace, count
- Append text and download the edited file with a timestamp

## Quickstart
```bash
pip install -r requirements.txt
streamlit run app.py
# 3) Run locally

```bash
# from inside text-helper (venv active if you created it)
pip install -r requirements.txt
streamlit run app.py