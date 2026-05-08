"""
Generate .docx from the updated fintech rerating article.
Handles: headings, bold/italic, tables with hyperlinks, paragraphs.
"""
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_hyperlink(paragraph, text, url):
    """Add a hyperlink to a paragraph."""
    part = paragraph.part
    r_id = part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('r:id'), r_id)
    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    c = OxmlElement('w:color')
    c.set(qn('w:val'), '0563C1')
    rPr.append(c)
    u = OxmlElement('w:u')
    u.set(qn('w:val'), 'single')
    rPr.append(u)
    sz = OxmlElement('w:sz')
    sz.set(qn('w:val'), '20')
    rPr.append(sz)
    new_run.append(rPr)
    new_run.text = text
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink

def parse_inline(paragraph, text, bold=False, italic=False):
    """Parse inline markdown: **bold**, *italic*, [text](url)."""
    # Pattern for links, bold, italic
    pattern = r'(\[([^\]]+)\]\(([^)]+)\)|\*\*([^*]+)\*\*|\*([^*]+)\*|([^[*]+))'
    for match in re.finditer(pattern, text):
        if match.group(2) and match.group(3):
            # Hyperlink [text](url)
            add_hyperlink(paragraph, match.group(2), match.group(3))
        elif match.group(4):
            # Bold **text**
            run = paragraph.add_run(match.group(4))
            run.bold = True
            run.font.size = Pt(10)
        elif match.group(5):
            # Italic *text*
            run = paragraph.add_run(match.group(5))
            run.italic = True
            run.font.size = Pt(10)
        elif match.group(6):
            run = paragraph.add_run(match.group(6))
            if bold:
                run.bold = True
            if italic:
                run.italic = True
            run.font.size = Pt(10)

def set_cell_shading(cell, color):
    """Set cell background color."""
    shading = OxmlElement('w:shd')
    shading.set(qn('w:fill'), color)
    shading.set(qn('w:val'), 'clear')
    cell._tc.get_or_add_tcPr().append(shading)

def add_table_from_lines(doc, header_line, data_lines):
    """Create a formatted table from markdown table lines."""
    headers = [h.strip() for h in header_line.split('|') if h.strip()]
    rows_data = []
    for line in data_lines:
        cols = [c.strip() for c in line.split('|') if c.strip()]
        if cols:
            rows_data.append(cols)

    num_cols = len(headers)
    table = doc.add_table(rows=1 + len(rows_data), cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.style = 'Table Grid'

    # Header row
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_shading(cell, '2F5496')

    # Data rows
    for r_idx, row in enumerate(rows_data):
        for c_idx in range(min(len(row), num_cols)):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ''
            p = cell.paragraphs[0]
            parse_inline(p, row[c_idx])
            for run in p.runs:
                run.font.size = Pt(9)
            if r_idx % 2 == 1:
                set_cell_shading(cell, 'F2F2F2')

    doc.add_paragraph()  # spacing after table

def process_markdown(doc, md_text):
    """Process markdown text and add to document."""
    lines = md_text.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Skip empty lines
        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if stripped == '---':
            doc.add_paragraph('_' * 60)
            i += 1
            continue

        # Headings
        if stripped.startswith('# ') and not stripped.startswith('## '):
            p = doc.add_heading(stripped[2:], level=0)
            i += 1
            continue
        if stripped.startswith('## '):
            doc.add_heading(stripped[3:], level=1)
            i += 1
            continue
        if stripped.startswith('### '):
            doc.add_heading(stripped[4:], level=2)
            i += 1
            continue

        # Table detection
        if '|' in stripped and i + 1 < len(lines) and '---' in lines[i + 1]:
            header_line = stripped
            i += 2  # skip separator
            data_lines = []
            while i < len(lines) and '|' in lines[i].strip() and lines[i].strip():
                data_lines.append(lines[i].strip())
                i += 1
            add_table_from_lines(doc, header_line, data_lines)
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        parse_inline(p, stripped)
        i += 1

def main():
    md_path = '/Users/ambikapande/Desktop/claude-projects/fintech-ipo-tracker/the-great-fintech-rerating-apr2026.md'
    docx_path = '/Users/ambikapande/Desktop/claude-projects/fintech-ipo-tracker/the-great-fintech-rerating-apr2026.docx'

    with open(md_path, 'r') as f:
        md_text = f.read()

    doc = Document()

    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(10)

    # Set heading styles
    for level in range(4):
        try:
            name = 'Heading {}'.format(level) if level > 0 else 'Title'
            hs = doc.styles[name]
            hs.font.color.rgb = RGBColor(0, 0, 0)
        except KeyError:
            pass

    process_markdown(doc, md_text)
    doc.save(docx_path)
    print('Generated: {}'.format(docx_path))

if __name__ == '__main__':
    main()
