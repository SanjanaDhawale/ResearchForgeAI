import streamlit as st
from services.export.pdf_export import PDFExporter
from components.ui import load_css, hero_section, footer
from prompts import build_research_prompt
from services.ai.gemini_service import gemini_service
from services.document import DocumentProcessor
from services.export.docx_export import DocxExporter
from services.workflow import WorkflowEngine

# =====================================================
# Page Configuration
# =====================================================

st.set_page_config(
    page_title="ResearchForge AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_css()

# =====================================================
# Session State
# =====================================================

if "current_stage" not in st.session_state:
    st.session_state.current_stage = WorkflowEngine.reset()

if "generated_paper" not in st.session_state:
    st.session_state.generated_paper = ""

# =====================================================
# Sidebar
# =====================================================

with st.sidebar:

    st.title("📚 ResearchForge AI")

    st.markdown("---")

    st.subheader("Workflow Progress")

    for stage in WorkflowEngine.STAGES:

        if stage == st.session_state.current_stage:
            st.success(f"✅ {stage}")
        else:
            st.write(f"⬜ {stage}")

    st.markdown("---")

    st.info(
        """
Version: v1.4

AI Model: Gemini 3.6 Flash

Framework: Streamlit
"""
    )

# =====================================================
# Hero
# =====================================================

hero_section()

# =====================================================
# Input Section
# =====================================================

left, right = st.columns([2, 1])

with left:

    st.subheader("Research Information")

    research_topic = st.text_input(
        "Research Topic",
        placeholder="Example: AI-Based Crop Disease Detection",
    )

    research_objective = st.text_area(
        "Research Objective",
        placeholder="Describe your research objective...",
    )

    keywords = st.text_input(
        "Keywords",
        placeholder="AI, CNN, Agriculture",
    )

with right:

    st.subheader("Supporting Documents")

    uploaded_file = st.file_uploader(
        "Upload PDF / DOCX / TXT",
        type=["pdf", "docx", "txt"],
    )

    st.write("")

    generate_button = st.button(
        "🚀 Generate Research Paper",
        use_container_width=True,
    )

# =====================================================
# Output
# =====================================================

st.divider()

st.subheader("Generated Research Paper")

if generate_button:

    if not research_topic.strip():

        st.error("Please enter a research topic.")

    else:

        st.session_state.current_stage = "Research Planning"

        uploaded_content = DocumentProcessor.read(uploaded_file)

        prompt = build_research_prompt(
            research_topic,
            research_objective,
            keywords,
        )

        if uploaded_content.strip():

            prompt += f"""

Supporting Document

{uploaded_content}
"""
        with st.spinner("Generating research paper..."):

            result = gemini_service.generate(prompt)

        st.session_state.generated_paper = result

        st.session_state.current_stage = "Paper Draft"

        st.success("Research paper generated successfully!")

if st.session_state.generated_paper:

    st.markdown(st.session_state.generated_paper)

    doc = DocxExporter.create_document(
        research_topic if research_topic else "Research Paper",
        st.session_state.generated_paper,
    )

    pdf = PDFExporter.create_pdf(
        research_topic if research_topic else "Research Paper",
        st.session_state.generated_paper,
    )

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            "📥 Download DOCX",
            data=doc,
            file_name="ResearchForgeAI_Paper.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True,
        )

    with col2:

        st.download_button(
            "📄 Download PDF",
            data=pdf,
            file_name="ResearchForgeAI_Paper.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

    st.divider()

    st.subheader("Input Summary")

    if research_topic:
        st.write(f"**Topic:** {research_topic}")

    if research_objective:
        st.write(f"**Objective:** {research_objective}")

    if keywords:
        st.write(f"**Keywords:** {keywords}")

    if uploaded_file:
        st.success(f"Uploaded File:** {uploaded_file.name}")

else:

    st.info("Enter the research details and click Generate Research Paper.")

st.divider()

footer()