from io import BytesIO

from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


class PDFExporter:

    @staticmethod
    def create_pdf(title: str, content: str):

        buffer = BytesIO()

        document = SimpleDocTemplate(buffer)

        styles = getSampleStyleSheet()

        title_style = styles["Title"]
        title_style.alignment = TA_CENTER

        heading_style = styles["Heading2"]

        body_style = styles["BodyText"]
        body_style.alignment = TA_JUSTIFY

        story = []

        story.append(Paragraph(title, title_style))
        story.append(Spacer(1, 20))

        for line in content.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.startswith("#"):

                text = line.replace("#", "").strip()

                story.append(Paragraph(text, heading_style))

            else:

                story.append(Paragraph(line, body_style))

            story.append(Spacer(1, 8))

        document.build(story)

        buffer.seek(0)

        return buffer