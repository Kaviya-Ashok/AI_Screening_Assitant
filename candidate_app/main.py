"""Candidate Streamlit app entry point.

Run with:  streamlit run candidate_app/main.py

Placeholder scaffold: loads environment variables via the shared
``services`` layer and reports configuration status. No database logic yet.
"""

import sys
from pathlib import Path

# Ensure the project root is importable so `services` resolves when Streamlit
# runs this file directly.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from services.config import get_settings


def main() -> None:
    st.set_page_config(page_title="Candidate Prequalification", page_icon="📝")
    st.title("Candidate Prequalification")

    settings = get_settings()

    if settings.is_configured():
        st.success("connected — environment loaded")
    else:
        st.warning(
            "connected (placeholder) — environment loaded, "
            "but some variables are missing. Copy .env.example to .env."
        )

    st.caption("Scaffold only — application features coming in later phases.")


if __name__ == "__main__":
    main()
