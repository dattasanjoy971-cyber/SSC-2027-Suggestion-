from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from xml.sax.saxutils import escape
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
OUT = ROOT / "dist" / "SSC_2027_Suggestion_Sanjoy_Datta.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)

regular = Path("/usr/share/fonts/truetype/noto/NotoSansBengali-Regular.ttf")
bold = Path("/usr/share/fonts/truetype/noto/NotoSansBengali-Bold.ttf")
if regular.exists():
    pdfmetrics.registerFont(TTFont("Book", str(regular), shapable=True))
    pdfmetrics.registerFont(TTFont("Book-Bold", str(bold if bold.exists() else regular), shapable=True))
    pdfmetrics.registerFontFamily("Book", normal="Book", bold="Book-Bold", italic="Book", boldItalic="Book-Bold")
    FONT, BOLD = "Book", "Book-Bold"
else:
    FONT, BOLD = "Helvetica", "Helvetica-Bold"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Cover", fontName=BOLD, fontSize=23, leading=32, alignment=TA_CENTER, spaceAfter=14))
styles.add(ParagraphStyle(name="Sub", fontName=FONT, fontSize=11, leading=18, alignment=TA_CENTER, textColor=colors.HexColor("#555555")))
styles.add(ParagraphStyle(name="H1x", fontName=BOLD, fontSize=16, leading=23, spaceBefore=9, spaceAfter=9))
styles.add(ParagraphStyle(name="H2x", fontName=BOLD, fontSize=12, leading=18, spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="H3x", fontName=BOLD, fontSize=10.5, leading=16, spaceBefore=6, spaceAfter=4))
styles.add(ParagraphStyle(name="Bodyx", fontName=FONT, fontSize=9.2, leading=14.5, spaceAfter=5))
styles.add(ParagraphStyle(name="Smallx", fontName=FONT, fontSize=8, leading=12, textColor=colors.HexColor("#555555")))

def inline(s):
    s = escape(s.strip())
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", s)
    return s

def parse_md(path):
    story, para = [], []
    def flush():
        if para:
            story.append(Paragraph(inline(" ".join(para)), styles["Bodyx"]))
            para.clear()
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            flush()
        elif line == "---":
            flush(); story.append(Spacer(1, 3*mm))
        elif line.startswith("# "):
            flush(); story.append(Paragraph(inline(line[2:]), styles["H1x"]))
        elif line.startswith("## "):
            flush(); story.append(Paragraph(inline(line[3:]), styles["H2x"]))
        elif line.startswith("### "):
            flush(); story.append(Paragraph(inline(line[4:]), styles["H3x"]))
        elif line.startswith("- ") or re.match(r"^\d+\. ", line):
            flush()
            item = line[2:] if line.startswith("- ") else line.split(". ", 1)[1]
            story.append(Paragraph("• " + inline(item), styles["Bodyx"]))
        elif line.startswith("> "):
            flush(); story.append(Paragraph(inline(line[2:]), styles["Smallx"]))
        else:
            para.append(line)
    flush()
    return story

def decorate(canvas, doc):
    w, h = A4
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#E8E8E8"))
    canvas.setFont(FONT, 22)
    canvas.translate(w/2, h/2); canvas.rotate(35)
    canvas.drawCentredString(0, 0, "Sanjoy datta")
    canvas.restoreState()
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#777777"))
    canvas.setFont("Helvetica", 8)
    canvas.drawString(18*mm, 11*mm, "SSC 2027 | Suggestion & Answer Book")
    canvas.drawRightString(w-18*mm, 11*mm, str(doc.page))
    canvas.restoreState()

def main():
    story = [Spacer(1, 48*mm), Paragraph("SSC 2027", styles["Cover"]),
             Paragraph("Suggestion &amp; Answer Book", styles["Cover"]),
             Spacer(1, 8*mm),
             Paragraph("বাংলা ১ম ও ২য় • English 1st &amp; 2nd • সাধারণ গণিত • পদার্থবিজ্ঞান • রসায়ন • জীববিজ্ঞান", styles["Sub"]),
             Spacer(1, 18*mm), Paragraph("প্রস্তুতকারক: Sanjoy datta", styles["Sub"]),
             Paragraph("বাংলাদেশের নিয়মিত SSC ২০২৭ পরীক্ষার্থীদের জন্য", styles["Sub"]), PageBreak()]
    for path in sorted(BOOK.glob("*.md")):
        story.extend(parse_md(path))
        story.append(PageBreak())
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm, topMargin=18*mm, bottomMargin=19*mm, title="SSC 2027 Suggestion & Answer Book", author="Sanjoy datta")
    doc.build(story, onFirstPage=decorate, onLaterPages=decorate)
    print(f"Created {OUT} ({OUT.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
