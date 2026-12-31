from pathlib import Path
import re
from xml.sax.saxutils import escape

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

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
OUT = ROOT / "dist" / "SSC_2027_Suggestion_Sanjoy_Datta.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)

# Register embedded Unicode fonts. Fail the build rather than publish broken Bengali.
FONT_ROOT = Path("/usr/share/fonts")
regular = next(iter(FONT_ROOT.glob("**/NotoSansBengali-Regular.ttf")), None)
bold = next(iter(FONT_ROOT.glob("**/NotoSansBengali-Bold.ttf")), regular)
latin = next(iter(FONT_ROOT.glob("**/DejaVuSans.ttf")), None)
if not regular or not latin:
    raise RuntimeError("Required Bengali/Latin Unicode fonts are missing.")
pdfmetrics.registerFont(TTFont("Book", str(regular), shapable=True))
pdfmetrics.registerFont(TTFont("Book-Bold", str(bold), shapable=True))
pdfmetrics.registerFont(TTFont("Latin", str(latin)))
pdfmetrics.registerFontFamily("Book", normal="Book", bold="Book-Bold",
                              italic="Book", boldItalic="Book-Bold")

NAVY = colors.HexColor("#17324D")
BLUE = colors.HexColor("#315B78")
GOLD = colors.HexColor("#C69A43")
INK = colors.HexColor("#263746")
MUTED = colors.HexColor("#657583")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", fontName="Book-Bold", fontSize=27,
    leading=39, alignment=TA_CENTER, textColor=NAVY, spaceAfter=7))
styles.add(ParagraphStyle(name="CoverSub", fontName="Latin", fontSize=11,
    leading=17, alignment=TA_CENTER, textColor=BLUE))
styles.add(ParagraphStyle(name="CoverSubjects", fontName="Book-Bold", fontSize=11,
    leading=20, alignment=TA_CENTER, textColor=INK))
styles.add(ParagraphStyle(name="CoverAuthor", fontName="Book-Bold", fontSize=13,
    leading=21, alignment=TA_CENTER, textColor=NAVY))
styles.add(ParagraphStyle(name="CoverSmall", fontName="Book", fontSize=9,
    leading=15, alignment=TA_CENTER, textColor=MUTED))
styles.add(ParagraphStyle(name="IndexTitle", fontName="Book-Bold", fontSize=20,
    leading=28, textColor=NAVY, spaceAfter=12))
styles.add(ParagraphStyle(name="H1x", fontName="Book-Bold", fontSize=16,
    leading=23, textColor=NAVY, spaceBefore=9, spaceAfter=9, keepWithNext=True))
styles.add(ParagraphStyle(name="H2x", fontName="Book-Bold", fontSize=12,
    leading=18, textColor=BLUE, spaceBefore=8, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name="H3x", fontName="Book-Bold", fontSize=10.5,
    leading=16, textColor=INK, spaceBefore=6, spaceAfter=4, keepWithNext=True))
styles.add(ParagraphStyle(name="Bodyx", fontName="Book", fontSize=9.2,
    leading=14.5, textColor=INK, spaceAfter=5))
styles.add(ParagraphStyle(name="Smallx", fontName="Book", fontSize=8,
    leading=12, textColor=MUTED))

def inline(value):
    value = escape(value.strip())
    value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
    value = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<i>\1</i>", value)
    value = re.sub(r"`(.+?)`", r"<font name='Latin'>\1</font>", value)
    parts = re.split(r"(<[^>]+>)", value)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(
            r"[A-Za-z][A-Za-z0-9 .,:;!?&'()/+\-–—%]*",
            lambda m: "<font name='Latin'>" + m.group(0) + "</font>", parts[i])
    return "".join(parts)

def is_internal_heading(text):
    terms = (
        "archive", "database", "data ledger", "github", "source log",
        "public suggestion", "প্রশ্ন-উৎস", "প্রশ্নব্যাংক", "প্রশ্ন-আর্কাইভ",
        "বিগত প্রশ্ন থেকে", "দশ বছরের প্রশ্ন", "১০ বছরের প্রশ্ন",
        "source register", "coverage audit", "aggregate", "ঢাকা বোর্ড cq",
        "সীমাবদ্ধতা ও গবেষণা", "পূর্ণতা যাচাই", "প্রাথমিক অগ্রাধিকার",
    )
    value = text.casefold()
    return any(term.casefold() in value for term in terms)

def parse_md(path, available_width):
    story, para = [], []
    lines = path.read_text(encoding="utf-8").splitlines()
    def flush():
        if para:
            story.append(Paragraph(inline(" ".join(para)), styles["Bodyx"]))
            para.clear()
    i = 0
    skip_level = 0
    while i < len(lines):
        line = lines[i].strip()
        heading_level = 1 if line.startswith("# ") else 2 if line.startswith("## ") else 3 if line.startswith("### ") else 0
        if skip_level:
            if heading_level and heading_level <= skip_level:
                skip_level = 0
            else:
                i += 1
                continue
        if heading_level:
            heading_text = line[heading_level+1:].strip()
            if is_internal_heading(heading_text):
                skip_level = heading_level
                i += 1
                continue
        if line.startswith("|") and line.endswith("|"):
            flush()
            rows = []
            while i < len(lines):
                cur = lines[i].strip()
                if not (cur.startswith("|") and cur.endswith("|")):
                    break
                cells = [c.strip() for c in cur.strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                n = max(map(len, rows))
                data = []
                for ri, row in enumerate(rows):
                    row += [""] * (n-len(row))
                    data.append([Paragraph(inline(c), styles["Smallx"] if ri == 0 else styles["Bodyx"])
                                 for c in row])
                table = Table(data, colWidths=[available_width/n]*n,
                              repeatRows=1, hAlign="LEFT", splitByRow=1)
                table.setStyle(TableStyle([
                    ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#EAF0F4")),
                    ("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#C5CFD7")),
                    ("VALIGN",(0,0),(-1,-1),"TOP"),
                    ("LEFTPADDING",(0,0),(-1,-1),5),
                    ("RIGHTPADDING",(0,0),(-1,-1),5),
                    ("TOPPADDING",(0,0),(-1,-1),4),
                    ("BOTTOMPADDING",(0,0),(-1,-1),4),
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

class BookDoc(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height,
                      id="normal", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="book", frames=[frame], onPage=self.decorate)])
        self.heading_no = 0

    def decorate(self, canvas, doc):
        w, h = A4
        canvas.saveState()
        if doc.page == 1:
            # Deliberate, print-friendly cover design: frame, vertical accent and
            # restrained geometric details; all text remains selectable Unicode.
            canvas.setFillColor(colors.HexColor("#F7F9FB"))
            canvas.rect(0, 0, w, h, fill=1, stroke=0)
            canvas.setFillColor(NAVY)
            canvas.rect(0, h-13*mm, w, 13*mm, fill=1, stroke=0)
            canvas.setFillColor(GOLD)
            canvas.rect(0, 0, 7*mm, h, fill=1, stroke=0)
            canvas.setStrokeColor(colors.HexColor("#D8E0E6"))
            canvas.setLineWidth(1)
            canvas.roundRect(17*mm, 17*mm, w-34*mm, h-34*mm, 4*mm, fill=0, stroke=1)
            canvas.setFillColor(colors.HexColor("#E8EEF3"))
            canvas.circle(w-29*mm, 43*mm, 17*mm, fill=1, stroke=0)
            canvas.setFillColor(colors.HexColor("#D9E4EC"))
            canvas.circle(w-29*mm, 43*mm, 10*mm, fill=1, stroke=0)
        else:
            canvas.setStrokeColor(colors.HexColor("#D5DDE5"))
            canvas.line(18*mm, h-12*mm, w-18*mm, h-12*mm)
            canvas.setFillColor(MUTED)
            canvas.setFont("Book", 7.5)
            canvas.drawString(18*mm, h-9*mm, "এসএসসি ২০২৭ | সাজেশন ও উত্তরবই")
            canvas.line(18*mm, 15*mm, w-18*mm, 15*mm)
            canvas.drawString(18*mm, 10*mm, "প্রস্তুতকারক: সঞ্জয় দত্ত")
            canvas.drawRightString(w-18*mm, 10*mm, str(doc.page))
        canvas.restoreState()

    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph):
            return
        label = flowable.getPlainText().strip()
        if not label or re.fullmatch(r"[0-9০-৯ .—–-]+", label):
            return
        if flowable.style.name == "H1x":
            self.heading_no += 1
            key = "h-%d" % self.heading_no
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(label, key, 0, 0)
            self.notify("TOCEntry", (0, inline(label), self.page, key))
        elif flowable.style.name == "H2x" and self.heading_no:
            self.heading_no += 1
            key = "h-%d" % self.heading_no
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(label, key, 1, 0)
            self.notify("TOCEntry", (1, inline(label), self.page, key))

def main():
    story = [
        Spacer(1, 22*mm),
        Paragraph("এসএসসি ২০২৭", styles["CoverTitle"]),
        Paragraph("সাজেশন ও উত্তরবই", styles["CoverTitle"]),
        Spacer(1, 4*mm),
        Paragraph("SSC 2027  |  SUGGESTION &amp; ANSWER BOOK", styles["CoverSub"]),
        Spacer(1, 8*mm),
        Paragraph("বাংলা ১ম ও ২য় • ইংরেজি ১ম ও ২য়<br/>সাধারণ গণিত • পদার্থবিজ্ঞান • রসায়ন • জীববিজ্ঞান",
                  styles["CoverSubjects"]),
        Spacer(1, 15*mm),
        Paragraph("প্রস্তুতকারক: সঞ্জয় দত্ত", styles["CoverAuthor"]),
        Paragraph("Sanjoy Datta", styles["CoverSub"]),
        Spacer(1, 3*mm),
        Paragraph("বাংলাদেশের এসএসসি ২০২৭ পরীক্ষার্থীদের প্রস্তুতির সহায়ক বই",
                  styles["CoverSmall"]),
        PageBreak()
    ]

    # Publish only student-facing subject material. Research ledgers, source logs,
    # repository notes and internal database specifications are deliberately excluded.
    chapters = sorted(BOOK.glob("[0-1][1-1]-*.md"))
    # Explicitly select numbered teaching chapters 01 through 11, never 00/12/13.
    chapters = [p for p in sorted(BOOK.glob("*.md"))
                if re.match(r"^(0[1-9]|10|11|14|15|16|17|18)-", p.name)]
    if not chapters:
        raise RuntimeError("No student-facing subject chapters (01–11) found.")
    # A stable, reader-facing subject/chapter index. Page numbers are omitted
    # intentionally rather than risking stale or unresolved automatic references.
    story.append(Paragraph("বিষয়ভিত্তিক সূচিপত্র", styles["IndexTitle"]))
    story.append(Paragraph("বিষয় ও অধ্যায়ের তালিকা", styles["Smallx"]))
    story.append(Spacer(1, 4*mm))
    for path in chapters:
        headings = []
        skip_level = 0
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            depth = 1 if line.startswith("# ") else 2 if line.startswith("## ") else 3 if line.startswith("### ") else 0
            if skip_level:
                if depth and depth <= skip_level:
                    skip_level = 0
                else:
                    continue
            if depth:
                title = line[depth+1:].strip()
                if is_internal_heading(title):
                    skip_level = depth
                    continue
                if depth <= 2:
                    headings.append((0 if depth == 1 else 1, title))
        for depth, title in headings:
            style = styles["H2x"] if depth == 0 else styles["Smallx"]
            story.append(Paragraph(("• " if depth == 0 else "　– ") + inline(title), style))
    story.append(PageBreak())

    width = A4[0] - 36*mm
    for path in chapters:
        story.extend(parse_md(path, width))
        story.append(PageBreak())

    doc = BookDoc(str(OUT), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
                  topMargin=19*mm, bottomMargin=20*mm,
                  title="এসএসসি ২০২৭: সাজেশন ও উত্তরবই",
                  author="Sanjoy Datta",
                  subject="এসএসসি ২০২৭ পরীক্ষার বিষয়ভিত্তিক প্রস্তুতি")
    doc.build(story)
    print(f"Created {OUT} ({OUT.stat().st_size} bytes; {len(chapters)} student-facing chapters)")

if __name__ == "__main__":
    main()
