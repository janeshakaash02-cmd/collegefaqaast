"""Comprehensive FAQ Generator & Vector Ingestor for Riverside Educational Campus.
Fills data/college_faq.md with exhaustive common and specific questions, and re-indexes ChromaDB.
"""

from pathlib import Path
import shutil
from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = DATA_DIR / "college_faq.md"
CHROMA_DIR = BASE_DIR / "chroma_db"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

FAQ_DATA = [
    # --- COMMON VISITOR & PROSPECTIVE STUDENT QUESTIONS ---
    {
        "category": "1. Campus Size, Infrastructure, Location & Basic Overview",
        "faqs": [
            {
                "q": "How big is the college campus? What is the campus area size?",
                "vars": ["how big is the college", "what is the size of the campus in acres", "how large is Riverside college", "campus area and total land size"],
                "a": "Riverside Educational Campus is spread over a sprawling **65-acre green, eco-friendly campus** located in Electronic City Phase 2, Bengaluru. The campus features state-of-the-art academic blocks, 12 engineering department buildings, the School of Arts building, central library, sports complex, student hostels, and a central food court."
            },
            {
                "q": "Does the college have a canteen or food court? What food options are available?",
                "vars": ["does college have canteen", "is there a canteen on campus", "what food options exist in college food court", "canteen timings and food joints"],
                "a": "Yes! The campus houses a massive, air-conditioned **Central Food Court** open from **8:00 AM to 9:30 PM**. It features multiple popular food outlets including Nescafe Kiosk, Subway, Juice Junction, South Indian Tiffin counter, North Indian Thali counter, Chinese & Continental stalls, and a bakery."
            },
            {
                "q": "What are the general college working hours and class timings?",
                "vars": ["what is college timing", "what time do classes start and end", "college hours for engineering and arts", "daily timetable hours"],
                "a": "Regular academic class timings for B.Tech, B.A., B.Sc., and B.Com are from **9:00 AM to 4:30 PM**, Monday through Friday. Saturdays are reserved for student club activities, sports, remedial classes, and lab project work (9:00 AM to 1:00 PM)."
            },
            {
                "q": "Where is the college located and how can I reach the campus?",
                "vars": ["where is the college located", "how to reach Riverside college", "nearest metro station and railway station to college", "college address"],
                "a": "Address: **Riverside Educational Campus, NH-44, Electronic City Phase 2, Bengaluru, Karnataka 560100**.\n- **Nearest Metro Station**: Electronic City Metro Station (2 km, 5 mins by shuttle/auto).\n- **Nearest Railway Station**: Bengaluru City Junction (SBC) (22 km).\n- **Nearest Airport**: Kempegowda International Airport (BLR) (52 km)."
            },
            {
                "q": "Is the campus ragging-free? What safety measures exist for students?",
                "vars": ["is college safe for girls", "is there ragging in college", "anti-ragging policy and campus security", "cctv surveillance on campus"],
                "a": "Riverside College maintains a strict **Zero-Tolerance Anti-Ragging Policy**. The campus is 100% ragging-free, monitored by over 300 CCTV cameras 24/7, equipped with biometric entry gates, and patrolled by trained security personnel. 24/7 Anti-Ragging Squad Hotline: **+91-80-1234-9999**."
            }
        ]
    },

    # --- ACADEMIC DEPARTMENTS & COURSES ---
    {
        "category": "2. Engineering Departments (12 B.Tech Branches)",
        "faqs": [
            {
                "q": "What B.Tech engineering branches are offered at Riverside College?",
                "vars": ["which engineering branches are available", "list of B.Tech courses", "what branches can I study in B.Tech"],
                "a": "Riverside offers 12 B.Tech branches:\n1. Computer Science & Engineering (CSE)\n2. Artificial Intelligence & Machine Learning (AI & ML)\n3. Data Science & Analytics (DS)\n4. Cyber Security & Digital Forensics\n5. Electronics & Communication Engineering (ECE)\n6. Electrical & Electronics Engineering (EEE)\n7. Mechanical & Mechatronics Engineering (ME)\n8. Civil & Environmental Engineering (CE)\n9. Robotics & Automation Engineering\n10. Biotechnology & Bio-Engineering\n11. Aerospace & Avionics Engineering\n12. Chemical & Materials Engineering."
            },
            {
                "q": "What is the average placement package for Computer Science and IT branches?",
                "vars": ["average package for CSE", "highest package in Computer Science", "placement statistics for CSE and AI ML"],
                "a": "The overall placement rate for CSE, AI&ML, Data Science, and Cyber Security is **94%**. The highest salary package offered is **INR 24.0 LPA**, and the average salary package is **INR 7.8 LPA** to **INR 8.5 LPA**."
            }
        ]
    },

    # --- ARTS, HUMANITIES & SCIENCE DEGREES ---
    {
        "category": "3. School of Arts, Humanities, Commerce & Sciences",
        "faqs": [
            {
                "q": "What Arts and Humanities degrees are offered? (Journalism, Psychology, Literature, Fine Arts)",
                "vars": ["is there arts college in Riverside", "what Arts courses are offered", "B.A. journalism and psychology course details", "B.F.A. fine arts degree"],
                "a": "The Riverside School of Arts & Humanities offers:\n- **B.A. Journalism & Mass Communication** (Features 4K TV News Studio & Radio Station)\n- **B.A. Applied Psychology** (Features Behavioral & Counseling Labs)\n- **B.A. English Literature & Creative Writing**\n- **B.A. Economics & Public Policy**\n- **B.A. Political Science & International Relations**\n- **B.F.A. Fine Arts & Visual Digital Media** (Animation, Graphic Design & UI/UX)\n- **M.A. Clinical Psychology** & **M.A. Journalism**.\nAnnual tuition fees range between **INR 85,000 and INR 95,000 per year**."
            },
            {
                "q": "What Commerce and Science courses are available? (B.Com, B.B.A., B.Sc.)",
                "vars": ["can I study B.Com or B.B.A.", "B.Sc. computer science and biotech fees", "commerce courses"],
                "a": "Programs offered: **B.Com (Honors) in Finance / ACCA** (INR 90,000/year), **B.B.A. in Business Analytics / Digital Marketing** (INR 1,10,000/year), and **B.Sc. in Computer Science / Biotechnology / Psychology** (INR 75,000/year)."
            }
        ]
    },

    # --- ADMISSIONS, FEES & SCHOLARSHIPS ---
    {
        "category": "4. Admissions, Fee Structure, Installments & Scholarships",
        "faqs": [
            {
                "q": "What is the total fee for B.Tech engineering programs?",
                "vars": ["how much is B.Tech fee per year", "annual tuition fee for engineering", "what is the course fee for CSE"],
                "a": "The annual tuition fee for B.Tech (all 12 branches) is **INR 1,85,000 per year** (INR 92,500 per semester) plus INR 20,000 annual library, exam, and registration charges. A one-time refundable caution deposit of **INR 10,000** is paid in the 1st semester."
            },
            {
                "q": "Can I pay tuition fees in installments? What are the payment options?",
                "vars": ["can I pay fee in installments", "fee payment options and installment dates", "UPI netbanking fee payment"],
                "a": "Yes! Fees can be paid in **two equal semester installments**: 1st Installment (60%) due August 1; 2nd Installment (40%) due December 15. Accepted payment modes: UPI (GPay/PhonePe), Credit/Debit Card, Net Banking, NEFT/RTGS, and Demand Draft."
            },
            {
                "q": "What scholarships are available based on 12th marks or entrance rank?",
                "vars": ["scholarships for 12th toppers", "fee waiver for good marks", "merit scholarship criteria"],
                "a": "Merit Scholarships:\n- **100% Tuition Fee Waiver**: 12th aggregate >= 95% OR JEE Main Rank < 10,000.\n- **50% Tuition Fee Waiver**: 12th aggregate 90% - 94.9% OR JEE Main Rank 10,001 - 25,000.\n- **25% Tuition Fee Waiver**: 12th aggregate 85% - 89.9%.\n- **Sports Scholarship**: 50% fee concession for state/national level athletes."
            }
        ]
    },

    # --- HOSTELS, MESS DINING & CAMPUS FACILITIES ---
    {
        "category": "5. Hostel Accommodation, Mess Dining, Curfew & Facilities",
        "faqs": [
            {
                "q": "What are the hostel room types, annual fees, and mess charges?",
                "vars": ["what is hostel fee", "hostel rent and mess cost per year", "are AC rooms available in hostel"],
                "a": "Hostel Room Fees:\n- **Triple Sharing (Non-AC)**: INR 75,000 / year room rent + INR 45,000 mess charges.\n- **Double Sharing (Non-AC)**: INR 90,000 / year room rent + INR 45,000 mess charges.\n- **Double Sharing (AC)**: INR 1,15,000 / year room rent + INR 45,000 mess charges.\nTotal Hostel & Mess cost starts from **INR 1,20,000 per year**."
            },
            {
                "q": "What are the hostel curfew timings and gate pass rules?",
                "vars": ["what time hostel closes", "hostel curfew time", "how to get leave pass for home"],
                "a": "Curfew Timings: **8:30 PM** on weekdays (Mon-Fri) and **9:30 PM** on weekends (Sat-Sun). Leave passes are requested via the Hostel App with automated parent SMS verification."
            },
            {
                "q": "Is Wi-Fi, Gym, Swimming Pool, and Medical Center available on campus?",
                "vars": ["is wifi available", "is there a gym and swimming pool", "medical center and doctor on campus"],
                "a": "Yes! The campus features:\n- **1 Gbps High-Speed Fiber Wi-Fi** across all buildings & hostels.\n- **Sports Complex**: Olympic-size Swimming Pool, Gym, Football/Cricket Field, Badminton courts.\n- **24/7 Health Center**: Resident doctor, nurses, free medications, and ambulance service."
            }
        ]
    },

    # --- EXAMS, CBCS & ACADEMIC RULES ---
    {
        "category": "6. Examinations, Grading Scale, CGPA Formula & Backlogs",
        "faqs": [
            {
                "q": "What is the formula to convert CGPA to Percentage at Riverside College?",
                "vars": ["formula for CGPA to percentage", "how to calculate percentage from CGPA", "CGPA percentage formula"],
                "a": "The official CGPA to Percentage conversion formula is:\n$$\\mathbf{Percentage\\ (\\%)\\ =\\ (CGPA\\ -\\ 0.75)\\ \\times\\ 10}$$\n*(Example: 8.5 CGPA = (8.5 - 0.75) * 10 = 77.5%).*"
            },
            {
                "q": "What is the minimum compulsory attendance required for exams?",
                "vars": ["what is minimum attendance required", "what if attendance is less than 75%", "attendance rules for exams"],
                "a": "Students must maintain a **minimum of 75% attendance** in each course. Attendance between 65% and 74% can be condoned by Academic Dean for medical reasons (with hospital documents + INR 1,000 fee). Attendance below 65% results in course detention."
            }
        ]
    }
]

def generate_and_ingest():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Riverside Educational Campus — Complete FAQ Knowledge Repository\n\n",
        "> Authoritative knowledge repository covering all campus infrastructure, size, canteens, departments, arts college, fees, hostels, exams, placements, and guidelines.\n\n",
        "---\n\n"
    ]

    for cat in FAQ_DATA:
        lines.append(f"## {cat['category']}\n\n")
        for item in cat["faqs"]:
            lines.append(f"### Q: {item['q']}\n\n**Alternative Formulations / Viewer Questions:**\n")
            for v in item["vars"]:
                lines.append(f"- *{v}*\n")
            lines.append(f"\n**Detailed Answer:**\n{item['a']}\n\n---\n\n")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.writelines(lines)
    print(f"1. Wrote {OUTPUT_FILE}")

    print("2. Re-ingesting document into ChromaDB vector store...")
    loader = DirectoryLoader(str(DATA_DIR), glob="**/*.md", loader_cls=TextLoader, loader_kwargs={"encoding": "utf-8"})
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    if CHROMA_DIR.exists():
        shutil.rmtree(CHROMA_DIR)

    vector_store = Chroma.from_documents(documents=chunks, embedding=embeddings, persist_directory=str(CHROMA_DIR))
    print(f"3. Successfully indexed {len(chunks)} vector chunks into ChromaDB at {CHROMA_DIR}")

if __name__ == "__main__":
    generate_and_ingest()
