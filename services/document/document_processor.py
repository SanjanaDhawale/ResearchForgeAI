from pathlib import Path
from docx import Document


class DocumentProcessor:

    @staticmethod
    def read(uploaded_file):

        if uploaded_file is None:
            return ""

        suffix = Path(uploaded_file.name).suffix.lower()

        try:

            if suffix == ".txt":
                return uploaded_file.read().decode("utf-8")

            elif suffix == ".docx":

                doc = Document(uploaded_file)

                return "\n".join(
                    paragraph.text
                    for paragraph in doc.paragraphs
                    if paragraph.text.strip()
                )

            elif suffix == ".pdf":
                return (
                    "PDF upload detected.\n"
                    "PDF extraction will be added in the next step."
                )

        except Exception as e:
            return f"Document Error: {e}"

        return ""