from io import BytesIO

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt
from docx.oxml.ns import qn


class DocxExporter:

    @staticmethod
    def create_document(title: str, content: str):

        document = Document()

        # ------------------------------------
        # Page Setup
        # ------------------------------------

        section = document.sections[0]

        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

        # ------------------------------------
        # Title
        # ------------------------------------

        title_para = document.add_heading(level=0)

        title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        run = title_para.add_run(title)

        run.font.name = "Times New Roman"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        run.font.size = Pt(18)
        run.bold = True

        # ------------------------------------
        # Body
        # ------------------------------------

        for line in content.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.startswith("###"):

                heading = document.add_heading(
                    line.replace("###", "").strip(),
                    level=3,
                )

                heading.style.font.name = "Times New Roman"
                heading.style.font.size = Pt(13)

            elif line.startswith("##"):

                heading = document.add_heading(
                    line.replace("##", "").strip(),
                    level=2,
                )

                heading.style.font.name = "Times New Roman"
                heading.style.font.size = Pt(14)

            elif line.startswith("#"):

                heading = document.add_heading(
                    line.replace("#", "").strip(),
                    level=1,
                )

                heading.style.font.name = "Times New Roman"
                heading.style.font.size = Pt(15)

            else:

                paragraph = document.add_paragraph()

                paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

                run = paragraph.add_run(line)

                run.font.name = "Times New Roman"
                run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
                run.font.size = Pt(12)

        # ------------------------------------
        # Footer
        # ------------------------------------

        document.add_page_break()

        footer = document.add_paragraph()

        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER

        run = footer.add_run(
            "Generated using ResearchForge AI\nPowered by Google Gemini"
        )

        run.italic = True
        run.font.name = "Times New Roman"
        run.font.size = Pt(10)

        # ------------------------------------
        # Save
        # ------------------------------------

        buffer = BytesIO()

        document.save(buffer)

        buffer.seek(0)

        return buffer