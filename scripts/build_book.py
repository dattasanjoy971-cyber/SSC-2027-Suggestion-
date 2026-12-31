from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle
)
from reportlab.platypus.tableofcontents import TableOfContents
from xml.sax.saxutils import escape
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
OUT = ROOT / "dist" / "SSC_2027_Suggestion_Sanjoy_Datta.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)

# Bengali Unicode font is mandatory. Never silently fall back to Helvetica,
# because that produces missing/garbled Bengali glyphs in the PDF.
FONT_ROOT = Path("/usr/share/fonts")
regular_candidates = list(FONT_ROOT.glob("**/NotoSansBengali-Regular.ttf"))
bold_candidates = list(FONT_ROOT.glob("**/NotoSansBengali-Bold.ttf"))
if not regular_candidates:
    raise RuntimeError(
        "Noto Sans Bengali Unicode font not found. Install fonts-noto-core "
        "before building the PDF; refusing to generate a broken Bengali PDF."
    )
regular = regular_candidates[0]
bold = bold_candidates[0] if bold_candidates else regular
pdfmetrics.registerFont(TTFont("Book", str(regular), shapable=True))
pdfmetrics.registerFont(TTFont("Book-Bold", str(bold), shapable=True))
pdfmetrics.registerFontFamily(
    "Book", normal="Book", bold="Book-Bold",
    italic="Book", boldItalic="Book-Bold"
)
latin_candidates = list(FONT_ROOT.glob("**/DejaVuSans.ttf"))
if not latin_candidates:
    raise RuntimeError("DejaVu Sans Latin fallback font not found.")
pdfmetrics.registerFont(TTFont("Latin", str(latin_candidates[0])))
FONT, BOLD = "Book", "Book-Bold"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="Cover", fontName=BOLD, fontSize=25, leading=36,
    alignment=TA_CENTER, textColor=colors.HexColor("#17324D"), spaceAfter=10
))
styles.add(ParagraphStyle(
    name="CoverSub", fontName=BOLD, fontSize=15, leading=23,
    alignment=TA_CENTER, textColor=colors.HexColor("#263F56"), spaceAfter=8
))
styles.add(ParagraphStyle(
    name="CoverLatin", fontName="Latin", fontSize=12, leading=18,
    alignment=TA_CENTER, textColor=colors.HexColor("#263F56"), spaceAfter=8
))
styles.add(ParagraphStyle(
    name="Sub", fontName=FONT, fontSize=10, leading=17,
    alignment=TA_CENTER, textColor=colors.HexColor("#505B66")
))
styles.add(ParagraphStyle(
    name="IndexTitle", fontName=BOLD, fontSize=20, leading=28,
    textColor=colors.HexColor("#17324D"), spaceAfter=12
))
styles.add(ParagraphStyle(
    name="H1x", fontName=BOLD, fontSize=16, leading=23,
    textColor=colors.HexColor("#17324D"), spaceBefore=9, spaceAfter=9,
    keepWithNext=True
))
styles.add(ParagraphStyle(
    name="H2x", fontName=BOLD, fontSize=12, leading=18,
    textColor=colors.HexColor("#31516B"), spaceBefore=8, spaceAfter=5,
    keepWithNext=True
))
styles.add(ParagraphStyle(
    name="H3x", fontName=BOLD, fontSize=10.5, leading=16,
    spaceBefore=6, spaceAfter=4, keepWithNext=True
))
styles.add(ParagraphStyle(
    name="Bodyx", fontName=FONT, fontSize=9.2, leading=14.5, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="Smallx", fontName=FONT, fontSize=8, leading=12,
    textColor=colors.HexColor("#555555")
))

def inline(s):
    s = escape(s.strip())
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r"<font name='Book'>\1</font>", s)
    # Bengali font has no Latin alphabet glyphs. Wrap Latin runs in a fallback font.
    parts = re.split(r"(<[^>]+>)", s)
    for idx in range(0, len(parts), 2):
        parts[idx] = re.sub(
            r"[A-Za-z][A-Za-z0-9 .,:;!?&'()/+\-–—%]*",
            lambda m: "<font name='Latin'>" + m.group(0) + "</font>",
            parts[idx]
        )
    return "".join(parts)

def parse_md(path):
    story, para = [], []
    lines = path.read_text(encoding="utf-8").splitlines()
    available_width = A4[0] - 36*mm

    def flush():
        if para:
            story.append(Paragraph(inline(" ".join(para)), styles["Bodyx"]))
            para.clear()

    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("|") and line.endswith("|"):
            flush()
            rows = []
            while i < len(lines):
                current = lines[i].strip()
                if not (current.startswith("|") and current.endswith("|")):
                    break
                cells = [x.strip() for x in current.strip("|").split("|")]
                if all(re.fullmatch(r":?-{2,}:?", x.replace(" ", "")) for x in cells):
                    i += 1
                    continue
                rows.append(cells)
                i += 1
            if rows:
                ncols = max(len(row) for row in rows)
                data = []
                for ridx, row in enumerate(rows):
                    padded = row + [""] * (ncols-len(row))
                    style = styles["Smallx"] if ridx == 0 else styles["Bodyx"]
                    data.append([Paragraph(inline(cell), style) for cell in padded])
                table = Table(
                    data, colWidths=[available_width/ncols]*ncols,
                    repeatRows=1, hAlign="LEFT", splitByRow=1
                )
                table.setStyle(TableStyle([
                    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#E9EEF3")),
                    ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#B8C0C8")),
                    ("VALIGN", (0,0), (-1,-1), "TOP"),
                    ("LEFTPADDING", (0,0), (-1,-1), 4),
                    ("RIGHTPADDING", (0,0), (-1,-1), 4),
                    ("TOPPADDING", (0,0), (-1,-1), 4),
                    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
                ]))
                story.extend([table, Spacer(1, 3*mm)])
            continue
        if not line:
            flush()
        elif line == "---":
            flush()
            story.append(Spacer(1, 3*mm))
        elif line.startswith("# "):
            flush()
            story.append(Paragraph(inline(line[2:]), styles["H1x"]))
        elif line.startswith("## "):
            flush()
            story.append(Paragraph(inline(line[3:]), styles["H2x"]))
        elif line.startswith("### "):
            flush()
            story.append(Paragraph(inline(line[4:]), styles["H3x"]))
        elif line.startswith("- ") or re.match(r"^\d+\.\s+", line):
            flush()
            item = line[2:] if line.startswith("- ") else re.split(r"\.\s+", line, maxsplit=1)[1]
            story.append(Paragraph("• " + inline(item), styles["Bodyx"]))
        elif line.startswith("> "):
            flush()
            story.append(Paragraph(inline(line[2:]), styles["Smallx"]))
        else:
            para.append(line)
        i += 1
    flush()
    return story

class BookDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        frame = Frame(
            self.leftMargin, self.bottomMargin, self.width, self.height,
            id="normal", leftPadding=0, rightPadding=0,
            topPadding=0, bottomPadding=0
        )
        self.addPageTemplates([PageTemplate(id="book", frames=[frame], onPage=self.decorate)])
        self._heading_count = 0
        self._has_subject_heading = False

    def beforeDocument(self):
        self._heading_count = 0
        self._has_subject_heading = False

    def decorate(self, canvas, doc):
        w, h = A4
        canvas.saveState()
        if doc.page > 1:
            canvas.setStrokeColor(colors.HexColor("#D5DDE5"))
            canvas.setLineWidth(0.45)
            canvas.line(18*mm, h-12*mm, w-18*mm, h-12*mm)
            canvas.setFillColor(colors.HexColor("#536575"))
            canvas.setFont(FONT, 7.5)
            canvas.drawString(18*mm, h-9*mm, "এসএসসি ২০২৭ | সাজেশন ও উত্তরবই")
            canvas.setStrokeColor(colors.HexColor("#D5DDE5"))
            canvas.line(18*mm, 15*mm, w-18*mm, 15*mm)
            canvas.setFont(FONT, 7.5)
            canvas.drawString(18*mm, 10*mm, "প্রস্তুতকারক: সঞ্জয় দত্ত")
            canvas.drawRightString(w-18*mm, 10*mm, str(doc.page))
        canvas.restoreState()

    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph):
            return
        text = flowable.getPlainText().strip()
        if not text or re.fullmatch(r"[0-9০-৯ .—–-]+", text):
            return
        if flowable.style.name == "H1x":
            if text == "এসএসসি ২০২৭: সাজেশন ও উত্তরবই":
                return
            self._has_subject_heading = True
            self._heading_count += 1
            key = "section-%d" % self._heading_count
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text, key, 0, 0)
            self.notify("TOCEntry", (0, inline(text), self.page, key))
        elif flowable.style.name == "H2x" and self._has_subject_heading:
            self._heading_count += 1
            key = "section-%d" % self._heading_count
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text, key, 1, 0)
            self.notify("TOCEntry", (1, inline(text), self.page, key))

def main():
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle(
            name="TOCSubject", fontName=FONT, fontSize=10.2, leading=17,
            leftIndent=5*mm, firstLineIndent=0, spaceBefore=2,
            textColor=colors.HexColor("#243E53")
        ),
        ParagraphStyle(
            name="TOCChapter", fontName=FONT, fontSize=8.6, leading=13,
            leftIndent=13*mm, firstLineIndent=0, spaceBefore=1,
            textColor=colors.HexColor("#526575")
        )
    ]
    toc.dotsMinLevel = 0

    story = [
        Spacer(1, 42*mm),
        Paragraph("এসএসসি ২০২৭", styles["Cover"]),
        Paragraph("সাজেশন ও উত্তরবই", styles["Cover"]),
        Spacer(1, 5*mm),
        Paragraph("SSC 2027 | Suggestion &amp; Answer Book", styles["CoverLatin"]),
        Spacer(1, 10*mm),
        Paragraph(
            "বাংলা ১ম ও ২য় • ইংরেজি ১ম ও ২য় • সাধারণ গণিত • "
            "পদার্থবিজ্ঞান • রসায়ন • জীববিজ্ঞান",
            styles["Sub"]
        ),
        Spacer(1, 22*mm),
        Paragraph("প্রস্তুতকারক: সঞ্জয় দত্ত", styles["CoverSub"]),
        Paragraph("Sanjoy Datta", styles["CoverLatin"]),
        Paragraph("বাংলাদেশের এসএসসি ২০২৭ পরীক্ষার্থীদের জন্য", styles["Sub"]),
        PageBreak(),
        Paragraph("বিষয়ভিত্তিক সূচিপত্র", styles["IndexTitle"]),
        Paragraph(
            "বিষয় ও অধ্যায়ের শিরোনাম থেকে পৃষ্ঠা নম্বর স্বয়ংক্রিয়ভাবে তৈরি হয়েছে।",
            styles["Smallx"]
        ),
        Spacer(1, 4*mm),
        toc,
        PageBreak()
    ]

    for path in sorted(BOOK.glob("*.md")):
        story.extend(parse_md(path))
        story.append(PageBreak())

    doc = BookDocTemplate(
        str(OUT), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
        topMargin=19*mm, bottomMargin=20*mm,
        title="এসএসসি ২০২৭: সাজেশন ও উত্তরবই",
        author="Sanjoy Datta",
        subject="বাংলা ইউনিকোড ফন্টে প্রস্তুত বিষয়ভিত্তিক সাজেশন ও উত্তরবই"
    )
    doc.multiBuild(story)
    print(f"Created {OUT} ({OUT.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
