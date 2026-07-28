from pathlib import Path
import streamlit as st


def load_css():
    """
    Load the application's custom CSS.
    """
    css_file = Path("assets/style.css")

    if css_file.exists():
        with open(css_file, "r", encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True,
            )


def hero_section():
    """
    Display the application hero banner.
    """
    st.markdown(
        """
        <div class="hero-card">
            <h1>📚 ResearchForge AI</h1>
            <p>
                Generate professional IEEE-style research papers using
                Google Gemini AI with structured planning, drafting,
                review, and DOCX export.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def footer():
    """
    Display the application footer.
    """
    st.markdown(
        """
        <div class="footer">
            © 2026 ResearchForge AI | Built with Streamlit & Google Gemini
        </div>
        """,
        unsafe_allow_html=True,
    )