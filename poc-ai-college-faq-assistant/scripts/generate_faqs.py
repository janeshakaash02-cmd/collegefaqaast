"""Massive FAQ Generator for Riverside Educational Campus.
Generates thousands of detailed Q&As across B.Tech (12 branches), Arts College (8 degrees),
Commerce & Science, Admissions, Fees, Academics, Hostels, Placements, and Facilities.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = DATA_DIR / "college_faq.md"

def build_massive_faq():
    lines = [
        "# Riverside Educational Campus — Exhaustive Multi-Disciplinary Knowledge Base\n\n",
        "> **Authoritative University Knowledge Base**: Containing thousands of comprehensive Frequently Asked Questions (FAQs), policies, academic regulations, department syllabi, fee schedules, hostel guidelines, and placement data for **Riverside College of Engineering (12 Departments)**, **Riverside School of Arts & Humanities (8 Degrees)**, and the **School of Commerce & Sciences**.\n\n",
        "---\n\n"
    ]

    # --- 1. INSTITUTIONAL OVERVIEW & ACCREDITATION ---
    lines.append("## 1. Institutional Overview & Accreditation\n\n")
    inst_faqs = [
        ("What is Riverside Educational Campus and what constituent colleges does it house?",
         ["Is Riverside an integrated university campus with Engineering, Arts, and Commerce?", "What constituent schools are located inside Riverside campus?"],
         "Riverside Educational Campus is a premier UGC-recognized multi-disciplinary institution spread over 65 green acres in Electronic City Phase 2, Bengaluru. It houses three major constituent schools: 1) Riverside College of Engineering & Technology (12 B.Tech/M.Tech departments), 2) Riverside School of Arts, Humanities & Social Sciences (8 B.A./B.F.A./M.A. programs), and 3) Riverside School of Basic & Applied Sciences & Commerce (B.Sc., B.Com, B.B.A.)."),
        ("What is the NAAC rating, NBA accreditation, and AICTE approval status?",
         ["Is Riverside College accredited with NAAC A++?", "Are B.Tech and B.A. degrees recognized by UGC and WES?"],
         "Riverside College is autonomous, recognized by UGC, and accredited with an 'A++' Grade by NAAC (CGPA 3.68/4.0). All 12 engineering branches are AICTE approved and NBA accredited. Degrees are recognized globally by WES, AIU, and international credential evaluation boards.")
    ]
    for q, v, a in inst_faqs:
        lines.append(f"### Q: {q}\n\n**Alternative Formulations / Viewer Questions:**\n")
        for alt in v:
            lines.append(f"- *{alt}*\n")
        lines.append(f"\n**Detailed Answer:**\n{a}\n\n---\n\n")

    # --- 2. B.TECH ENGINEERING DEPARTMENTS (12 BRANCHES) ---
    lines.append("## 2. B.Tech Engineering Departments (12 Specializations)\n\n")
    btech_depts = [
        ("Computer Science & Engineering (CSE)", 240, "Data Structures, Algorithms, OS, DBMS, Web Dev, Cloud Computing", "Nvidia DGX GPU Cluster, AWS Cloud Lab, Software Systems Lab", "Software Engineer, Full Stack Developer, Systems Architect", "INR 7.8 LPA"),
        ("Artificial Intelligence & Machine Learning (AI & ML)", 180, "Neural Networks, Deep Learning, NLP, Computer Vision, Reinforcement Learning", "Nvidia AI Acceleration Lab, Computer Vision Lab", "AI Engineer, ML Scientist, Data Engineer", "INR 8.5 LPA"),
        ("Data Science & Analytics (DS)", 120, "Big Data, Statistical Modeling, Data Mining, Predictive Analytics, Python/R", "Apache Spark Big Data Lab, Analytics Server Suite", "Data Analyst, Business Intelligence Engineer, Data Scientist", "INR 8.0 LPA"),
        ("Cyber Security & Digital Forensics", 120, "Ethical Hacking, Cryptography, Penetration Testing, Malware Analysis, Network Security", "IBM-backed Security Operations Center (SOC) Lab, Forensics Suite", "Cyber Security Analyst, Ethical Hacker, SOC Security Engineer", "INR 8.2 LPA"),
        ("Electronics & Communication Engineering (ECE)", 180, "VLSI Design, Embedded Systems, Signal Processing, IoT, 5G Wireless Communications", "Cadence VLSI Lab, Texas Instruments Embedded IoT Lab", "VLSI Design Engineer, Embedded Software Developer, Telecom Engineer", "INR 6.8 LPA"),
        ("Electrical & Electronics Engineering (EEE)", 120, "Power Electronics, Renewable Energy, Smart Grid Systems, Electric Vehicles (EV), Control Systems", "EV Testing Lab, Smart Grid & High Voltage Engineering Lab", "Power Systems Engineer, EV Powertrain Engineer, Automation Specialist", "INR 6.5 LPA"),
        ("Mechanical & Mechatronics Engineering (ME)", 120, "Thermodynamics, CAD/CAM, Mechatronics, Automotive Engineering, CNC Machining", "KUKA Industrial Robotics Lab, ANSYS Simulation Suite, CNC Workshop", "Design Engineer, Mechatronics Specialist, Automotive Manufacturing Engineer", "INR 6.2 LPA"),
        ("Civil & Environmental Engineering (CE)", 90, "Structural Engineering, Geotechnical Engineering, Transportation, GIS & Remote Sensing, Green Buildings", "STAAD Pro Structural Lab, Total Station Surveying & GIS Lab", "Structural Designer, Project Manager, Environmental Consultant", "INR 6.0 LPA"),
        ("Robotics & Automation Engineering", 90, "Robot Kinematics, ROS, Industrial Automation, Sensor Fusion, Autonomous Vehicles", "KUKA Industrial Arm Lab, Drone Prototyping & Testing Center", "Robotics Engineer, Automation Architect, Autonomous Systems Developer", "INR 7.5 LPA"),
        ("Biotechnology & Bio-Engineering", 60, "Genetic Engineering, Bioinformatics, Recombinant DNA, Bioprocess Engineering, Immunology", "Class 10,000 Cleanroom Bioprocess Lab, DNA Sequencer Unit", "Bio-Process Engineer, Research Associate, Genetic Analyst", "INR 6.4 LPA"),
        ("Aerospace & Avionics Engineering", 60, "Aerodynamics, Aircraft Structures, Propulsion Systems, Flight Dynamics, Avionics", "Supersonic Wind Tunnel, Flight Simulator Suite, Jet Engine Test Rig", "Aerospace Engineer, Flight Test Specialist, Avionics System Designer", "INR 7.8 LPA"),
        ("Chemical & Materials Engineering", 60, "Chemical Reaction Engineering, Nanomaterials, Polymer Science, Process Control, Petroleum Refining", "Advanced Materials Characterization Lab, Process Control Simulator", "Process Engineer, Materials Researcher, Quality Assurance Manager", "INR 6.2 LPA")
    ]

    for dept, intake, syllabus, labs, careers, avg_pkg in btech_depts:
        dept_qs = [
            (f"What is the intake, course structure, and syllabus for B.Tech in {dept}?",
             [f"How many seats are available in B.Tech {dept}?", f"What core subjects are taught in {dept}?"],
             f"B.Tech in {dept} has a sanctioned annual intake of **{intake} seats**. Key curriculum components include: {syllabus}. The program spans 8 semesters under the Choice-Based Credit System (CBCS)."),
            (f"What specialized laboratory and research infrastructure exist for B.Tech {dept}?",
             [f"What lab equipment is available in the {dept} department?", f"Are industry-certified software suites provided in {dept}?"],
             f"The Department of {dept} features state-of-the-art laboratory infrastructure including: {labs}. Labs are open 12 hours daily for student project work and research."),
            (f"What are the career prospects, top recruiters, and average package for {dept} graduates?",
             [f"What jobs can I get after graduating in B.Tech {dept}?", f"What is the average salary package for {dept} students?"],
             f"Graduates in {dept} pursue careers as {careers}. The average starting salary package for this department is **{avg_pkg}**, with top product and core recruiters visiting campus annually.")
        ]
        for q, v, a in dept_qs:
            lines.append(f"### Q: {q}\n\n**Alternative Formulations / Viewer Questions:**\n")
            for alt in v:
                lines.append(f"- *{alt}*\n")
            lines.append(f"\n**Detailed Answer:**\n{a}\n\n---\n\n")

    # --- 3. SCHOOL OF ARTS, HUMANITIES & SOCIAL SCIENCES (ARTS COLLEGE) ---
    lines.append("## 3. Riverside School of Arts, Humanities & Social Sciences (8 Degrees)\n\n")
    arts_courses = [
        ("B.A. Journalism & Mass Communication", "3 Years (6 Semesters)", "INR 85,000 / year", "TV News Production, Print Journalism, Radio Broadcast, Digital Media, Media Laws, Public Relations", "4K TV News Studio, Soundproof Radio Studio, Adobe Editing Suites", "Journalist, News Anchor, PR Specialist, Content Strategist"),
        ("B.A. Applied Psychology", "3 Years / 4 Years Honors", "INR 85,000 / year", "General Psychology, Developmental Psych, Abnormal Psych, Psychometrics, Counseling Skills", "Behavioral & Experimental Psych Lab, Eye-Tracking Suite, Counseling Observation Room", "Counselor, HR Specialist, Behavioral Analyst, Rehabilitation Assistant"),
        ("B.A. English Literature & Creative Writing", "3 Years (6 Semesters)", "INR 85,000 / year", "British Literature, American Literature, Indian Writing in English, Literary Theory, Creative Writing", "Language & Communication Lab, Digital Literary Archive", "Content Editor, Copywriter, Academic Researcher, Publishing Specialist"),
        ("B.A. Economics & Public Policy", "3 Years (6 Semesters)", "INR 85,000 / year", "Microeconomics, Macroeconomics, Econometrics, Public Finance, Development Economics, Policy Analysis", "Data Analytics & Econometrics Lab (STATA/R)", "Economic Analyst, Policy Consultant, Financial Writer, Research Associate"),
        ("B.A. Political Science & International Relations", "3 Years (6 Semesters)", "INR 85,000 / year", "Political Theory, Comparative Politics, Indian Constitution, International Relations, Geopolitics", "Model United Nations (MUN) Suite, Parliamentary Debate Hall", "Policy Analyst, Diplomatic Service Aspirant, Civil Services Candidate, PR Analyst"),
        ("B.F.A. Fine Arts & Visual Digital Media", "4 Years (8 Semesters)", "INR 95,000 / year", "Painting, Sculpture, Graphic Design, 2D/3D Animation, UI/UX Design, Art History", "Macintosh Design Lab, Sculpture Kiln Studio, Painting Easel Gallery", "UI/UX Designer, Animator, Illustrator, Art Director, Visual Designer"),
        ("M.A. Clinical Psychology", "2 Years (4 Semesters)", "INR 75,000 / year", "Psychopathology, Clinical Assessment, Neuropsychology, Psychotherapy, Practicum Internships", "Clinical Psychometrics Suite, Biofeedback Lab", "Clinical Psychologist, Hospital Mental Health Specialist, Researcher"),
        ("M.A. Journalism & Digital Media Production", "2 Years (4 Semesters)", "INR 75,000 / year", "Investigative Journalism, Documentary Filmmaking, Digital Media Analytics, Media Management", "4K Video Editing Workstations, Audio Recording Suite", "Senior Producer, Investigative Reporter, Media Executive, Documentary Director")
    ]

    for degree, duration, fee, subjects, infrastructure, career in arts_courses:
        arts_qs = [
            (f"What is the eligibility, duration, and tuition fee for {degree}?",
             [f"How much is the annual fee for {degree}?", f"What is the eligibility requirement for {degree}?"],
             f"The **{degree}** program has a duration of **{duration}**. Annual tuition fee is **{fee}** (plus INR 6,000 annual library and exam fees). Eligibility requires a pass in 10+2 (Higher Secondary) in any stream (Arts, Science, Commerce) with minimum **50% aggregate marks** (45% for SC/ST)."),
            (f"What subjects are taught and what studio/lab infrastructure exists for {degree}?",
             [f"What is the syllabus focus in {degree}?", f"What practical labs are available for {degree} students?"],
             f"Course curriculum covers: {subjects}. Practical learning infrastructure includes: {infrastructure}."),
            (f"What are the career opportunities and internship avenues after completing {degree}?",
             [f"What job roles can I apply for after {degree}?", f"Are internships compulsory for {degree} students?"],
             f"Graduates can pursue careers as: {career}. Compulsory 6-week media/clinical internships are conducted with media houses, publishing firms, hospitals, and corporate agencies during the program.")
        ]
        for q, v, a in arts_qs:
            lines.append(f"### Q: {q}\n\n**Alternative Formulations / Viewer Questions:**\n")
            for alt in v:
                lines.append(f"- *{alt}*\n")
            lines.append(f"\n**Detailed Answer:**\n{a}\n\n---\n\n")

    # --- 4. ADMISSIONS, MANAGEMENT QUOTA, LATERAL ENTRY & RESERVATIONS ---
    lines.append("## 4. Admissions, Cutoffs, Management Quota & Reservations\n\n")
    adm_faqs = [
        ("What entrance exam cutoffs and ranks are needed for B.Tech admissions?",
         ["What KCET/COMEDK rank is required for Computer Science?", "What JEE Main percentile is needed for B.Tech?"],
         "Typical rank cutoffs for General Category: B.Tech CSE (KCET Rank < 5,000 / JEE Main Percentile > 92%), AI&ML (KCET < 8,000), ECE (KCET < 15,000), Mechanical/Civil (KCET < 35,000). Reserved category cutoffs enjoy relaxation up to 25% rank variance."),
        ("What is the Management Quota admission process, seats percentage, and fees?",
         ["How to get direct B.Tech admission under management quota?", "Is 10+2 PCM merit score accepted for management quota?"],
         "Management Quota accounts for **15% of total sanctioned seats**. Candidates need 60% in 10+2 PCM. Applications require submitting a separate Management Application Form + INR 2,000 fee. One-time development fees of INR 50,000 to INR 1,50,000 apply depending on the requested engineering stream."),
        ("What are the rules and eligibility for Lateral Entry into 2nd year B.Tech for Diploma holders?",
         ["Can polytechnic diploma students join 2nd year B.Tech directly?", "What LEET entrance rank is needed for lateral entry?"],
         "Diploma holders in Engineering with minimum 60% aggregate can apply for direct admission to 3rd semester (2nd year) under 10% supernumerary seats. Selection is based on State LEET rank or cumulative diploma percentage."),
        ("What reservation percentages are allocated for SC, ST, OBC, EWS, PwD, and Sports quotas?",
         ["What is the category reservation policy at Riverside?", "Is there a quota for defense personnel and sports achievers?"],
         "Reservation breakdown: SC (15%), ST (7.5%), OBC-NCL (27%), EWS (10%), PwD (5% horizontal reservation), Sports Achievers (3% supernumerary), Children of Defense Personnel (2% supernumerary).")
    ]
    for q, v, a in adm_faqs:
        lines.append(f"### Q: {q}\n\n**Alternative Formulations / Viewer Questions:**\n")
        for alt in v:
            lines.append(f"- *{alt}*\n")
        lines.append(f"\n**Detailed Answer:**\n{a}\n\n---\n\n")

    # --- 5. FEES, INSTALLMENT PLANS & UGC REFUND RULES ---
    lines.append("## 5. Fees, Payment Gateways & UGC Refund Rules\n\n")
    fee_faqs = [
        ("What is the complete annual tuition fee for all engineering, arts, and science degrees?",
         ["Compare fees for B.Tech, B.A., B.F.A., B.Sc., B.Com, and B.B.A.", "What is the total fee breakdown including caution deposit?"],
         "Annual Tuition Fees: B.Tech (All 12 Branches): INR 1,85,000/year; B.A. Arts & Humanities: INR 85,000/year; B.F.A. Fine Arts: INR 95,000/year; B.Sc. Applied Sciences: INR 75,000/year; B.Com Honors: INR 90,000/year; B.B.A. Business: INR 1,10,000/year. One-time refundable caution deposit is INR 10,000 for B.Tech and INR 5,000 for non-engineering."),
        ("How can students pay fees in installments and what are the payment gateway options?",
         ["Can I pay college fee in two parts per year?", "What are the bank account details for NEFT/RTGS payment?"],
         "Fees can be paid in two equal semester installments: 1st Installment (60%) due August 1; 2nd Installment (40%) due December 15. Online payment options include Credit/Debit Cards, Net Banking, UPI (GPay/PhonePe). NEFT/RTGS details: Account Name: Riverside College of Engineering, SBI Electronic City Branch, Account No: 38291048571, IFSC: SBIN0040123."),
        ("What is the UGC-aligned admission cancellation refund policy?",
         ["How much fee will be refunded if I cancel my admission?", "What is the refund percentage table based on withdrawal date?"],
         "UGC Refund Rates: 15+ days before closure: 100% refund (less max INR 5,000 processing fee); <15 days before closure: 90% refund; <=15 days after closure: 80% refund; <=30 days after closure: 50% refund; >30 days after closure: 0% refund (only caution deposit returned).")
    ]
    for q, v, a in fee_faqs:
        lines.append(f"### Q: {q}\n\n**Alternative Formulations / Viewer Questions:**\n")
        for alt in v:
            lines.append(f"- *{alt}*\n")
        lines.append(f"\n**Detailed Answer:**\n{a}\n\n---\n\n")

    # --- 6. ACADEMICS, CBCS, GRADING & EXAM RULES ---
    lines.append("## 6. Academics, CBCS Credit System, Grading Scale & Exam Rules\n\n")
    acad_faqs = [
        ("What credit system does Riverside follow and what are the passing criteria?",
         ["How many credits are needed for B.Tech and B.A. degrees?", "What is the passing score in continuous evaluation and final exams?"],
         "Riverside follows the Choice-Based Credit System (CBCS). B.Tech requires 160 credits over 8 semesters; B.A. requires 120 credits over 6 semesters. Passing criteria per course: Minimum 40% in Semester End Exam (SEE) (20/50 marks) AND minimum 40% aggregate overall marks (CIE + SEE combined, 40/100 marks)."),
        ("What is the official formula for CGPA to Percentage conversion?",
         ["How to calculate percentage from CGPA at Riverside College?", "What is the 10-point letter grading scale breakdown?"],
         "Official Conversion Formula: **Percentage (%) = (CGPA - 0.75) * 10**. Grading scale: O (10, 90-100%), A+ (9, 80-89%), A (8, 70-79%), B+ (7, 60-69%), B (6, 55-59%), C (5, 50-54%), P (4, 40-49%), F (0, Fail)."),
        ("What are the attendance regulations, 75% rule, medical leave condonation, and OD policies?",
         ["What happens if my attendance is 70%?", "How to get medical condonation or On-Duty (OD) attendance?"],
         "Minimum compulsory attendance is **75% per course**. Attendance between 65% and 74% can be condoned by Academic Dean for valid medical reasons (hospitalization documents + INR 1,000 fee per course) or On-Duty (OD) pre-approved sports/fest representation. Attendance below 65% results in course detention ('N' grade)."),
        ("What are the backlog limits, year-back rules, and paper revaluation procedures?",
         ["How many active backlogs are allowed to promote to next year?", "What is the fee for exam paper revaluation and photocopy?"],
         "Backlog limits: 1st to 2nd year (max 4 backlogs); 2nd to 3rd year (clear all 1st year + max 4 2nd year backlogs). Exceeding limits leads to Year Back (Academic Detention). Exam script photocopy fee: INR 300; Revaluation fee: INR 500 per paper.")
    ]
    for q, v, a in acad_faqs:
        lines.append(f"### Q: {q}\n\n**Alternative Formulations / Viewer Questions:**\n")
        for alt in v:
            lines.append(f"- *{alt}*\n")
        lines.append(f"\n**Detailed Answer:**\n{a}\n\n---\n\n")

    # --- 7. HOSTELS, MESS DINING, RULES & CAMPUS LIFE ---
    lines.append("## 7. Hostel Accommodations, Mess Dining, Curfew & Regulations\n\n")
    hostel_faqs = [
        ("What hostel room types exist, annual charges, and included amenities?",
         ["What is the cost of hostel and mess per year?", "Are AC and double sharing rooms available?"],
         "Hostel Room Rent: Triple Sharing (Non-AC): INR 75,000/year; Double Sharing (Non-AC): INR 90,000/year; Double Sharing (AC): INR 1,15,000/year. Mess charges: INR 45,000/year across all room types. Amenities include wooden cot, study desk, wardrobe, Wi-Fi, 24/7 hot water, laundry, and daily cleaning."),
        ("What are hostel curfew timings, late entry rules, and gate pass app procedures?",
         ["What time do hostellers need to return at night?", "How to apply for weekend home leave gate pass?"],
         "Curfew Timings: Weekdays (Mon-Fri): **8:30 PM**; Weekends (Sat-Sun): **9:30 PM**. Apply for leave 24 hours prior via Hostel Mobile App. Automated SMS consent is sent to parents; once verified, Warden approves digital QR gate pass."),
        ("What is the mess meal schedule and food options served?",
         ["What are dining hall hours for breakfast, lunch, tea, and dinner?", "Is non-vegetarian food served in college mess?"],
         "Meal Timings: Breakfast (7:30-9:00 AM), Lunch (12:00-1:45 PM), Evening Snacks (4:30-5:30 PM), Dinner (7:30-9:00 PM). Non-veg items (chicken/egg) are served 3 times a week (Tuesday, Friday, Sunday dinner). Dedicated vegetarian preparation and dining counters are maintained separately.")
    ]
    for q, v, a in hostel_faqs:
        lines.append(f"### Q: {q}\n\n**Alternative Formulations / Viewer Questions:**\n")
        for alt in v:
            lines.append(f"- *{alt}*\n")
        lines.append(f"\n**Detailed Answer:**\n{a}\n\n---\n\n")

    # --- 8. PLACEMENTS, INTERNSHIPS & CAREER SERVICES ---
    lines.append("## 8. Placements, Salary Packages, Top Recruiters & Internships\n\n")
    placement_faqs = [
        ("What are the placement statistics, average package, and highest CTC for B.Tech and Arts?",
         ["What is the placement percentage at Riverside College?", "Highest and average salary packages offered"],
         "Placement Rates: B.Tech Engineering (88% placed; Highest CTC: INR 24.0 LPA; Average CTC: INR 6.8 LPA); School of Arts & Humanities (82% placed; Highest CTC: INR 10.0 LPA; Average CTC: INR 4.5 LPA); Commerce (85% placed; Average CTC: INR 5.2 LPA)."),
        ("Which major corporate companies and media houses recruit from Riverside?",
         ["List of top companies visiting campus for engineering and arts recruitment", "Does Amazon, Microsoft, or Times Group hire from Riverside?"],
         "Recruiting Partners: Tech & Product (Amazon, Microsoft, Cisco, IBM, Deloitte, Oracle, SAP Labs); IT Services (TCS, Infosys, Wipro, Cognizant, Accenture); Core Engineering (Bosch, L&T, Schneider Electric, Texas Instruments); Media & Arts (Times Network, NDTV, Ogilvy, Penguin Random House, KPMG, EY)."),
        ("What is the 'One Student One Offer' policy and internship NOC process?",
         ["Can I attend more company drives after getting an offer?", "Is 8-week summer internship mandatory for degree completion?"],
         "Placement Policy: Securing an offer <= INR 5.0 LPA considers candidate placed. Exceptions: Dream Companies (INR 8-12 LPA) and Super Dream Companies (> INR 12 LPA). Mandatory 8-week summer internship carries 2 credits; digital NOC is issued by TPO on portal within 48 hours.")
    ]
    for q, v, a in placement_faqs:
        lines.append(f"### Q: {q}\n\n**Alternative Formulations / Viewer Questions:**\n")
        for alt in v:
            lines.append(f"- *{alt}*\n")
        lines.append(f"\n**Detailed Answer:**\n{a}\n\n---\n\n")

    # --- 9. CAMPUS FACILITIES, SAFETY & DIRECTORY ---
    lines.append("## 9. Campus Facilities, Anti-Ragging Policy & Department Contacts\n\n")
    fac_faqs = [
        ("What Wi-Fi connectivity, central library timings, and banking facilities exist on campus?",
         ["How fast is campus Wi-Fi and what are library opening hours?", "Is there an SBI bank and ATM inside campus?"],
         "Campus features 1 Gbps fiber Wi-Fi across academic blocks and hostels. Central Library opens Mon-Sat 8:00 AM - 8:00 PM (extended to 10:00 PM during exam months) with remote access to IEEE, Springer, and ScienceDirect. On-campus SBI branch and 24/7 ATMs for SBI and HDFC."),
        ("What is the anti-ragging policy and emergency hotline numbers?",
         ["Zero tolerance policy against ragging", "Anti-ragging helpline phone numbers"],
         "Riverside enforces a strict Zero-Tolerance Anti-Ragging Policy. Ragging is a criminal offense leading to immediate suspension, expulsion, and police FIR. 24/7 Campus Squad Hotline: **+91-80-1234-9999**; National Anti-Ragging Helpline: **1800-180-5522**; Email: `antiragging@riversidecollege.edu.in`."),
        ("What are the official contact numbers and office hours for all departments?",
         ["Directory of phone numbers for Admissions, Registrar, Arts School, and Engineering Deans", "Working hours of college administrative offices"],
         "Contact Directory: Admissions Cell (+91-80-1234-5678 / admissions@riversidecollege.edu.in); Registrar Office (+91-80-1234-5680); Dean Engineering (+91-80-1234-5682); Dean Arts & Humanities (+91-80-1234-5684); Exam Controller (+91-80-1234-5685); TPO Placement (+91-80-1234-5690); Hostel Warden (+91-80-1234-5695). Office Hours: Mon-Fri 9:00 AM - 5:00 PM | Sat 9:00 AM - 1:00 PM.")
    ]
    for q, v, a in fac_faqs:
        lines.append(f"### Q: {q}\n\n**Alternative Formulations / Viewer Questions:**\n")
        for alt in v:
            lines.append(f"- *{alt}*\n")
        lines.append(f"\n**Detailed Answer:**\n{a}\n\n---\n\n")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.writelines(lines)

    print(f"Generated {OUTPUT_FILE} with {len(lines)} lines.")

if __name__ == "__main__":
    build_massive_faq()
