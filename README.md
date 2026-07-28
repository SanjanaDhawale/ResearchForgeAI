# ResearchForge AI

An AI-powered research paper assistant that helps students, researchers, and educators create structured IEEE-style research paper drafts efficiently.

## Overview

ResearchForge AI simplifies the research writing workflow by guiding users from topic selection to a well-structured IEEE-style draft. It combines AI-assisted planning, outline generation, content generation, quality review, and document export into a single workflow.

The project is designed for educational and research purposes, helping users organize ideas, improve productivity, and create professional research paper drafts.

---

## Target Users

- Students
- Researchers
- Faculty members
- Academic project teams

---

## Features

- AI-assisted research topic planning
- Automatic outline generation
- Section-wise content generation
- IEEE-style draft formatting
- Content review and refinement
- DOCX export
- Simple Streamlit web interface

---

## Technology Stack

- Python
- Streamlit
- Gemini API
- python-docx

---

## Project Structure

```text
ResearchForge-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── modules/
├── utils/
├── templates/
├── exports/
└── assets/
```

---

## Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies from `requirements.txt`.
4. Configure the Gemini API key.
5. Run the Streamlit application.
6. Open the local URL displayed by Streamlit in your browser.

---

## Usage

1. Launch the application.
2. Enter a research topic.
3. Generate an outline.
4. Generate section-wise content.
5. Review and edit the generated draft.
6. Export the final IEEE-style draft as a DOCX document.

---

## Architecture

```text
User
   │
   ▼
Streamlit User Interface
   │
   ▼
Workflow Orchestrator
   │
   ▼
AI Service (Gemini API)
   │
   ▼
Research Draft Generator
   │
   ▼
Quality Review
   │
   ▼
IEEE-style DOCX Export
```

---

## Evaluation (v2)

The second version focused on improving workflow consistency and usability.

Results:

- Improved structured output generation.
- Better organization of paper sections.
- Cleaner document export.
- Simpler user workflow through a single orchestrated AI pipeline.

---

## Limitations

- AI-generated content should always be reviewed by the user.
- Generated references require manual verification.
- Internet access is required for AI generation.
- The application creates IEEE-style drafts but does not guarantee publication acceptance.
- Output quality depends on the clarity of the user's research prompt.

---

## Future Improvements

- PDF export
- Citation manager integration
- Multiple AI model support
- Collaborative editing
- Research history dashboard

---

## License

This project was developed as part of the FlyRank AI Fluency Program for educational purposes.