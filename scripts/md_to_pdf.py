from pathlib import Path
import markdown
from weasyprint import HTML

BASE = Path(__file__).resolve().parent.parent
MD = BASE / 'docs' / 'PROJECT_EXPLANATION.md'
OUT = BASE / 'docs' / 'PROJECT_EXPLANATION.pdf'

md_text = MD.read_text(encoding='utf-8')
html_body = markdown.markdown(md_text, extensions=['fenced_code', 'tables', 'toc'])
html = f"""<!doctype html>
<html>
<head>
<meta charset='utf-8'>
<meta name='viewport' content='width=device-width, initial-scale=1'>
<style>
body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial; margin: 1in; color:#111 }
h1,h2,h3 { color: #0b3d2e }
pre { background:#f6f8fa; padding:10px; border-radius:6px; overflow:auto }
code { background:#f1f1f1; padding:2px 4px; border-radius:4px }
table { border-collapse: collapse; width:100% }
th, td { border:1px solid #ddd; padding:8px }
</style>
</head>
<body>
{html_body}
</body>
</html>
"""

HTML(string=html, base_url=BASE.as_uri()).write_pdf(str(OUT))
print(f'Wrote {OUT}')
