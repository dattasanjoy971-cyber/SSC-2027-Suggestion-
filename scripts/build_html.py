from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
OUT = ROOT / "dist" / "SSC_2027_Suggestion_Sanjoy_Datta.html"

def render_inline(s):
    s = escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s

def render_md(text):
    out, para, in_list = [], [], False
    def flush():
        if para:
            out.append("<p>" + render_inline(" ".join(para)) + "</p>")
            para.clear()
    for line in text.splitlines():
        line=line.strip()
        if not line:
            flush()
            if in_list: out.append("</ol>"); in_list=False
        elif line.startswith("# "):
            flush()
            if in_list: out.append("</ol>"); in_list=False
            out.append("<h1>"+render_inline(line[2:])+"</h1>")
        elif line.startswith("## "):
            flush()
            if in_list: out.append("</ol>"); in_list=False
            out.append("<h2>"+render_inline(line[3:])+"</h2>")
        elif line.startswith("### "):
            flush()
            if in_list: out.append("</ol>"); in_list=False
            out.append("<h3>"+render_inline(line[4:])+"</h3>")
        elif re.match(r"^\d+\.\s+",line):
            flush()
            if not in_list: out.append("<ol>"); in_list=True
            out.append("<li>"+render_inline(re.sub(r"^\d+\.\s+","",line))+"</li>")
        elif line.startswith("- "):
            flush()
            if in_list: out.append("</ol>"); in_list=False
            out.append("<p class='bullet'>• "+render_inline(line[2:])+"</p>")
        elif line == "---":
            flush(); out.append("<hr>")
        elif line.startswith("> "):
            flush(); out.append("<blockquote>"+render_inline(line[2:])+"</blockquote>")
        else:
            para.append(line)
    flush()
    if in_list: out.append("</ol>")
    return "\\n".join(out)

def main():
    files=[p for p in sorted(BOOK.glob("*.md")) if re.match(r"^(0[1-9]|10|11|14|15|16|17|18)-",p.name)]
    body=[]
    for p in files:
        body.append("<section class='chapter'>"+render_md(p.read_text(encoding="utf-8"))+"</section>")
    html="""<!doctype html>
<html lang="bn"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>এসএসসি ২০২৭ সাজেশন ও উত্তরবই — Sanjoy Datta</title>
<style>
@font-face{font-family:NotoBengali;src:local('Noto Sans Bengali'),local('Noto Serif Bengali')}
:root{color-scheme:light}*{box-sizing:border-box}
body{margin:0;background:#eef2f5;color:#202d38;font-family:NotoBengali,'Noto Sans Bengali',sans-serif;line-height:1.85}
main{max-width:920px;margin:28px auto;background:white;padding:52px 64px;box-shadow:0 5px 28px #14253618}
.cover{text-align:center;padding:90px 15px 70px;border-bottom:3px solid #c49b50;margin-bottom:45px}
.cover h1{font-size:2.5rem;color:#17324d}.cover p{color:#536b7e}
.chapter{page-break-before:always;margin-bottom:3rem}
h1,h2,h3{line-height:1.45;color:#17324d;break-after:avoid}
h1{font-size:1.8rem;border-bottom:1px solid #d9e1e7;padding-bottom:.5rem}
h2{font-size:1.35rem;color:#315b78;margin-top:2rem}
h3{font-size:1.1rem}li{margin:.5rem 0;padding-left:.2rem}
blockquote{border-left:4px solid #c49b50;padding:.5rem 1rem;background:#f7f9fb}
.bullet{margin:.35rem 0}code{font-family:monospace}hr{border:0;border-top:1px solid #ddd;margin:2rem 0}
@media(max-width:700px){main{margin:0;padding:24px 18px}.cover{padding:55px 5px}}
@media print{body{background:white}main{box-shadow:none;margin:0;max-width:none;padding:18mm}.chapter{page-break-before:always}}
</style></head><body><main>
<header class="cover"><h1>এসএসসি ২০২৭</h1><h2>সাজেশন ও উত্তরবই</h2>
<p>SSC 2027 | SUGGESTION &amp; ANSWER BOOK</p>
<p>বাংলা ১ম ও ২য় • ইংরেজি ১ম ও ২য় • সাধারণ গণিত • পদার্থবিজ্ঞান • রসায়ন • জীববিজ্ঞান</p>
<p><strong>প্রস্তুতকারক: সঞ্জয় দত্ত</strong></p></header>
"""+"\\n".join(body)+"</main></body></html>"
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(html,encoding="utf-8")
    print(f"Created {OUT} ({OUT.stat().st_size} bytes; {len(files)} chapters)")
if __name__=="__main__": main()
