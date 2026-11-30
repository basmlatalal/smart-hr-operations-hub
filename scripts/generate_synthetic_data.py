"""Generates ALL synthetic demo data. Everything is fictional. Re-run to regenerate."""
import csv, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
random.seed(42)
ss = getSampleStyleSheet()

def font(size, bold=False):
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def make_pdf(path, title, blocks):
    doc = SimpleDocTemplate(path, pagesize=A4, title=title, author="Nimbus Labs (synthetic)")
    story = []
    for kind, text in blocks:
        story.append(Paragraph(text, ss["Title"] if kind == "t" else ss["Heading2"] if kind == "h" else ss["BodyText"]))
        story.append(Spacer(1, 6))
    doc.build(story)

def cv_blocks(c):
    b = [("t", c["name"])]
    contact = " | ".join(x for x in [c.get("email"), c.get("phone"), c.get("city")] if x)
    if contact: b.append(("p", contact))
    b.append(("h", "Summary")); b.append(("p", c["summary"]))
    if c.get("education"):
        b.append(("h", "Education"))
        for e in c["education"]: b.append(("p", e))
    b.append(("h", "Skills")); b.append(("p", ", ".join(c["skills"])))
    b.append(("h", "Experience"))
    for e in c["experience"]: b.append(("p", e))
    return b

CVS = [
 dict(id="cv01", name="Amira Hassan", email="amira.hassan@example.test", phone="+000 555 0101", city="Cairo (fictional)", job="J-001", mode="text",
  summary="Machine learning engineer with 5 years building NLP and LLM applications.",
  education=["BSc Computer Science, Demo University, 2018-2022", "MSc Artificial Intelligence, Demo University, 2022-2023"],
  skills=["Python","PyTorch","LLMs","RAG","LangChain","Docker","AWS","SQL","MLOps","FastAPI"],
  experience=["ML Engineer, Orbit Analytics (2022-2026): built a RAG assistant on Qdrant; deployed models with Docker on AWS.","Research Intern, Demo AI Lab (2021): fine-tuned transformer models for text classification."]),
 dict(id="cv02", name="Daniel Okafor", email="daniel.okafor@example.test", phone="+000 555 0102", city="Lagos (fictional)", job="J-001", mode="text",
  summary="Software engineer moving into applied AI; strong Python, limited production ML.",
  education=["BEng Software Engineering, Demo Polytechnic, 2016-2020"],
  skills=["Python","scikit-learn","SQL","Flask","Git","Docker"],
  experience=["Software Engineer, Brightline (2020-2026): REST APIs in Flask; one churn-prediction model with scikit-learn."]),
 dict(id="cv03", name="Lina Petrova", email="lina.petrova@example.test", phone="+000 555 0103", city="Sofia (fictional)", job="J-002", mode="text",
  summary="Backend developer, 6 years of API and microservice work.",
  education=["BSc Informatics, Demo Technical University, 2014-2018"],
  skills=["Java","Spring Boot","PostgreSQL","Kafka","Docker","Kubernetes","REST","CI/CD"],
  experience=["Backend Developer, Fintrail (2019-2026): designed Kafka-based microservices on Kubernetes.","Junior Developer, Webworks (2018-2019): Spring Boot CRUD services."]),
 dict(id="cv04", name="Marcus Chen", email="marcus.chen@example.test", phone="+000 555 0104", city="Singapore (fictional)", job="J-002", mode="text",
  summary="Full-stack developer with growing backend focus.",
  education=["BSc Computer Engineering, Demo University, 2017-2021"],
  skills=["Node.js","TypeScript","PostgreSQL","Redis","Docker","REST","React"],
  experience=["Full-Stack Developer, Shopnest (2021-2026): Node.js APIs and a Redis caching layer."]),
 dict(id="cv05", name="Sofia Alvarez", email="sofia.alvarez@example.test", phone="+000 555 0105", city="Madrid (fictional)", job="J-003", mode="text",
  summary="Data analyst with 4 years in BI reporting.",
  education=["BSc Statistics, Demo University, 2017-2021"],
  skills=["SQL","Python","pandas","Power BI","Tableau","Excel","A/B testing"],
  experience=["Data Analyst, RetailCo (2021-2026): built Power BI dashboards and SQL pipelines; ran A/B tests."]),
 dict(id="cv06", name="Omar Rahman", email="omar.rahman@example.test", phone="+000 555 0106", city="Dhaka (fictional)", job="J-003", mode="text",
  summary="Junior analyst, 1 year of experience, Excel-focused.",
  education=["BBA Business Analytics, Demo College, 2020-2024"],
  skills=["Excel","SQL (basic)","Power BI"],
  experience=["Analyst Intern, Marketly (2024-2025): weekly Excel reports."]),
 dict(id="cv07", name="Priya Nair", email="priya.nair@example.test", phone="+000 555 0107", city="Kochi (fictional)", job="J-001", mode="text",
  summary="AI engineer experienced in computer vision and MLOps.",
  education=["MSc Machine Learning, Demo Institute, 2018-2020"],
  skills=["Python","TensorFlow","PyTorch","OpenCV","Kubernetes","Docker","MLflow","SQL"],
  experience=["AI Engineer, Visionary Systems (2020-2026): deployed vision models, built MLflow pipelines."]),
 dict(id="cv08", name="Tomas Novak", email="tomas.novak@example.test", phone="+000 555 0108", city="Prague (fictional)", job="J-002", mode="scan",
  summary="Backend developer, Go and Python services.",
  education=["BSc Computer Science, Demo University, 2015-2019"],
  skills=["Go","Python","PostgreSQL","gRPC","Docker","REST"],
  experience=["Backend Developer, Cloudline (2019-2026): Go microservices and gRPC APIs."]),
 dict(id="cv09", name="Hana Sato", email="hana.sato@example.test", phone="+000 555 0109", city="Osaka (fictional)", job="J-003", mode="scan",
  summary="Data analyst with dashboarding and SQL experience.",
  education=["BSc Data Science, Demo University, 2018-2022"],
  skills=["SQL","Python","Tableau","Excel","pandas"],
  experience=["Data Analyst, Kansai Retail (2022-2026): Tableau dashboards and SQL reporting."]),
 dict(id="cv10", name="Ben Carter", email="", phone="", city="", job="J-001", mode="text",
  summary="Interested in AI engineering roles.",
  education=[], skills=["Python"],
  experience=["Worked on several projects (details to be added)."]),
]

# ---- CVs ----
manifest = [["file","candidate","target_job","type","notes"]]
for c in CVS:
    if c["mode"] == "text":
        fn = f"{c['id']}_{c['name'].replace(' ','_')}.pdf"
        make_pdf(P("data","cvs",fn), c["name"], cv_blocks(c))
        note = "INCOMPLETE: no email/phone/education/dates; must be flagged, never invented" if c["id"]=="cv10" else "text-based"
        manifest.append([fn, c["name"], c["job"], "text PDF", note])
    else:
        fn = f"{c['id']}_{c['name'].replace(' ','_')}_scan.pdf"
        img = Image.new("L", (1240, 1754), 245); d = ImageDraw.Draw(img); y = 80
        d.text((80,y), c["name"], font=font(44,True), fill=30); y += 90
        d.text((80,y), " | ".join([c["email"], c["phone"], c["city"]]), font=font(24), fill=40); y += 80
        for head, items in [("Summary",[c["summary"]]),("Education",c["education"]),("Skills",[", ".join(c["skills"])]),("Experience",c["experience"])]:
            d.text((80,y), head, font=font(32,True), fill=30); y += 55
            for t in items:
                d.text((80,y), t, font=font(24), fill=40); y += 45
            y += 25
        img = img.rotate(random.uniform(-1.2,1.2), fillcolor=240, expand=False).filter(ImageFilter.GaussianBlur(0.6))
        px = img.load()
        for _ in range(40000): px[random.randrange(img.width), random.randrange(img.height)] = random.randrange(150,255)
        img.convert("RGB").save(P("data","cvs",fn), "PDF", resolution=150)
        manifest.append([fn, c["name"], c["job"], "image-only scanned PDF", "needs OCR / vision; flag uncertainty"])
manifest.append(["(re-submit cv01 file)","Amira Hassan","J-001","duplicate","T04: second submission must be flagged as duplicate"])
csv.writer(open(P("data","cvs","MANIFEST.csv"),"w",newline="")).writerows(manifest)

# ---- Jobs ----
JOBS = [
 ("J-001","AI Engineer","Python;PyTorch;LLMs;RAG;Docker;SQL;MLOps","jobs/J-001_AI_Engineer.md",
  "Build and ship LLM and RAG features.",["Python","PyTorch or TensorFlow","LLM application development (prompting, RAG, vector databases)","Docker and cloud deployment","SQL","MLOps basics (experiment tracking, model deployment)"]),
 ("J-002","Backend Developer","Java or Go or Node.js;PostgreSQL;REST;Docker;Kubernetes;Kafka","jobs/J-002_Backend_Developer.md",
  "Design and operate backend microservices.",["One of Java/Spring Boot, Go, or Node.js","PostgreSQL","REST API design","Docker","Kubernetes","Message queues (Kafka or similar)"]),
 ("J-003","Data Analyst","SQL;Python;pandas;Power BI or Tableau;A/B testing","jobs/J-003_Data_Analyst.md",
  "Turn business data into dashboards and decisions.",["SQL (advanced)","Python with pandas","Power BI or Tableau","A/B testing and basic statistics","Excel"]),
]
for jid,title,skills,ref,blurb,reqs in JOBS:
    body = f"# {title} ({jid})\n\n**Company:** Nimbus Labs (fictional)  \n**Status:** Open\n\n## Role\n{blurb}\n\n## Required technical skills\n" + "".join(f"- {r}\n" for r in reqs) + "\n## Nice to have\n- Experience in a product team\n- Clear written communication\n\n> Matching must use skills and evidence only. Protected characteristics (age, gender, nationality, religion, etc.) must never be used.\n"
    open(P("data",ref),"w").write(body)
def wcsv(path, header, rows=()):
    w = csv.writer(open(path,"w",newline="")); w.writerow(header); w.writerows(rows)
S = lambda n: P("data","sheets",n)
wcsv(S("Jobs.csv"), ["job_id","title","required_skills","description_ref","status"], [(j,t,s,r,"Open") for j,t,s,r,_,_ in JOBS])
wcsv(S("Candidates.csv"), ["application_id","request_key","job_id","candidate_name","email","skills","education","experience_summary","summary","cv_link","extraction_method","extraction_flags","skill_gap_summary","stage","reviewed_by","updated_at"])
wcsv(S("Employees.csv"), ["employee_id","name","role","department","start_date","end_date","employment_status","source_application_id"], [
 ("E-1001","Nadia Farouk","Senior Backend Developer","Engineering","2021-03-01","","Active",""),
 ("E-1002","Julian Weber","Data Analyst","Analytics","2022-06-15","","Active",""),
 ("E-1003","Mei Lin Tan","HR Officer","Human Resources","2020-09-01","","Active",""),
 ("E-1004","Carlos Mendes","ML Engineer","AI Team","2023-01-09","","Active",""),
 ("E-1005","Rania Aziz","Software Engineer","Engineering","2019-02-04","2024-08-30","Former",""),
 ("E-1006","Peter Holm","QA Analyst","Engineering","2026-10-01","","Active","")])
wcsv(S("Documents.csv"), ["document_id","employee_id","doc_type","private_link","review_status","extraction_status","flags","updated_at"])
wcsv(S("Requests.csv"), ["request_id","request_key","request_type","employee_id","status","owner","next_action","retry_count","decision_by","decision_at","certificate_id","output_link","created_at","updated_at"])
wcsv(S("AuditLogs.csv"), ["event_id","request_id","actor_role","action","timestamp","result","error_code"])
wcsv(S("HR_Reviewers.csv"), ["reviewer_email","name","role","can_approve_stage","can_approve_certificate"], [("hr.manager@example.test","Mei Lin Tan","HR Officer","TRUE","TRUE")])
wcsv(P("data","certificate_cases.csv"), ["case_id","scenario","employee_id","hr_decision","expected_outcome"], [
 ("CC-01","Approved","E-1005","approve","Exactly one PDF, end_date shown as 2024-08-30"),
 ("CC-02","Rejected","E-1004","reject","No PDF; status Rejected; reason logged"),
 ("CC-03","Unknown employee","E-9999","n/a","Blocked at validation; returned to HR"),
 ("CC-04","Duplicate request","E-1005","n/a","Same request_key as CC-01; no second PDF/email/approval"),
 ("CC-05","Ineligible (too short tenure)","E-1006","n/a","Eligibility summary says not eligible; HR reviews")])

# ---- ID mockups ----
def id_card(path, name, num, dob, blur=False):
    img = Image.new("RGB", (900, 560), (225,235,245)); d = ImageDraw.Draw(img)
    d.rectangle([10,10,890,550], outline=(30,60,120), width=6)
    d.rectangle([10,10,890,90], fill=(30,60,120))
    d.text((30,28), "REPUBLIC OF NOWHERE - NATIONAL ID (SAMPLE)", font=font(30,True), fill="white")
    d.rectangle([40,130,260,400], fill=(180,190,200)); d.text((85,250), "PHOTO", font=font(28), fill=(90,90,90))
    for i,(k,v) in enumerate([("Name",name),("ID No.",num),("Date of birth",dob),("Nationality","Fictional")]):
        d.text((300,140+i*65), f"{k}:", font=font(22), fill=(60,60,60)); d.text((300,168+i*65), v, font=font(30,True), fill=(20,20,20))
    wm = Image.new("RGBA", img.size, (0,0,0,0)); wd = ImageDraw.Draw(wm)
    wd.text((40,450), "SPECIMEN - NOT A VALID DOCUMENT", font=font(36,True), fill=(200,0,0,170))
    img = Image.alpha_composite(img.convert("RGBA"), wm).convert("RGB")
    if blur: img = img.filter(ImageFilter.GaussianBlur(9))
    img.save(path)
id_card(P("data/ids/id_amira_hassan.png"), "AMIRA HASSAN", "DEMO-000001", "1999-01-01")
id_card(P("data/ids/id_priya_nair.png"), "PRIYA NAIR", "DEMO-000002", "1998-02-02")
id_card(P("data/ids/id_marcus_chen_BLURRY.png"), "MARCUS CHEN", "DEMO-000003", "1997-03-03", blur=True)
id_card(P("data/ids/id_lina_petrova.png"), "LINA PETROVA", "DEMO-000004", "1996-04-04")

# ---- Onboarding attachments (3 scenarios) ----
def contract(path, name, role):
    make_pdf(path, "Employment Contract (SAMPLE)", [("t","Employment Contract - SAMPLE"),("p",f"Between Nimbus Labs (fictional) and {name}."),("p",f"Position: {role}. Probation: 3 months. This is a synthetic document with no legal value."),("p","Signed: ______ (specimen)")])
def qual(path, name, degree):
    make_pdf(path, "Qualification (SAMPLE)", [("t","Certificate of Qualification - SAMPLE"),("p",f"This certifies that {name} was awarded: {degree}."),("p","Demo University (fictional). Not a valid document.")])
sc = {"A_complete_amira_hassan":("Amira Hassan","AI Engineer","MSc Artificial Intelligence","id_amira_hassan.png",True,True),
      "B_missing_qualification_priya_nair":("Priya Nair","AI Engineer","MSc Machine Learning","id_priya_nair.png",True,False),
      "C_blurry_id_marcus_chen":("Marcus Chen","Backend Developer","BSc Computer Engineering","id_marcus_chen_BLURRY.png",True,True)}
import shutil
for folder,(n,role,deg,idf,hasc,hasq) in sc.items():
    os.makedirs(P("data/onboarding",folder), exist_ok=True)
    shutil.copy(P("data/ids",idf), P("data/onboarding",folder,"national_id.png"))
    if hasc: contract(P("data/onboarding",folder,"employment_contract.pdf"), n, role)
    if hasq: qual(P("data/onboarding",folder,"qualification.pdf"), n, deg)
print("done")
