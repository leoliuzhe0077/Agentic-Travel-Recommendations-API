from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()

# Title
title = doc.add_heading('arrivia Project Functional Requirements', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Project background
doc.add_heading('Project background', level=1)
doc.add_paragraph('arrivia is a global travel loyalty technology company, providing white-label booking platforms for banks, financial institutions and membership organizations:')
bg_items = [
    'Size: 30,000+ trips | 700 airlines | 1M+ hotels | 30,000 car rental locations',
    'Architecture: multi-tenant, white-label architecture'
]
for item in bg_items:
    doc.add_paragraph(item, style='List Bullet')

# Core functional requirements
doc.add_heading('Core functional requirements', level=1)

doc.add_heading('1. MCP Server endpoints', level=2)
doc.add_paragraph('AI agents can discover and call APIs via MCP protocol:')

table1 = doc.add_table(rows=3, cols=2)
table1.style = 'Table Grid'
hdr_cells = table1.rows[0].cells
hdr_cells[0].text = 'Endpoints'
hdr_cells[1].text = 'Functions'
row1 = table1.rows[1].cells
row1[0].text = 'get_recommendations(member_id)'
row1[1].text = 'Get personalized travel recommendations'
row2 = table1.rows[2].cells
row2[0].text = 'get_member_profile(member_id)'
row2[1].text = 'Get member profile information'

doc.add_paragraph()

# Partner rules engine
doc.add_heading('2. Partner rules engine', level=2)
doc.add_paragraph('Multi-tenant architecture - must execute different rules based on partner ID:')

table2 = doc.add_table(rows=3, cols=2)
table2.style = 'Table Grid'
hdr_cells2 = table2.rows[0].cells
hdr_cells2[0].text = 'Rule types'
hdr_cells2[1].text = 'Examples'
table2.rows[1].cells[0].text = 'Recommendation limit'
table2.rows[1].cells[1].text = 'Some partners limit up to 3 recommendations per time'
table2.rows[2].cells[0].text = 'Category exclusion'
table2.rows[2].cells[1].text = 'Some partners completely exclude cruise recommendations'

doc.add_paragraph()

# Mock 服务
doc.add_heading('3. Mock services', level=2)
doc.add_paragraph('Need to simulate two upstream services:')

doc.add_heading('Member data service', level=3)
member_example = '''{
  "member_id": "M12345",
  "loyalty_tier": "Gold",
  "travel_history": [
    {
      "destination": "Paris",
      "dates": "2025-01-15 to 2025-01-22",
      "booking_type": "Flight + Hotel"
    }
  ],
  "partner_id": "P001"
}'''
doc.add_paragraph(member_example)

doc.add_heading('Partner config service', level=3)
partner_example = '''{
  "partner_id": "P001",
  "recommendation_cap": 3,
  "excluded_categories": ["cruise"]
}'''
doc.add_paragraph(partner_example)

# Recommendation service
doc.add_heading('4. Recommendation service', level=2)
doc.add_paragraph('Core business logic flow:')
logic_items = [
    'Get member information → call member data service',
    'Get partner rules → call config service',
    'Generate recommendations → based on travel history + loyalty tier',
    'Apply rules filter → execute recommendation limit + category exclusion',
    'Return result → return filtered recommendations list'
]
for i, item in enumerate(logic_items, 1):
    doc.add_paragraph(f'{i}. {item}')

# Frontend/CLI demo
doc.add_heading('5. Frontend/CLI demo', level=2)
doc.add_paragraph('Minimized demo interface:')
demo_items = ['Input member ID', 'Display recommendation results', 'Show how rules affect recommendations']
for item in demo_items:
    doc.add_paragraph(item, style='List Bullet')

# Data flow diagram
doc.add_heading('Full data flow', level=1)
flow_lines = [
    'AI Agent (Claude)',
    '       │',
    '       │ MCP Protocol',
    '       ▼',
    '┌─────────────────────────────────┐',
    '│         MCP Server              │',
    '│  - get_recommendations          │',
    '│  - get_member_profile           │',
    '└─────────────┬───────────────────┘',
    '              │',
    '              ▼',
    '┌─────────────────────────────────┐',
    '│     Recommendation Service      │',
    '│  1. Get member data                 │',
    '│  2. Get partner rules             │',
    '│  3. Generate original recommendations                 │',
    '│  4. Apply rules filter                 │',
    '└──────┬───────────────┬──────────┘',
    '       │               │',
    '       ▼               ▼',
    '┌──────────────┐ ┌──────────────┐',
    '│ Member Data  │ │ Partner Config│',
    '│   (Mock)     │ │    (Mock)    │',
    '└──────────────┘ └──────────────┘'
]
for line in flow_lines:
    doc.add_paragraph(line)

# Acceptance criteria
doc.add_heading('Acceptance criteria', level=1)
table3 = doc.add_table(rows=5, cols=2)
table3.style = 'Table Grid'
hdr_cells3 = table3.rows[0].cells
hdr_cells3[0].text = 'Requirements'
hdr_cells3[1].text = 'Description'
table3.rows[1].cells[0].text = 'MCP endpoints can be discovered'
table3.rows[1].cells[1].text = 'AI agents can discover and call endpoints'
table3.rows[2].cells[0].text = 'Rules execution correct'
table3.rows[2].cells[1].text = 'Partner A limits 3 recommendations, Partner B no limit'
table3.rows[3].cells[0].text = 'Category exclusion works'
table3.rows[3].cells[1].text = 'Partners excluding cruise will not receive cruise recommendations'
table3.rows[4].cells[0].text = 'End-to-end demo'
table3.rows[4].cells[1].text = 'CLI/frontend can fully demonstrate the process'

doc.add_paragraph()

# Constraints
doc.add_heading('Constraints', level=1)
table4 = doc.add_table(rows=5, cols=2)
table4.style = 'Table Grid'
hdr_cells4 = table4.rows[0].cells
hdr_cells4[0].text = 'Constraints'
hdr_cells4[1].text = 'Description'
table4.rows[1].cells[0].text = 'Existing infrastructure'
table4.rows[1].cells[1].text = 'Only AWS/Azure, containerized deployment'
table4.rows[2].cells[0].text = 'Partner config read only'
table4.rows[2].cells[1].text = 'Only read, not modify'
table4.rows[3].cells[0].text = '4 weeks delivery scope'
table4.rows[3].cells[1].text = 'Single engineer can deliver within 4 weeks'
table4.rows[4].cells[0].text = 'On-call responsibility'
table4.rows[4].cells[1].text = 'Team responsible for production maintenance'

# Delivery list
doc.add_heading('Delivery list', level=1)
doc.add_heading('Code part', level=2)
code_items = [
    'MCP Server endpoints (e.g. get_recommendations, get_member_profile)',
    'Partner rules execution (e.g. recommendation limit, category exclusion)',
    'Backend API + minimal frontend/CLI',
    'Mock services (e.g. member data, partner config)'
]
for item in code_items:
    doc.add_paragraph('✅ ' + item)

doc.add_heading('README document (Section A/B/C)', level=2)
readme_items = [
    'Section A: Architecture & trade-offs (300-500 words)',
    'Section B: Production ready & event response manual',
    'Section C: AI usage log (at least 3 interaction records)'
]
for item in readme_items:
    doc.add_paragraph(item, style='List Bullet')

doc.add_heading('Video demonstration', level=2)
video_items = [
    'Duration: 8-10 minutes (Senior level)',
    'Content: problem overview, code demonstration, improvement direction, AI collaboration discussion'
]
for item in video_items:
    doc.add_paragraph(item, style='List Bullet')

# Save document
doc.save('C:/Users/46705/Desktop/mcpserver/项目功能需求说明.docx')
print('文档已生成：项目功能需求说明.docx')
