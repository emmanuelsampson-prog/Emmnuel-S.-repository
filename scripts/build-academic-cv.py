"""Build the monochrome academic CV with ReportLab and Latin Modern fonts.

Dependencies: reportlab and the lmodern font package. Set LM_FONT_ROOT when
the TeX font tree is not at /usr/share/texmf/fonts.
"""
from pathlib import Path
import os
import shutil

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import EmbeddedType1Face, Font
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, PageBreak,
)

ROOT = Path(__file__).resolve().parents[1]
FONT_ROOT = Path(os.environ.get('LM_FONT_ROOT', '/usr/share/texmf/fonts'))
for name, stem in [('LM', 'lmr10'), ('LM-Bold', 'lmbx10'),
                   ('LM-Italic', 'lmri10'), ('LM-BoldItalic', 'lmbxi10'),
                   ('LM-Caps', 'lmcsc10')]:
    face = EmbeddedType1Face(str(FONT_ROOT / f'afm/public/lm/{stem}.afm'),
                             str(FONT_ROOT / f'type1/public/lm/{stem}.pfb'))
    face.ascent, face.descent = float(face.ascent), float(face.descent)
    pdfmetrics.registerTypeFace(face)
    pdfmetrics.registerFont(Font(name, face.name, 'WinAnsiEncoding'))
pdfmetrics.registerFontFamily('LM', normal='LM', bold='LM-Bold',
                              italic='LM-Italic', boldItalic='LM-BoldItalic')
pdfmetrics.registerFontFamily('LM-Caps', normal='LM-Caps', bold='LM-Caps',
                              italic='LM-Caps', boldItalic='LM-Caps')

BLACK = colors.black
WIDTH = 522
body = ParagraphStyle('Body', fontName='LM', fontSize=9.3, leading=10.4,
                      textColor=BLACK, spaceAfter=3, allowWidows=0, allowOrphans=0)
small = ParagraphStyle('Small', parent=body, fontSize=9, leading=9.8, spaceAfter=0)
right = ParagraphStyle('Right', parent=small, alignment=TA_RIGHT)
bullet_style = ParagraphStyle('Bullet', parent=body, leftIndent=18,
                             firstLineIndent=0, bulletIndent=7, spaceAfter=2,
                             bulletFontName='LM', bulletFontSize=8)
section_style = ParagraphStyle('Section', parent=body, fontName='LM-Caps',
                              fontSize=12, leading=13.4, spaceAfter=0,
                              keepWithNext=True)
name_style = ParagraphStyle('Name', parent=body, fontName='LM-Bold',
                           fontSize=17.2, leading=20, spaceAfter=0)


def p(text, style=body):
    return Paragraph(text, style)


def link(label, url):
    return f'<link href="{url}" color="#000000">{label}</link>'


def section(title):
    rule = HRFlowable(width='100%', thickness=.45, color=BLACK,
                     spaceBefore=1, spaceAfter=4)
    rule.keepWithNext = True
    return [Spacer(1, 5), p(title, section_style),
            rule]


def entry(title, location='', subtitle='', dates=''):
    rows = [[p('•', small), p(f'<b>{title}</b>'), p(location, right)]]
    if subtitle or dates:
        rows.append(['', p(f'<i>{subtitle}</i>', small), p(f'<i>{dates}</i>', right)])
    t = Table(rows, colWidths=[10, 350, 162], hAlign='LEFT')
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'),
                          ('LEFTPADDING', (0, 0), (-1, -1), 0),
                          ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                          ('TOPPADDING', (0, 0), (-1, -1), 0),
                          ('BOTTOMPADDING', (0, 0), (-1, -1), 1)]))
    return t


def bullet(text):
    return Paragraph(text, bullet_style, bulletText='•')


def detail(text):
    return p(text, ParagraphStyle('Detail', parent=small, leftIndent=10, spaceAfter=4))


def group(*items):
    return KeepTogether(list(items))


def awards():
    items = section('Fellowships, Awards and Scholarships')
    for award, date in [
        ('Stuart Weitzman Scholar, University of Pennsylvania', '2026'),
        ('Fellow, Institute of Management Consultants, Nigeria', '2026'),
        ('Perplexity AI Business Fellowship', '2025'),
        ('Staple Trust Bursary, London School of Economics and Political Science', '2013'),
        ('Ambassador E. O. Kolade Scholarship, London School of Economics and Political Science', '2013'),
    ]:
        table = Table([[p('• ' + award, small), p(date, right)]], colWidths=[465, 57])
        table.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
        items.append(table)
    return items


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(BLACK)
    canvas.setFont('LM', 8)
    canvas.drawString(45, 25, 'Emmanuel Amissah Sampson')
    canvas.drawRightString(567, 25, f'{doc.page}')
    canvas.restoreState()


story = []
header = Table([
    [p('Emmanuel Amissah Sampson', name_style),
     p(link('emmanuel.sampson@gmail.com', 'mailto:emmanuel.sampson@gmail.com'), right)],
    [p(' | '.join([link('Website', 'https://www.emmanuelsampson.com/'),
                  link('GitHub', 'https://github.com/emmanuelsampson-prog'),
                  link('LinkedIn', 'https://www.linkedin.com/in/emmanuelsampson/')]), small),
     p('Philadelphia, PA | +1 215-207-1589', right)],
], colWidths=[335, 187], hAlign='LEFT')
header.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'BOTTOM'),
                           ('LEFTPADDING', (0, 0), (-1, -1), 0),
                           ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                           ('TOPPADDING', (0, 0), (-1, -1), 0),
                           ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]))
story += [header]
story += section('Research Profile')
story += [p('Emmanuel Amissah Sampson is a Master of Urban Spatial Analytics candidate in the Department of City and Regional Planning at the University of Pennsylvania’s Stuart Weitzman School of Design. He studies how the location choices of firms and public facilities create spillovers across urban networks, how those choices shape access to everyday services and health care, and how digital technology shapes markets and access to land and services in African cities.')]

story += section('Education')
story += [group(
    entry('University of Pennsylvania', 'Philadelphia, PA',
          'Master of Urban Spatial Analytics (MUSA); Stuart Weitzman Scholar', 'Expected May 2027'),
    detail('<b>STEM-designated program.</b> Fall 2026: Statistical and Data Mining Methods for Urban Data Analysis; Public Policy Analytics; Geospatial Data Science in Python; AI for Urban Sustainability; Financing Climate-Resilient City Infrastructure.'),
    detail('<b>Planned, spring 2027:</b> Deep Learning with Python; Health Services and Policy Research Methods II: Causal Inference Using Secondary Data; Applied Econometrics II; Practicum; Introduction to International Development.'))]
story += [group(entry('Lancaster University', 'Lancaster, UK',
                       'Master of Business Administration (MBA), Distinction', '2019'),
                detail('<b>Coursework:</b> Business Economics; Operations Management; Business Research and Consultancy; Accounting and Finance for Managers.'))]
story += [group(entry('London School of Economics and Political Science', 'London, UK',
                       'MSc Development Management', '2015'),
                detail('<b>Academic focus:</b> Economic Development Policy; Quantitative Analysis; Research Design and Dissertation.'))]
story += [group(entry('Kwame Nkrumah University of Science and Technology', 'Kumasi, Ghana',
                       'BSc Business Administration (Banking &amp; Finance), First Class Honours', '2009'),
                detail('<b>Quantitative foundation:</b> Business Mathematics; Business Statistics; Quantitative Methods; Business Economics; Introduction to Operations Management.'))]

story += section('Research Experience and Projects')
story += [entry('University of Pennsylvania', 'Philadelphia, PA',
                'Graduate research reports and coursework', '2026 - Present')]
projects = [
    ('Pharmacy Closures and Access in Philadelphia, 2023-2025',
     'https://emmanuelsampson-prog.github.io/pharmacy-access-philadelphia/',
     'Research report. Compiled a closure ledger for 41 Rite Aid locations. Network routing from 62 tract origins shows modeled walks to receiving pharmacies rising from 9.0 to 16.0 minutes. Developed a spatial difference-in-differences design for travel and emissions.'),
    ('Grocery Closures and Neighborhood Access in Chicago, 2021-2025',
     'https://emmanuelsampson-prog.github.io/grocery-access-chicago/',
     'Research report. Verified six closures and openings using USDA SNAP and food-inspection records. The largest modeled walking-access loss was around Kenwood’s Walmart (11.5 to 16.1 minutes), with an Englewood replacement reversing a closure.'),
    ('Equity-aware bike-share siting: Indego',
     'https://emmanuelsampson-prog.github.io/indego-siting/',
     'Geospatial Data Science in Python (MUSA 5500). Built a siting tool from 2.9 million trips, SEPTA ridership, and OpenStreetMap networks. A random forest tested on held-out 2 km blocks explains 70% of station-ridership variation. Weighting need shifts 20 priority sites to neighborhoods with median household income of $37,100 rather than $96,800.'),
    ('Mapping Philadelphia’s tree canopy',
     'https://emmanuelsampson-prog.github.io/tree-canopy-philadelphia/',
     'AI for Urban Sustainability (MUSA 6950). Trained a U-Net on 2017 NAIP aerial imagery to reproduce Philadelphia’s 1 m tree-canopy map in held-out areas (tree IoU 0.75; F1 0.86), and tested transfer to the 2019 and 2022 flights.'),
    ('Car-free households and urban accessibility', '',
     'Public Policy Analytics (MUSA 5080). Built a cross-validated model across 381 Philadelphia tracts, engineering spatial features from city open-data APIs (crime, 311, bike share) and cutting prediction error by 25%.'),
    ('Housing values and spatial model diagnostics', '',
     'Statistical and Data Mining Methods (MUSA 5000). Modeled median house values across 1,720 Philadelphia block groups using multiple regression in R, log transformations, stepwise AIC selection, five-fold cross-validation, and residual diagnostics identifying spatial clustering in errors (team of three).'),
]
for title, url, description in projects:
    title = link(title, url) if url else title
    story += [group(bullet(f'<b>{title}</b>'),
                    p(description, ParagraphStyle('ProjectDetail', parent=small, leftIndent=27, spaceAfter=3)))]

story += awards()
story += [PageBreak()]
story += section('Selected Publications')
publications = [
    ('Sampson, E. (2026). Ethical AI in Financial Systems: A Risked-Based Framework for Responsible Innovation. <i>International Journal of Management and Organizational Research, 5</i>(1), 104-111.', '10.54660/IJMOR.2026.5.1.104-111'),
    ('Sampson, E. (2025). AI, Ethics, and Access: Designing Inclusive Digital Systems for the Next Billion Users. <i>IIARD International Journal of Economics and Business Management, 11</i>(9), 493-513.', '10.56201/ijebm.vol.11.no9.2025.pg493.513'),
    ('Sampson, E. (2025). AI and Financial Inclusion: Analyzing the Impact of Intelligent Systems on Underserved Populations. <i>International Journal of Financial Management and Economics, 8</i>(1), 606-619.', '10.33545/26179210.2025.v8.i1.700'),
    ('Sampson, E., &amp; Narteh-Kofi, E. (2025). Digital Sales Transformation in Sub-Saharan Africa: Impacts on Cross-Border Trade and Global Market Integration. <i>World Journal of Advanced Research and Reviews, 27</i>(3), 1092-1101.', '10.30574/wjarr.2025.27.3.3249'),
    ('Sampson, E., &amp; Annor, A. S. (2024). Digital Diplomacy: How Technology Is Becoming a Soft Power Tool for Emerging Economies. <i>International Journal of Management Studies and Social Science Research, 6</i>(3), 370-387.', '10.56293/IJMSSSR.2024.5044'),
    ('Ogundipe, F., Sampson, E., Bakare, O. I., Oketola, O., &amp; Yusuf, R. A. (2022). Technology for a Sustainable Future: Unlocking the Power of Digital Transformation. <i>Journal of Frontiers in Multidisciplinary Research, 3</i>(2), 146-156.', '10.54660/.IJFMR.2022.3.2.146-156'),
]
for citation, doi in publications:
    story += [p(citation + ' ' + link('doi:' + doi, 'https://doi.org/' + doi) + '.',
                ParagraphStyle('Citation', parent=body, leftIndent=10, firstLineIndent=-10, spaceAfter=3))]

story += section('Professional Experience')
jobs = [
    ('Leica Geosystems (Hexagon)', 'East and Central Africa', 'Geospatial Regional Manager', 'Feb. 2025 - Aug. 2026', [
        'Led market strategy, P&amp;L, partnerships, and delivery of geospatial solutions; delivered $10.2 million in regional revenue and 42% year-over-year growth across mining, government, and construction accounts.',
        'Secured $1.8 million in government and donor-funded contracts; grew East Africa partner business revenue by 200% in H1 2026.']),
    ('Vela Sustainability Technologies', 'Western and Central Africa', 'Business Development Consultant', 'Sept. 2024 - Jan. 2025', [
        'Supported market development for industrial-hygiene and occupational-health software, engaging stakeholders on exposure monitoring, compliance, and sustainability performance.']),
    ('Trimble Inc.', 'African markets', 'Geospatial Business Development Manager, Market Expansion and Strategic Accounts', 'Sept. 2015 - Dec. 2023', [
        'Led institutional and funded-project development; donor intelligence and engagement strategies contributed to an approximately $85 million funded-project pipeline over eight years.',
        'Helped secure land and site permits for CORS networks supporting land administration; supported a $3 million World Bank-funded geospatial infrastructure project in Tanzania.',
        'Worked with public agencies, consultants, and technical teams on GIS, GPS/GNSS, surveying, mapping, reality capture, and digital-twin adoption in mining, construction, infrastructure, and government.']),
    ('De La Rue', 'West and Central Africa', 'Strategic Account Manager', 'May 2021 - Oct. 2022', [
        'Managed strategic public-sector and enterprise accounts, including Ghana’s Digital Tax Stamp solution.']),
    ('Catholic Relief Services / CARE International / AngloGold Ashanti Malaria Control / MTN Ghana', '', 'Development, health, agriculture and telecommunications', '2009 - 2015', [
        'Ghana and Côte d’Ivoire. Co-led Cocoa Life value-chain research; developed procurement and logistics strategy for a five-year, $150 million Global Fund malaria-control project; led improvements that reduced inventory days by 40% and generated approximately $1 million in savings.']),
]
for employer, location, role, dates, points in jobs:
    story += [group(entry(employer, location, role, dates),
                    *[p('• ' + point, ParagraphStyle('Job', parent=small, leftIndent=18, firstLineIndent=-8, spaceAfter=1)) for point in points],
                    Spacer(1, 1))]

story += section('Skills and Methods')
skills = [
    '<b>Programming and analytics:</b> Python (pandas, GeoPandas, NumPy, Rasterio, Xarray, PyCUDA, Matplotlib); R (tidyverse, tidycensus, caret, lmtest); data cleaning, visualization, statistical modeling and reproducible analysis.',
    '<b>Spatial analysis:</b> ArcGIS Pro, QGIS, GeoDa; raster/vector analysis; spatial autocorrelation; spatial lag, spatial error and geographically weighted regression; logistic and multinomial choice models; point patterns; network accessibility and gravity/Huff models.',
    '<b>Applied GeoAI:</b> U-Net semantic segmentation; random forests; aerial-imagery analysis; spatially blocked cross-validation; held-out evaluation and temporal transfer assessment.',
    '<b>Further methodological training:</b> Causal inference with spatial spillovers and interference; spatial interaction and spatiotemporal analysis; geographic bias, transparency and transferability in spatial machine learning.',
]
for text in skills:story += [p('• ' + text, ParagraphStyle('Skill', parent=small, leftIndent=10, firstLineIndent=-10, spaceAfter=1))]

story += section('Service and Activities')
for text in ['Proctor, University of Pennsylvania (2026 - Present).',
             'Mentor to students in Ghana pursuing scholarship-funded graduate study at U.S. universities.',
             'Member, Student Planning Association (MUSA), Stuart Weitzman School of Design Student Association, and Penn African Students Association, University of Pennsylvania.']:
    story += [p('• ' + text, ParagraphStyle('Service', parent=small, leftIndent=10, firstLineIndent=-10, spaceAfter=2))]

output = ROOT / 'assets/Emmanuel_Sampson_Academic_CV.pdf'
doc = BaseDocTemplate(str(output), pagesize=letter,
                        leftMargin=45, rightMargin=45, topMargin=33, bottomMargin=39,
                        title='Emmanuel Amissah Sampson - Curriculum Vitae',
                        author='Emmanuel Amissah Sampson',
                        subject='Urban spatial analytics, location decisions, urban networks and access',
                        pageCompression=1)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height,
              leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates(PageTemplate(id='CV', frames=[frame], onPage=footer))
doc.build(story)
shutil.copy2(output, ROOT / 'Emmanuel_Sampson_CV.pdf')
print(output)
