from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

BASE = Path(__file__).resolve().parent.parent
MD = BASE / 'docs' / 'PROJECT_EXPLANATION.md'
OUT = BASE / 'docs' / 'PROJECT_EXPLANATION_simple.pdf'

text = MD.read_text(encoding='utf-8')
lines = text.splitlines()

styles = getSampleStyleSheet()
# Use unique style names to avoid KeyError if defaults exist
styles.add(ParagraphStyle(name='MyHeading1', fontSize=18, leading=22, spaceAfter=12, spaceBefore=12, alignment=0))
styles.add(ParagraphStyle(name='MyHeading2', fontSize=14, leading=18, spaceAfter=8, spaceBefore=8, alignment=0))
styles.add(ParagraphStyle(name='MyBody', fontSize=10.5, leading=14))

story = []
for line in lines:
    if not line.strip():
        story.append(Spacer(1, 6))
        continue
    if line.startswith('# '):
        story.append(Paragraph(line.lstrip('# ').strip(), styles['MyHeading1']))
    elif line.startswith('## '):
        story.append(Paragraph(line.lstrip('# ').strip(), styles['MyHeading2']))
    elif line.startswith('### '):
        story.append(Paragraph(line.lstrip('# ').strip(), styles['MyHeading2']))
    else:
        # preserve code blocks and lists with monospace-like spacing
        story.append(Paragraph(line.replace('`', ''), styles['MyBody']))


doc = SimpleDocTemplate(str(OUT), pagesize=letter,
                        rightMargin=inch/1.25, leftMargin=inch/1.25,
                        topMargin=inch/1.0, bottomMargin=inch/1.0)

doc.build(story)
print(f'Wrote {OUT}')
