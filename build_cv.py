"""Create the academic CV. Optional dependency: pip install reportlab."""
from pathlib import Path
from html import escape
import json
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether
from reportlab.lib.pagesizes import A4

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'assets/pdf/Sanjay_Bhargav_Dharavath_CV.pdf'
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='NameCV',fontName='Helvetica-Bold',fontSize=24,leading=29,textColor=colors.HexColor('#172a38'),spaceAfter=7))
styles.add(ParagraphStyle(name='SectionCV',fontName='Helvetica-Bold',fontSize=11,leading=15,textColor=colors.HexColor('#245aca'),spaceBefore=17,spaceAfter=8))
styles.add(ParagraphStyle(name='BodyCV',fontName='Helvetica',fontSize=9.4,leading=14,textColor=colors.HexColor('#253849'),spaceAfter=6))
styles.add(ParagraphStyle(name='SmallCV',fontName='Helvetica',fontSize=8.5,leading=12,textColor=colors.HexColor('#52616d'),spaceAfter=5))
story=[]
def p(t,style='BodyCV'):return Paragraph(t,styles[style])
def add(t,style='BodyCV'):story.append(p(t,style))
def section(t):add(t.upper(),'SectionCV')
def entry(title,details,body=''):
 parts=[p(title),p(details,'SmallCV')]
 if body:parts.append(p(body))
 story.append(KeepTogether(parts));story.append(Spacer(1,5))
add('Sanjay Bhargav Dharavath','NameCV')
add('PhD Researcher | 3D &amp; 4D Computer Vision | University of Trento','BodyCV')
add('DISI - Multimedia and Human Understanding Group (MHUG) | Trento, Italy','SmallCV')
add('<link href="mailto:sanjay.dharavath@unitn.it" color="#245aca">sanjay.dharavath@unitn.it</link> | <link href="https://sanjay-810.github.io/" color="#245aca">sanjay-810.github.io</link> | <link href="https://github.com/sanjay-810" color="#245aca">GitHub</link> | <link href="https://scholar.google.com/citations?user=WxXIJagAAAAJ" color="#245aca">Google Scholar</link>','SmallCV')
section('Research profile')
add('Research in 3D and 4D computer vision, geometric scene understanding, neural rendering, and spatial intelligence. Interested in geometrically consistent and physically grounded representations of real-world environments.')
section('Education and research experience')
entry('<b>University of Trento, Italy</b> | PhD in Information Engineering and Computer Science','November 2026 - Present | DISI, MHUG | Advisor: Prof. Nicu Sebe','Geometric vision, dynamic scene understanding, neural rendering, and spatial intelligence.')
entry('<b>CVIT, IIIT Hyderabad, India</b> | Research Fellow','2024 - 2026 | Advisors: Prof. C. V. Jawahar and Dr. Zakaria Laskar','Multi-view reconstruction, novel view synthesis, and autonomous driving.')
entry('<b>Saab-NTU Joint Laboratory, Singapore</b> | Research Intern','Prior research experience','3D object detection, domain adaptation, and continual learning using LiDAR and camera sensors.')
entry('<b>IIT Kharagpur, India</b> | Integrated M.Sc. in Physics','2019 - 2024 | Micro-specialization in Artificial Intelligence','Thesis advisor: Prof. Pragya Shukla.')
section('Featured research')
entry('<b>MV2: Multi-View Multi-Vehicle Driving Dataset for Novel View Synthesis</b>','ECCV 2026 | First author','Benchmark for novel view synthesis and camera pose estimation across car, two-wheeler, and drone viewpoints. Original paper: 50 pose-verified scenes and 12,000 images. The updated public release adds metric poses, depth annotations, dynamic masks, and 300 benchmark tasks.')
add('<link href="https://mv2-dataset.github.io/" color="#245aca">Project</link> | <link href="https://huggingface.co/datasets/sanjay810/mv2-dataset" color="#245aca">Dataset</link> | <link href="https://github.com/sanjay-810/MV2dataset" color="#245aca">Evaluation toolkit</link>','SmallCV')
section('Award')
add('<b>ANRF CVMI Overall Best Paper Award (2025).</b> Shared with Supriyo Chakraborty, Nikhil Pandey, and Aurobinda Routray for physics-informed sparse seismic inversion.')
story.append(PageBreak())
section('Peer-reviewed publications')
for i,a in enumerate(json.loads((ROOT/'publications.json').read_text()),1):
 title=escape(a['title'].replace('²','2'))
 authors=', '.join('<b>'+escape(n)+'</b>' if n=='Sanjay Bhargav Dharavath' else escape(n) for n in a['authors'])
 link=a['links'].get('DOI',a['links'].get('Paper',next(iter(a['links'].values()))))
 parts=[p(f'<b>{i}. {title}</b>'),p(authors,'SmallCV'),p(f'{a["venue"]} {a["year"]}'+(' | First author' if a['authors'][0]=='Sanjay Bhargav Dharavath' else '')+f' | <link href="{escape(link)}" color="#245aca">Paper</link>','SmallCV')]
 if a.get('award'):parts.append(p(a['award'],'SmallCV'))
 story.append(KeepTogether(parts));story.append(Spacer(1,8))
section('Master’s thesis')
add('<b>Entanglement Dynamics in Monitored Quantum Circuits with Multi-Parametric Unitary Evolution</b>')
add('IIT Kharagpur, 2024 | Advisor: Prof. Pragya Shukla','SmallCV')
add('Topics: quantum information, entanglement dynamics, and monitored quantum circuits.','SmallCV')
section('Current research directions')
add('Multi-view depth consistency; rig-aware foundation models; multi-vehicle 4D reconstruction; physical scene understanding; active interaction selection.','SmallCV')
def footer(canvas,doc):
 canvas.saveState();canvas.setStrokeColor(colors.HexColor('#dce1e7'));canvas.line(44,40,A4[0]-44,40);canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#52616d'));canvas.drawString(44,27,'Sanjay Bhargav Dharavath | Updated 19 December 2026');canvas.drawRightString(A4[0]-44,27,str(doc.page));canvas.restoreState()
SimpleDocTemplate(str(OUT),pagesize=A4,rightMargin=44,leftMargin=44,topMargin=40,bottomMargin=54,title='Sanjay Bhargav Dharavath - Academic CV',author='Sanjay Bhargav Dharavath').build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT)
