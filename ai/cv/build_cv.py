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
LI='https://www.linkedin.com/in/safwan-kherallah'; GH='https://github.com/Safwan2025'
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

def foot(c,n,desc='CURRICULUM VITAE'):
 line(c,L,36,R);text(c,'SAFWAN KHER ALLAH  /  '+desc,L,22,7,'B',S);right(c,n,R,22,7,'B',S)
def qr(c,url,x,y,size):
 im=qrcode.make(url); b=io.BytesIO();im.save(b,format='PNG');b.seek(0);c.drawImage(ImageReader(b),x,y,size,size);c.linkURL(url,(x,y,x+size,y+size),relative=0)
def role(c,title,org,date,desc,y,slug):
 x=L+44; sz=34
 logo = D/'logos'/(slug+'.png')
 if logo.exists(): c.drawImage(str(logo),L,y-28,sz,sz,mask='auto')
 text(c,title,x,y,10.1,'B',N);right(c,date,R,y,7.8,'B',S);text(c,org,x,y-13,8.5,'B',T)
 bottom=p(c,desc,x,y-17,R-x,8.85,11.1);return min(bottom,y-29)-18

c=canvas.Canvas(str(D/'Safwan_Kher_Allah_CV.pdf'),pagesize=A4);c.setTitle('Safwan Kher Allah | Curriculum Vitae');c.setAuthor('Safwan Kher Allah')
header(c,'CURRICULUM VITAE')
text(c,'Safwan Kher Allah',L,H-76,32,'K',N)
text(c,'Software Engineer | Applied AI, Full-Stack, Cloud & Data',L,H-100,13,'B',N)
text(c,'Applied AI  /  Full-Stack Software  /  Cloud & Data Engineering',L,H-118,9.5,'L',S)
text(c,'Dortmund, Germany  •  German citizen  •  Open to international relocation',L,H-135,9,'L',S)
rect(c,L,H-194,WIDTH,44,P,7)
link(c,'Email','mailto:kherallah.safwan@gmail.com',L+10,H-166);text(c,'kherallah.safwan@gmail.com',L+10,H-182,9,'L',I)
text(c,'+49 173 3791239',L+205,H-166,9,'B',I);link(c,'LinkedIn',LI,L+205,H-182);link(c,'GitHub',GH,L+260,H-182)
link(c,'Interactive CV',CV,L+365,H-166);link(c,'Live AI portfolio',AI,L+365,H-182)
y=section(c,'01','PROFESSIONAL PROFILE',H-213)
y=p(c,'Full-stack software engineer since 2010, with enterprise delivery and client-site deployments in the Gulf and cloud, full-stack and data engineering program ownership in Germany. Builds applied AI applications with LLM integration, retrieval, evaluation and governance, alongside React/TypeScript, Python/FastAPI, AWS, Databricks and Kubernetes delivery.',L,y,size=9.8,leading=12.4)-22
y=section(c,'02','PROFESSIONAL EXPERIENCE',y)
y=role(c,'Cloud Data Engineering Expert','StartSteps | Berlin / Remote, Germany','Nov 2024 – Aug 2026','•&nbsp;Built and maintained the StartSteps website end to end as a full-stack project, from frontend and backend to deployment.<br/>•&nbsp;Owned the AWS and Databricks Cloud &amp; Data Engineering program (AWS re/Start and Databricks Data Engineering cohorts), designing hands-on labs across AWS, Python, SQL, Spark/PySpark and Databricks.<br/>•&nbsp;Delivered Full-Stack TypeScript and Java Backend programs associated with Axel Springer and Zalando, including Spring Boot microservice, JWT security and Docker/AWS deployment reference implementations.<br/>•&nbsp;Reviewed code, coached debugging and architecture decisions, and guided project work from implementation to presentation.<br/>•&nbsp;Contributed to student-facing AI assistants for coding-exercise guidance, debugging support and technical explanations.',y,'startsteps')
y=role(c,'Cloud, Full-Stack & Data Engineering Lead','DCI Digital Career Institute | Hamburg / Remote, Germany','Apr 2019 – Oct 2024','•&nbsp;Led project-based technical training across Java backend, full-stack web development (Python, TypeScript, React, Node.js), AWS cloud, SQL and data engineering.<br/>•&nbsp;Developed full-stack reference applications and project codebases (Java backend, web frontends, SQL) used across programs.<br/>•&nbsp;Mentored the implementation of APIs, databases, frontend applications, Linux/Git workflows, architecture and debugging, from requirements and system design through presentation.<br/>•&nbsp;Contributed to AI assistants supporting course delivery, access to learning materials and learner questions.',y,'dci')
y=role(c,'Systems Analyst Engineer – APIs & Integrations','LARSA IT LLC | Dubai, UAE','Jan 2018 – May 2019','•&nbsp;Translated client requirements into system and integration designs, API specifications and technical work packages for the development team.<br/>•&nbsp;Developed full-stack application features and integrations between business applications, backend services and relational databases across Linux and Android environments.<br/>•&nbsp;Deployed, configured and supported delivered solutions inside client environments, including projects for the Hamdan Award in Dubai.<br/>•&nbsp;Acted as the technical bridge between clients and engineers: clarified scope, diagnosed integration issues, and supported testing, release and production troubleshooting.',y,'larsa')
y=role(c,'Medical Software Product Specialist','Gulf Scientific Corporation | Dubai, UAE','Jun 2013 – Jan 2018','•&nbsp;Specialized in STARLIMS (Laboratory Information Management System): requirements, configuration and integration in client laboratory environments.<br/>•&nbsp;Developed and customized STARLIMS application features with Java, JavaScript and Oracle SQL, and supported deployment and production troubleshooting.<br/>•&nbsp;Ran user acceptance testing and coordinated issue resolution between customers, product teams and technical specialists.',y,'gsc')
print('p1 bottom',y);foot(c,'01 / 02');c.showPage()
header(c,'SAFWAN KHER ALLAH  /  TECHNICAL EVIDENCE','Applied AI & engineering portfolio')
link(c,'Interactive CV',CV,L,H-84);link(c,'Live speech studio',AI,L+105,H-84);link(c,'Source & technical README',SRC,L+226,H-84)
y=section(c,'02','PROFESSIONAL EXPERIENCE (CONTINUED)',H-111)
y=role(c,'Agile Software Developer','Hadid International Services | Damascus, Syria','Apr 2010 – May 2013','•&nbsp;Developed and maintained database-backed application features for an aviation-services company in an agile team.<br/>•&nbsp;Contributed to requirements analysis, implementation, testing and debugging.<br/>•&nbsp;Delivered iterative releases across the full development lifecycle.',y,'hadid')
y=section(c,'03','SELECTED PROJECTS',y-6)
TUTOR='https://tutor.masar-next.de'
rect(c,L,y-112,WIDTH,112,P,9)
text(c,'01  /  MASAR TUTOR',L+12,y-17,11,'K',N)
text(c,'Applied AI  •  Python / FastAPI  •  Next.js / TypeScript  •  PostgreSQL / pgvector',L+12,y-32,8.6,'B',T)
p(c,'Built an Arabic and English tutor with section-level citations, progressive hints and instructor review. Combined BM25 and vector search in an offline-capable system. In a 386-case regression suite, recall@5 reached 98.3% on 300 course questions and citation validity reached 96.3% on 297 answers.',L+12,y-39,WIDTH-102,9.5,12.7)
qr(c,TUTOR,R-86,y-92,72)
link(c,'tutor.masar-next.de',TUTOR,L+12,y-99)
link(c,'Evaluation results','https://masar-tutor-api.vercel.app/public/evaluation',L+125,y-99)
y-=132
projects=[('Arabic Speech Studio','Browser-based speech recognition with local Whisper Tiny inference, Arabic normalization and word error rate evaluation.','Live demo',AI),('Al-Ruqi | Arabic speech technology','Arabic-first digital learning platform; ongoing work on recitation recognition using Zipformer, ONNX and quantization. Private source; public product only.','Public product','https://alruqi-quran.org/'),('AI Product Insights','FastAPI reference service separating deterministic metrics from schema-validated AI narratives, mock mode and fallback logic. Synthetic data.','Repository','https://github.com/Safwan2025/ai-product-insights'),('Arabic Resource Explorer & QUL Data Starter','Accessible resource discovery, TypeScript metadata validation, provenance and stable indexing.','Developer portfolio','https://safwan2025.github.io/developer-advocate-portfolio/'),('MASAR NEXT | AI-enabled learning initiative','Next.js / TypeScript learning-platform initiative integrating AI-assisted readiness and learning experiences; private source.',None,None),('Full-stack & data engineering reference projects','SaaS platform, embeddable SDK, event attribution engine and modern product engineering starter; public synthetic-data case studies.','Full-stack portfolio','https://safwan2025.github.io/full-stack-product-engineering-portfolio/')]
for title,desc,label,url in projects:
 text(c,title,L,y,10.6,'B',N);y=p(c,desc,L,y-5,size=9.4,leading=12.3)
 if label:link(c,label,url,L,y-11,8.6);y-=14
 y-=10

y=section(c,'04','TECHNICAL TOOLKIT & CREDENTIALS',y)
col=(WIDTH-20)/2
p(c,'<b>Software:</b> Python, Java, C++, TypeScript, React, Node.js, FastAPI, REST APIs<br/><b>AI / data:</b> AI agents, ASR integration, ONNX, quantization, SQL, Spark / PySpark, Databricks<br/><b>Cloud / delivery:</b> AWS, Docker, GitHub Actions, testing, PostgreSQL, MongoDB',L,y,col,9.1,12.5)
y2=p(c,'<b>BSc Information Technology Engineering</b><br/>Software Engineering & Information Systems, Damascus University (2015)<br/><b>AWS Certified Solutions Architect – Associate</b> (2025–2028)<br/><b>AWS re/Start Accredited Instructor</b> (2022)<br/><b>Languages:</b> Arabic native; English advanced; German B1',L+col+20,y,col,9.1,12.5)
print('p2 bottom',y2);foot(c,'02 / 02');c.save()
