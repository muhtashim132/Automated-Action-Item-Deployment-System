#!/usr/bin/env python3
"""
Convert PROJECT-REPORT.md to professional PDF
Uses reportlab for high-quality PDF generation
"""

import os
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import re

def read_markdown(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()

def convert_markdown_to_pdf(md_file, pdf_file):
    # Create PDF document
    doc = SimpleDocTemplate(
        pdf_file,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch,
    )
    
    # Container for PDF elements
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#1a3a52'),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.HexColor('#2c5aa0'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Oblique'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1a3a52'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2c5aa0'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=12,
        leading=14
    )
    
    # Read markdown file
    content = read_markdown(md_file)
    
    # Parse and process markdown
    lines = content.split('\n')
    
    # Add title page
    elements.append(Spacer(1, 1.5*inch))
    elements.append(Paragraph("Automated Action-Item Deployment System", title_style))
    elements.append(Spacer(1, 0.2*inch))
    elements.append(Paragraph("Intelligent Meeting-to-Execution Pipeline with Zero Human Intervention", subtitle_style))
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph("Nutragenix Systems Engineering", body_style))
    elements.append(Paragraph("January 29, 2026", body_style))
    elements.append(Paragraph("Version 1.0 | Professional Documentation", body_style))
    elements.append(Spacer(1, 2*inch))
    
    # Add table of contents
    elements.append(PageBreak())
    elements.append(Paragraph("TABLE OF CONTENTS", heading1_style))
    elements.append(Spacer(1, 0.3*inch))
    
    toc_items = [
        "1. Executive Summary",
        "2. System Architecture",
        "3. Implementation Guide",
        "4. Edge Case Handling",
        "5. Performance & Scalability",
        "6. Implementation Roadmap",
        "7. Risk Assessment & Mitigation",
        "8. Key Differentiators",
        "9. Conclusion",
    ]
    
    for item in toc_items:
        elements.append(Paragraph(item, body_style))
    
    elements.append(Spacer(1, 1*inch))
    elements.append(PageBreak())
    
    # Process content sections
    in_code_block = False
    current_section = []
    
    for line in lines:
        # Skip frontmatter
        if line.startswith('---'):
            continue
        
        # Handle code blocks
        if line.startswith('```'):
            in_code_block = not in_code_block
            continue
        
        if in_code_block:
            continue
        
        # Handle headings
        if line.startswith('# ') and not line.startswith('# #'):
            if current_section:
                content_text = '\n'.join(current_section)
                if content_text.strip():
                    elements.append(Paragraph(content_text, body_style))
                current_section = []
            elements.append(PageBreak())
            heading = line.replace('# ', '').strip()
            elements.append(Paragraph(heading, heading1_style))
            elements.append(Spacer(1, 0.2*inch))
            
        elif line.startswith('## '):
            if current_section:
                content_text = '\n'.join(current_section)
                if content_text.strip():
                    elements.append(Paragraph(content_text, body_style))
                current_section = []
            heading = line.replace('## ', '').strip()
            elements.append(Paragraph(heading, heading2_style))
            elements.append(Spacer(1, 0.1*inch))
            
        elif line.startswith('### '):
            if current_section:
                content_text = '\n'.join(current_section)
                if content_text.strip():
                    elements.append(Paragraph(content_text, body_style))
                current_section = []
            heading = line.replace('### ', '').strip()
            elements.append(Paragraph(heading, heading2_style))
            
        elif line.startswith('| ') or line.startswith('---'):
            # Skip table formatting for now (simplified)
            continue
            
        elif line.strip():
            # Regular paragraph
            current_section.append(line.strip())
        else:
            # Empty line = end of paragraph
            if current_section:
                content_text = '\n'.join(current_section)
                if content_text.strip():
                    elements.append(Paragraph(content_text, body_style))
                current_section = []
            elements.append(Spacer(1, 0.1*inch))
    
    # Add any remaining content
    if current_section:
        content_text = '\n'.join(current_section)
        if content_text.strip():
            elements.append(Paragraph(content_text, body_style))
    
    # Build PDF
    doc.build(elements)
    print(f"✓ PDF generated successfully: {pdf_file}")
    print(f"✓ File size: {os.path.getsize(pdf_file) / 1024:.1f} KB")

if __name__ == "__main__":
    md_file = "PROJECT-REPORT.md"
    pdf_file = "PROJECT-REPORT.pdf"
    
    if os.path.exists(md_file):
        print(f"Converting {md_file} to {pdf_file}...")
        convert_markdown_to_pdf(md_file, pdf_file)
    else:
        print(f"Error: {md_file} not found!")
