from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
import qrcode, io
from pathlib import Path
D=Path(__file__).resolve().parent; W,H=A4
for n,f in [('L','Regular'),('B','Bold'),('K','Black')]: pdfmetrics.registerFont(TTFont(n,f'/usr/share/fonts/truetype/lato/Lato-{f}.ttf'))
N='#102536'; T='#087D78'; S='#526675'; I='#213543'; M='#D8E5E5'; P='#F0F6F5'; WHITE='#FFFFFF'
CV='https://safwan2025.github.io/full-stack-product-engineering-portfolio/ai/cv/'
AI='https://safwan2025.github.io/full-stack-product-engineering-portfolio/ai/'
SRC='https://github.com/Safwan2025/full-stack-product-engineering-portfolio/tree/main/ai'
LI='https://www.linkedin.com/in/safwan-kherallah-24031987'; GH='https://github.com/Safwan2025'
L=40; R=W-40; WIDTH=R-L

def text(c,t,x,y,size=10,font='L',color=I): c.setFont(font,size);c.setFillColor(HexColor(color));c.drawString(x,y,t)
def right(c,t,x,y,size=10,font='L',color=I):c.setFont(font,size);c.setFillColor(HexColor(color));c.drawRightString(x,y,t)
def p(c,t,x,y,w=WIDTH,size=10,leading=13,color=I,font='L'):
 s=ParagraphStyle('p',fontName=font,fontSize=size,leading=leading,textColor=HexColor(color));q=Paragraph(t,s);_,h=q.wrap(w,1000);q.drawOn(c,x,y-h);return y-h

def link(c,label,url,x,y,size=9,color=T):
 text(c,label,x,y,size,'B',color);c.linkURL(url,(x,y-3,x+pdfmetrics.stringWidth(label,'B',size),y+size),relative=0)
def rect(c,x,y,w,h,fill,rad=0):
 c.setFillColor(HexColor(fill));(c.roundRect(x,y,w,h,rad,fill=1,stroke=0) if rad else c.rect(x,y,w,h,fill=1,stroke=0))
def line(c,x,y,x2):c.setStrokeColor(HexColor(M));c.setLineWidth(.7);c.line(x,y,x2,y)
def header(c,kicker,subtitle=None):
 rect(c,0,H-8,W,8,T);text(c,kicker,L,H-35,8,'B',T)
 if subtitle:text(c,subtitle,L,H-64,23,'K',N)
def section(c,n,label,y):
 text(c,n,L,y,9,'B',T);text(c,label,L+25,y,11,'K',N);line(c,L,y-8,R);return y-20

def foot(c,n,desc='QCRI APPLICATION'):
 line(c,L,36,R);text(c,'SAFWAN KHER ALLAH  /  '+desc,L,22,7,'B',S);right(c,n,R,22,7,'B',S)
def qr(c,url,x,y,size):
 im=qrcode.make(url); b=io.BytesIO();im.save(b,format='PNG');b.seek(0);c.drawImage(ImageReader(b),x,y,size,size);c.linkURL(url,(x,y,x+size,y+size),relative=0)
def role(c,title,org,date,desc,y,slug):
 x=L+44; sz=34
 logo = D/'logos'/(slug+'.png')
 if logo.exists(): c.drawImage(str(logo),L,y-28,sz,sz,mask='auto')
 text(c,title,x,y,10.1,'B',N);right(c,date,R,y,7.8,'B',S);text(c,org,x,y-13,8.5,'B',T)
 bottom=p(c,desc,x,y-17,R-x,8.85,11.1);return min(bottom,y-29)-14

c=canvas.Canvas(str(D/'Safwan_Kher_Allah_QCRI_CV_2026.pdf'),pagesize=A4);c.setTitle('Safwan Kher Allah | QCRI Software Engineering CV');c.setAuthor('Safwan Kher Allah')
header(c,'ENGINEERING TRACK  /  QATAR COMPUTING RESEARCH INSTITUTE')
text(c,'Safwan Kher Allah',L,H-76,32,'K',N)
text(c,'Software Engineer | Applied AI & Research Engineering',L,H-100,13,'B',N)
text(c,'Arabic Language Technology  /  Cloud & Data  /  Software Systems',L,H-118,9.5,'L',S)
text(c,'Dortmund, Germany  •  German citizen  •  Open to relocation to Doha',L,H-135,9,'L',S)
rect(c,L,H-194,WIDTH,44,P,7)
link(c,'Email','mailto:kherallah.safwan@gmail.com',L+10,H-166);text(c,'kherallah.safwan@gmail.com',L+10,H-182,9,'L',I)
text(c,'+49 173 3791239',L+205,H-166,9,'B',I);link(c,'LinkedIn',LI,L+205,H-182);link(c,'GitHub',GH,L+260,H-182)
link(c,'Interactive CV',CV,L+365,H-166);link(c,'Live AI portfolio',AI,L+365,H-182)
y=section(c,'01','PROFESSIONAL PROFILE',H-213)
y=p(c,'Software engineer with enterprise delivery experience in the Gulf and technical education and program ownership in Germany. Combines software architecture, application development, cloud and data engineering with applied Arabic speech recognition, transcript evaluation and reliable AI integration. Native Arabic and advanced professional English.',L,y,size=9.8,leading=12.4)-9
# spotlight
rect(c,L,y-63,WIDTH,63,N,9);text(c,'FEATURED TECHNICAL EVIDENCE',L+13,y-15,7.6,'B','#70E1CE');text(c,'Arabic Speech Studio',L+13,y-31,13,'K',WHITE);p(c,'Live browser ASR, local Whisper ONNX, waveform / FFT and WER / CER evaluation.',L+13,y-37,WIDTH-92,9.1,11,WHITE);qr(c,AI,R-61,y-57,51);y-=87
y=section(c,'02','PROFESSIONAL EXPERIENCE',y)
y=role(c,'Technical Instructor & Cloud / Data Program Owner','StartSteps | Berlin / Remote, Germany','Nov 2024 – Aug 2026','Delivered Full-Stack TypeScript and Java Backend programs associated with Axel Springer and Zalando; guided application development and debugging. Owned the AWS and Databricks Cloud & Data Engineering program, designing hands-on labs and mentoring. Contributed to AI-related technical tasks alongside cloud and data engineering activities.',y,'startsteps')
y=role(c,'Cloud, Full-Stack & Data Engineering Lead','DCI Digital Career Institute gGmbH | Germany','Apr 2019 – Oct 2024','Combined technical education with hands-on Python, TypeScript, React, Node.js, AWS and SQL work. Mentored learners and supported architecture, code quality and troubleshooting; contributed to AI-related technical tasks alongside software, cloud and data engineering work.',y,'dci')
y=role(c,'Engineering Lead & Solutions Architect','LARSA IT LLC | Dubai, UAE','Jan 2018 – May 2019','Led delivery of applications, APIs, integrations and database-backed products, translating business requirements into technical architecture. Coordinated implementation, testing, release readiness and production operations. After formal employment ended, continued to contribute to real LARSA products on request, including engineering tasks on its current enterprise AI agents. These are occasional, non-contractual contributions rather than ongoing employment.',y,'larsa')
y=role(c,'Medical Software Product Specialist','Gulf Scientific Corporation | Dubai, UAE','Jun 2013 – Jan 2018','Responsible for STARLIMS (Laboratory Information Management System) software, including requirements, configuration, integration and user acceptance testing. Supported Java, JavaScript and Oracle-based implementation, deployment and production troubleshooting.',y,'gsc')
y=role(c,'Agile Software Developer','HADID International Services | Damascus, Syria','Apr 2010 – May 2013','Developed and tested application functionality for an aviation-services company in agile teams, contributing to iterative software delivery. Also contributed to AI-related technical tasks through continued professional contact after employment.',y,'hadid')
rect(c,L,y-52,WIDTH,52,P,7);text(c,'OCCASIONAL POST-EMPLOYMENT CONTRIBUTIONS',L+10,y-12,7.7,'B',T);p(c,'Maintained professional relationships with former employers and occasionally contributed to specific technical or product tasks on request. These limited contributions, including AI-related assignments where applicable, do not constitute ongoing employment or a standing contract.',L+10,y-16,WIDTH-20,8.6,10.8,S);y-=57
print('p1 bottom',y);foot(c,'01 / 02');c.showPage()
header(c,'SAFWAN KHER ALLAH  /  TECHNICAL EVIDENCE','Applied AI & engineering portfolio')
link(c,'Interactive CV',CV,L,H-84);link(c,'Live speech studio',AI,L+105,H-84);link(c,'Source & technical README',SRC,L+226,H-84)
y=section(c,'03','SELECTED PROJECTS',H-111)
rect(c,L,y-112,WIDTH,112,P,9);text(c,'01  /  ARABIC SPEECH STUDIO',L+12,y-17,11,'K',N);text(c,'Interactive prototype  •  Pretrained recognition engines',L+12,y-32,8.6,'B',T)
p(c,'Live browser speech recognition with real microphone waveform and frequency spectrum. Separate local Whisper Tiny ONNX/WASM path with audio preview, inference timing and RTF. Visual word alignment, Arabic normalization, WER/CER and JSON export. 14 evaluation unit tests passed; not an ASR accuracy benchmark.',L+12,y-39,WIDTH-24,9.5,12.7)
link(c,'Live demo',AI,L+12,y-99);link(c,'Code & walkthrough',SRC,L+91,y-99);y-=132
projects=[('Al-Ruqi | Arabic speech technology','Arabic-first digital learning platform; ongoing work on recitation recognition using Zipformer, ONNX and quantization. Private source; public product only.','Public product','https://alruqi-quran.org/'),('AI Product Insights','FastAPI reference service separating deterministic metrics from schema-validated AI narratives, mock mode and fallback logic. Synthetic data.','Repository','https://github.com/Safwan2025/ai-product-insights'),('Arabic Resource Explorer & QUL Data Starter','Accessible resource discovery, TypeScript metadata validation, provenance and stable indexing.','Developer portfolio','https://safwan2025.github.io/developer-advocate-portfolio/'),('MASAR NEXT | AI-enabled learning initiative','Next.js / TypeScript learning-platform initiative integrating AI-assisted readiness and learning experiences; private source.',None,None),('Full-stack & data engineering reference projects','SaaS platform, embeddable SDK, event attribution engine and modern product engineering starter; public synthetic-data case studies.','Full-stack portfolio','https://safwan2025.github.io/full-stack-product-engineering-portfolio/')]
for title,desc,label,url in projects:
 text(c,title,L,y,10.6,'B',N);y=p(c,desc,L,y-5,size=9.4,leading=12.3)
 if label:link(c,label,url,L,y-11,8.6);y-=14
 y-=13

y=section(c,'04','TECHNICAL TOOLKIT & CREDENTIALS',y)
col=(WIDTH-20)/2
p(c,'<b>Software:</b> Python, Java, C++, TypeScript, React, Node.js, FastAPI, REST APIs<br/><b>AI / data:</b> ASR integration, ONNX, quantization, SQL, Spark / PySpark, Databricks<br/><b>Cloud / delivery:</b> AWS, Docker, GitHub Actions, testing, PostgreSQL, MongoDB',L,y,col,9.1,12.5)
y2=p(c,'<b>BSc Information Technology Engineering</b><br/>Software Engineering & Information Systems, Damascus University (2015)<br/><b>AWS Certified Solutions Architect – Associate</b> (2025–2028)<br/><b>AWS re/Start Accredited Instructor</b> (2022)<br/><b>Languages:</b> Arabic native; English advanced; German B1',L+col+20,y,col,9.1,12.5)
print('p2 bottom',y2);foot(c,'02 / 02');c.save()
