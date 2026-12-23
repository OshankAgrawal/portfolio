from dataclasses import dataclass

github = "https://github.com/OshankAgrawal"
linkedin = "https://www.linkedin.com/in/oshankagrawal/"
email = "oshankagrawal@gmail.com"
coding_profiles = [
    ("Codolio", "oshankagrawal", "https://codolio.com/profile/oshankagrawal"),
    ("LeetCode", "oshankagrawal", "https://leetcode.com/u/oshankagrawal/"),
    ("GeeksforGeeks", "oshankahgtx", "https://www.geeksforgeeks.org/user/oshankahgtx/"),
    ("HackerRank", "oshankagrawal", "https://www.hackerrank.com/profile/oshankagrawal"),
    ("CodeStudio", "oshankagrawal", "https://www.naukri.com/code360/profile/oshankagrawal"),
]


@dataclass(frozen=True)
class Project:
    slug: str
    title: str
    category: str
    summary: str
    stack: list[str]
    problem: str
    work: str
    flow: list[str]
    result: str
    next_step: str
    repo: str = ""
    demo: str = ""
    status: str = "Prototype"
    review: bool = False


projects = [
    Project(
        "lexient",
        "LEXIENT",
        "Generative AI",
        "AI-powered second brain for summarizing and searching notes, PDFs, audio, and YouTube videos.",
        ["Python", "FastAPI", "MongoDB", "Whisper", "T5"],
        "A lecture, its slides and my notes often live in three different places. I wanted to search and study them together from one workspace.",
        "For my academic major project (Sep 2025 – May 2026), I built a Python pipeline to extract text, transcribe speech with Whisper, and create summaries, questions, and flashcards with T5. I connected the pipeline to modular FastAPI services and MongoDB. Presented the research paper “Lexient: A Sentient AI Brain For Lifelong Learners” at the NCACSIT-2025 National Conference.",
        ["Documents & audio", "Text & transcripts", "T5 summaries", "Keyword search"],
        "The search endpoint matches words in saved summaries. If a summary leaves out a term, searching for that term can miss the source.",
        "I’d compare keyword and semantic search on the same set of questions and review the missed passages.",
        github + "/Lexient-AI_Powered_Second_Brain",
    ),
    Project(
        "ai-real-eye",
        "AI REAL EYE",
        "Computer vision",
        "A convolutional neural network with a Streamlit interface for comparing real and AI-generated images.",
        ["Python", "TensorFlow", "CNN", "Streamlit"],
        "Generated images can look convincing. I wanted to explore which visual patterns a classifier could learn from real, Stable Diffusion, and Midjourney examples.",
        "For my academic minor project (Jan 2025 – May 2025), I trained a convolutional neural network in TensorFlow with image preprocessing and augmentation, then built a Streamlit interface for uploading and testing individual images.",
        ["Image", "Preprocessing", "CNN inference", "Prediction"],
        "The model misclassified 1,573 real images as generated on the recorded test set. A prediction alone can’t establish where an image came from.",
        "I’d hold out an entire generator during training and measure false positives on compressed photographs.",
        github + "/Real-vs-AI-Generated-Image-Detection-System",
        demo="https://real-vs-ai-generated-image-detection-system.streamlit.app/",
    ),
    Project(
        "machine-monitoring",
        "Machine Monitoring",
        "AI automation",
        "An n8n alert workflow that routes simulated sensor warnings to a human reviewer.",
        ["n8n", "LLMs", "JavaScript"],
        "Sending every unusual sensor reading straight to an inbox makes urgent messages harder to spot.",
        "I built an n8n workflow that groups recent simulated readings (temperature, pressure, and vibration trends), asks a language model to assess changes, then uses Code and Switch nodes to route normal, warning, and critical outcomes.",
        ["Simulated readings", "LLM analysis", "Condition check", "Review or notify"],
        "Normal readings stay quiet. A person reviews warnings before notification, while a critical classification triggers a direct email. All inputs are simulated.",
        "I’d replay identical sequences to check consistency and add a separate review path for malformed model responses.",
    ),
    Project(
        "vehicle-damage",
        "Vehicle Damage Detection",
        "Computer vision",
        "Finding and grouping potential damage across frames of a vehicle inspection video.",
        ["Python", "FastAPI", "YOLO", "OpenCV"],
        "One scratch can appear in many frames of an inspection video. Counting every detection separately can overstate the damage.",
        "I tested vehicle images from several angles. The video prototype uses a pretrained YOLO segmentation model and groups detections across frames, keeping the strongest prediction in each group.",
        ["Inspection video", "Sample frames", "Segment damage", "Group detections"],
        "Each finding includes a confidence score and a severity estimate based on the size of the detected region. Camera distance affects this estimate, so it needs human review.",
        "I’d test whether repeated views of the same scratch produce duplicate findings under different lighting.",
        github + "/AI-Car-Inspection",
        status="In progress",
    ),
    Project(
        "document-chatbot",
        "Document Chatbot (RAG)",
        "Generative AI",
        "A retrieval-augmented chatbot for asking natural-language questions over uploaded personal documents.",
        ["Python", "LangChain", "FAISS", "Gemini API", "Streamlit"],
        "Long documents are slow to scan manually, and pasting entire files into prompts doesn’t scale cleanly.",
        "I built a personal RAG application (Feb 2026) that extracts text, chunks documents, creates embeddings stored in FAISS, retrieves relevant passages via semantic search, and answers questions with Google Gemini through a Streamlit interface.",
        ["Upload PDF/text", "Chunk & embed", "FAISS retrieval", "Gemini answer"],
        "Answers stay grounded in retrieved document chunks rather than requiring the full file in context. Response quality still depends on chunk size and document clarity.",
        "I’d add page-level citations and test retrieval recall across multi-document queries.",
        github + "/Document-chatbot",
        status="Completed",
    ),
    Project(
        "ai-sql-agent",
        "AI SQL Query Agent",
        "Agentic AI",
        "A LangChain SQL agent that translates natural-language questions into schema-aware SQLite queries.",
        ["Python", "LangChain", "Groq API", "SQLite", "Pydantic", "LangSmith"],
        "Non-technical users often need answers from relational databases without writing SQL queries by hand.",
        "I built an AI SQL agent (Mar 2026) using LangChain and Groq API with schema-aware query generation, structured output parsing via Pydantic, SQLite execution, and LangSmith tracing for monitoring and debugging agent steps.",
        ["Natural question", "Schema lookup", "SQL generation", "Trace & answer"],
        "Structured parsing and LangSmith tracing make query errors easier to inspect. Production deployments still require read-only database roles and strict query guardrails.",
        "I’d add PostgreSQL read-only support and automated evaluation across ambiguous multi-table questions.",
        github + "/Text-to-SQL-Query",
        status="Completed",
    ),
    Project(
        "health-monitoring",
        "Health Monitoring & Analysis",
        "Data analysis",
        "Exploratory data analysis of patient health indicators including BMI, blood pressure, and glucose levels.",
        ["Python", "Pandas", "Matplotlib", "Seaborn", "Jupyter"],
        "Raw healthcare datasets contain missing values and skewed distributions that make spotting preventive trends difficult.",
        "I cleaned, transformed, and visualized patient health records in Python to analyze correlations and highlight anomalies across BMI, blood pressure, and glucose readings.",
        ["Raw records", "Clean & transform", "Visual EDA", "Summary report"],
        "Produced clear charts and summary statistics exploring preventive health patterns. Intended strictly as an educational analysis, not medical diagnosis.",
        "I’d add interactive filtering and compare anomaly thresholds across age cohorts.",
        github + "/Data-Analysis-Project/blob/main/Health_Monitoring_%26_Analysis.ipynb",
        status="Completed",
    ),
    Project(
        "netflix-dashboard",
        "Netflix Content Dashboard",
        "Data visualization",
        "An interactive Tableau dashboard exploring Netflix titles across genres, countries, ratings, and release years.",
        ["Tableau", "MS Excel", "Data Visualization"],
        "Comparing catalog trends across thousands of titles is difficult inside raw spreadsheet rows.",
        "I built KPI metrics, dynamic filters, and visual reports in Tableau to uncover distribution trends across genres, release years, content ratings, and countries.",
        ["Catalog CSV", "Excel prep", "KPI & filters", "Tableau dashboard"],
        "Enables interactive exploration of how content types and genres evolved over time.",
        "I’d add a refresh pipeline and compare regional catalog growth normalized by year.",
        demo="https://public.tableau.com/app/profile/oshank.agrawal/viz/NetflixDashboard_17361073844590/Dashboard1",
        status="Completed",
    ),
    Project(
        "attendance-system",
        "Attendance Management System",
        "Computer vision",
        "AI-powered biometric attendance system using face recognition, liveness detection, challenge verification, and Flask.",
        ["Python", "Flask", "Face Recognition", "Liveness Detection", "OpenCV"],
        "Manual attendance tracking is slow and easy to spoof, while basic face-only matchers can be fooled by static photos.",
        "I built a biometric attendance system combining face recognition with liveness detection and challenge verification, served through a Flask web application.",
        ["Camera feed", "Liveness check", "Face match", "Log attendance"],
        "Adds anti-spoofing challenge verification before recording an entry. Real-world lighting and camera quality still influence recognition consistency.",
        "I’d benchmark false-accept rates across varied lighting conditions and add encrypted template storage.",
        github + "/Attendance-Management-System",
        status="Completed",
    ),
    Project(
        "sms-spam-detection",
        "SMS Spam Detection",
        "NLP & ML",
        "End-to-end machine learning classifier for detecting spam messages with a real-time Streamlit web app.",
        ["Python", "scikit-learn", "TF-IDF", "NLP", "Streamlit"],
        "Unwanted promotional and phishing SMS messages clutter inboxes and pose security risks to users.",
        "Built during my Edunet Foundation internship (Dec 2024 – Jan 2025), I preprocessed text data, extracted TF-IDF features, trained explainable Naive Bayes and Logistic Regression classifiers, and deployed a Streamlit app for live testing.",
        ["SMS text", "TF-IDF features", "ML classifier", "Spam / ham"],
        "Delivered a working prototype exceeding 95% accuracy on the evaluation dataset while prioritizing explainable classical models.",
        "I’d evaluate drift on newer multilingual and code-mixed spam messages.",
        github + "/SMS-SPAM-Detection-Model",
        status="Completed",
    ),
    Project(
        "wanderlust",
        "Wanderlust",
        "Full-stack web",
        "Full-stack web application with authentication, cloud image uploads, MongoDB modeling, and modular EJS views.",
        ["Node.js", "Express", "MongoDB", "EJS", "Passport.js", "Cloudinary"],
        "Building a multi-user listing platform requires reliable auth sessions, schema validation, and persistent media storage.",
        "I developed a modular full-stack web app using Express, Mongoose/MongoDB, Passport.js authentication, Express sessions, Joi request validation, Cloudinary image storage, reusable EJS templates, and flash messages.",
        ["Client request", "Joi & Passport", "MongoDB / Cloudinary", "EJS response"],
        "Separates routing, validation, models, and views into a maintainable full-stack structure with cloud-backed media storage.",
        "I’d add automated integration tests and role-based moderation tooling.",
        github + "/Wanderlust",
        status="Completed",
    ),
    Project(
        "word-guessing-game",
        "4-Letter Word Guessing Game",
        "Interactive app",
        "A Streamlit-based 4-letter English word guessing game with hints, score tracking, and a dynamic guess grid.",
        ["Python", "Streamlit"],
        "I wanted a fun, lightweight Python project to practice state management and interactive UI updates.",
        "I built a 4-letter word guessing game in Streamlit featuring hint generation, score tracking, and a dynamic guess grid that updates each round.",
        ["Start round", "Submit guess", "Check letters", "Score & hints"],
        "Runs cleanly in the browser as a stateful Streamlit mini-app demonstrating interactive Python UI patterns.",
        "I’d add difficulty tiers and a shareable end-of-game summary.",
        github + "/4-Letter-Word-Guessing-Game",
        status="Completed",
    ),
    Project(
        "simon-says-game",
        "Simon Says Game",
        "Interactive web",
        "A browser-based Simon Says memory game built with HTML, CSS, and JavaScript with high-score tracking.",
        ["HTML", "CSS", "JavaScript"],
        "Classic pattern-memory games are a great way to sharpen DOM manipulation, event sequencing, and game state logic.",
        "I implemented the four-pad Simon Says game in vanilla HTML, CSS, and JavaScript with sequence generation, visual feedback, and high-score tracking.",
        ["Generate pattern", "Play sequence", "Verify input", "Track high score"],
        "Runs directly in any browser with zero dependencies or build steps.",
        "I’d add optional audio tones and touch-first animations for mobile players.",
        github + "/simon-says-game",
        status="Completed",
    ),
    Project(
        "astra",
        "ASTRA",
        "Computer vision",
        "YOLOv8 image segmentation and visual shot-pattern scoring analysis.",
        ["Python", "YOLOv8", "CVAT"],
        "Small details in a target photograph are hard to separate from the surrounding scoring regions under varying lighting.",
        "I annotated training images in CVAT, fine-tuned a YOLOv8 segmentation model, and wrote analysis code to compute spatial patterns including mean point of impact, group dispersion, and shooter bias.",
        ["Image", "Segmentation", "Geometry", "Summary"],
        "The analysis combines region masks with spatial measurements. Detailed evaluation images are excluded pending disclosure review.",
        "I’d evaluate performance separately across lighting and image quality conditions.",
        review=True,
    ),
    Project(
        "bill-extraction",
        "Bill Extraction",
        "AI automation",
        "Turning invoice scans into structured records using OCR, Groq Llama 3.3, and validation checks.",
        ["OCR.Space", "n8n", "Groq", "Llama 3.3", "Google Sheets"],
        "Copying invoice details by hand takes time and can introduce transcription errors.",
        "I worked on connecting Google Drive, OCR.Space, and Llama 3.3 via Groq inside an n8n workflow with validation checks before routing records to Google Sheets.",
        ["Document", "OCR", "Field extraction", "Validation"],
        "The workflow produces structured fields for a spreadsheet. A legible scan still needs validation because OCR can confuse similar digits.",
        "I’d measure errors by field and route ambiguous values to a reviewer.",
        review=True,
    ),
]

learning_resources = [
    (
        "Python Tutorial",
        "Tutorial series",
        "Structured Python learning notes, examples, and beginner-to-intermediate code tutorials.",
        github + "/Python-Tutorial",
    ),
    (
        "LangGraph Practice",
        "Daily build-in-public",
        "Hands-on implementations of Sequential, Parallel, Conditional, Iterative workflows, HITL, Subgraphs, and Multi-Agent AI.",
        github + "/LangGraph",
    ),
    (
        "DSA & LeetCode Solutions",
        "Problem solving",
        "Curated solutions across arrays, trees, graphs, and dynamic programming from daily practice (plus Java DSA notes).",
        github + "/LeetCode-Questions",
    ),
    (
        "Machine Learning Lab",
        "Algorithms from scratch",
        "Implementations of Find-S, Candidate Elimination, regression, classification, clustering, and deep learning examples.",
        github + "/Machine-Learning",
    ),
    (
        "Java Programming Practice",
        "Language fundamentals",
        "Core Java exercises and practice programs uploaded during my programming journey.",
        github + "/Learning-JAVA-Programming",
    ),
    (
        "Operating System Algorithms",
        "CS fundamentals",
        "Implementations of classic operating system scheduling and resource-management algorithms.",
        github + "/Operaing-System-Algorithms",
    ),
]

image_test = {
    "training": 24404,
    "validation": 10400,
    "correct": 2947 + 3027,
    "total": 9200,
    "revision": "ddc81d10",
}

sections = {
    "about": (
        "About me",
        "I’m Oshank Agrawal, an AI and Data Science graduate working as a Junior ML Engineer in Indore, India.",
        [
            (
                "From models to applications",
                "I enjoy taking AI systems from data annotation and model training through usable Python APIs. In LEXIENT that meant transcribing audio with Whisper, summarizing with T5, and serving search over FastAPI and MongoDB.",
            ),
            (
                "Where I’m headed",
                "I’m building toward AI Backend Engineering — designing reliable Python services, relational databases, RAG pipelines, and human-in-the-loop agentic workflows that behave predictably on real inputs.",
            ),
        ],
    ),
    "experience": (
        "Experience",
        "My path from text classification and NLP to computer vision, RAG, and AI backend engineering.",
        [
            (
                "Jr. Machine Learning Engineer",
                "Robotronix Engineering Tech Pvt. Ltd., Indore · October 2026 – Present",
                "Working across computer vision and LLM applications — from CVAT dataset annotation and YOLOv8 segmentation fine-tuning to integrating models with FastAPI services and building spatial analysis modules.",
            ),
            (
                "Agentic AI Intern",
                "Robotronix Engineering Tech Pvt. Ltd., Indore · June – September 2026",
                "Built tool-using agent workflows and explored multi-step orchestration with LangGraph and structured routing.",
            ),
            (
                "GenAI Intern",
                "Robotronix Engineering Tech Pvt. Ltd., Indore · May – June 2026",
                "Worked with large language models, embeddings, and retrieval-augmented generation workflows.",
            ),
            (
                "AI & Machine Learning Intern",
                "Robotronix Engineering Tech Pvt. Ltd., Indore · January – April 2026",
                "Built Python applications including a Document Chatbot (RAG), Text-to-SQL Query System, Cron Job Automation, Python Package Deployment on PyPI, and Large File Handling Systems.",
            ),
            (
                "Machine Learning Intern",
                "Edunet Foundation · December 2024 – January 2025",
                "Delivered an SMS Spam Detection prototype exceeding 95% accuracy using TF-IDF feature extraction, Naive Bayes, and Logistic Regression. Focused on explainability, data cleaning, and evaluation with Pandas, NumPy, and scikit-learn.",
            ),
        ],
    ),
    "skills": (
        "Technical skills",
        "Tools and technologies I’ve used across internships, academic projects, and coursework.",
        [
            ("Programming languages", "Python · Java · SQL (MySQL)"),
            (
                "AI, ML & computer vision",
                "PyTorch · TensorFlow · YOLOv8 · OpenCV · CVAT · scikit-learn · NumPy · Pandas · NLTK · Image Segmentation · NLP",
            ),
            (
                "Generative AI & agents",
                "LangChain · LangGraph · LangSmith · RAG · FAISS · Embeddings · Hugging Face · Whisper · T5 · Groq API · Gemini API · n8n",
            ),
            (
                "Backend & databases",
                "FastAPI · Flask · Pydantic · REST APIs · PostgreSQL · MongoDB · SQLite",
            ),
            (
                "Core CS & data engineering",
                "Data Structures & Algorithms · OOP · DBMS · Operating Systems · Computer Networks · ETL Pipelines · Agile / Scrum",
            ),
            (
                "Tools & visualization",
                "Git & GitHub · Docker · Postman · Streamlit · Power BI · Tableau · MS Excel · Google Colab · VS Code",
            ),
        ],
    ),
    "education": (
        "Education",
        "My academic background in artificial intelligence and data science.",
        [
            (
                "B.Tech in Artificial Intelligence and Data Science",
                "Samrat Ashok Technological Institute, Vidisha (M.P.) · Affiliated to RGPV Bhopal",
                "November 2022 – June 2026 · CGPA 8.57",
            ),
            (
                "Class XII (Intermediate, PCM)",
                "Brij Sthali Academy, Mathura (U.P.) · 2021 · 89%",
            ),
            (
                "Class X (Secondary)",
                "Brij Sthali Academy, Mathura (U.P.) · 2019 · 89%",
            ),
        ],
    ),
    "achievements": (
        "Achievements",
        "Academic ranks, conference presentations, coding competitions, and problem-solving milestones.",
        [
            (
                "NCACSIT-2025 Research Paper",
                "Presented “Lexient: A Sentient AI Brain For Lifelong Learners” at the NCACSIT-2025 National Conference.",
                [
                    ("Research Paper", "https://drive.google.com/file/d/1K7Fqbl-Xim83YgrJk_ajBrHwjq6n0wJu/view?usp=drive_link"),
                    ("Conference Certificate", "https://drive.google.com/file/d/1awXXX3WdbGNzQ3UKeGQ26aUfY4nnAGLV/view?usp=drive_link"),
                ],
            ),
            (
                "1st Rank in Branch (2 Years)",
                "Secured 1st rank in the AI & Data Science branch during both first and second year at SATI Vidisha.",
                [
                    ("1st Year", "https://drive.google.com/file/d/1OgM8UcZO1qgjAzWzhqqY5H-_2jjGMHOu/view?usp=drive_link"),
                    ("2nd Year", "https://drive.google.com/file/d/1W27tNzAO_8v7fcsEYceV0UI1uXRJ5jec/view?usp=drive_link"),
                ],
            ),
            (
                "3rd Rank · Code Mantra",
                "Placed 3rd in the Code Mantra coding competition at Technovision in both 2024 and 2025.",
                [
                    ("2024", "https://drive.google.com/file/d/1byYnUaMy-qH-YHgAIHDMgX-mMvwM-ref/view?usp=drive_link"),
                    ("2025", "https://drive.google.com/file/d/1x7HEs-KyP7V7iMwPEL2aqJymxd6ndYfR/view?usp=drive_link"),
                ],
            ),
            (
                "600+ DSA Problems Solved",
                "Solved 600+ Data Structures and Algorithms problems across LeetCode, GeeksforGeeks, HackerRank, and CodeStudio.",
                [
                    ("View Codolio", "https://codolio.com/profile/oshankagrawal"),
                ],
            ),
            (
                "SMS Spam Detection (>95% Accuracy)",
                "Delivered an end-to-end NLP classification pipeline during the Edunet Foundation internship.",
                [],
            ),
            (
                "B.Tech CGPA 8.57",
                "Graduated in Artificial Intelligence and Data Science from Samrat Ashok Technological Institute.",
                [],
            ),
        ],
    ),
    "certifications": (
        "Certifications",
        "Verified courses and credentials across AI, machine learning, data science, and generative AI.",
        [
            ("Python for Data Science", "NPTEL · 2025", "https://archive.nptel.ac.in/content/noc/NOC25/SEM1/Ecertificates/106/noc25-cs60/Course/NPTEL25CS60S33880023201333995.pdf"),
            ("Introduction to Machine Learning", "NPTEL · 2025", "https://archive.nptel.ac.in/content/noc/NOC25/SEM1/Ecertificates/106/noc25-cs46/Course/NPTEL25CS46S34280118204389684.pdf"),
            ("Generative AI and ChatGPT", "GeeksforGeeks · 2026", "https://media.geeksforgeeks.org/courses/certificates/664f26144f612ad45fea1d2a21f38df9.pdf"),
            ("Introduction to Data Science", "Cisco Networking Academy · 2024", "https://www.credly.com/badges/d38961df-147e-42fc-ba02-09e06ef8d087/print"),
            ("Data Science", "IBM SkillBuild · 2024", "https://www.credly.com/badges/8136959b-c752-4cce-99fa-7021239096c8/print"),
            ("Introduction to Data Science", "Infosys Springboard · 2024", "https://drive.google.com/file/d/1L4y0vH7unbpfdu9eH2TJerXBynreE96i/view?usp=sharing"),
            ("Introduction to Artificial Intelligence", "Infosys Springboard · 2024", "https://drive.google.com/file/d/1P1QYN5oqhuQF_EnNpvcnzgwalE816Ll_/view?usp=drive_link"),
            ("Introduction to Deep Learning", "Infosys Springboard · 2024", "https://drive.google.com/file/d/1BzL-9i8xLNP226l8a3Zu6s5cYaXZe2VE/view?usp=drive_link"),
            ("Introduction to Natural Language Processing", "Infosys Springboard · 2024", "https://drive.google.com/file/d/1TyKcMoVUbLfiObxwjNS6_8Nz3tNl4kcx/view?usp=drive_link"),
            ("5-Day AI Agents Intensive Course with Google", "Google · AI Agents", ""),
            ("Introduction to Generative AI", "Generative AI", ""),
            ("Introduction to Generative AI Concepts", "Generative AI Foundations", ""),
        ],
    ),
    "learning": (
        "Learning journey",
        "Experiments and topics I’m studying alongside my projects.",
        [
            (
                "LangGraph",
                "I’m exploring how to carry state between steps and decide when a workflow should stop, retry, or ask for human input.",
            ),
            (
                "Model Context Protocol",
                "I’m studying how AI applications discover tools and pass structured arguments to them.",
            ),
            (
                "Retrieval quality",
                "My next experiment is comparing keyword and semantic search on the same question set and inspecting missed passages.",
            ),
        ],
    ),
}

titles = {
    "": "Home",
    "projects": "Projects",
    "contact": "Contact",
    "resume": "Resume",
    "404": "Page not found",
    **{k: v[0] for k, v in sections.items()},
}
descriptions = {
    "": "AI and machine learning engineer working in computer vision, generative AI, and Python backend development.",
    "projects": "Explore my work in computer vision, generative AI, agentic workflows, and data analysis.",
    "contact": "Have a role, project, or technical question in mind? Send me a message.",
    "resume": "A summary of my experience, education, and technical skills.",
    "404": "The page you’re looking for couldn’t be found.",
}
