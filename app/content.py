from dataclasses import dataclass

github = "https://github.com/OshankAgrawal"
linkedin = "https://www.linkedin.com/in/oshankagrawal/"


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
    status: str = "Prototype"
    review: bool = False


projects = [
    Project(
        "lexient",
        "LEXIENT",
        "Generative AI",
        "A searchable library for notes, PDFs, audio and YouTube videos.",
        ["FastAPI", "MongoDB", "Whisper", "T5"],
        "Finding an idea from a lecture is hard when you remember the topic but forget the exact words or the format.",
        "For my final-year project, I built a Python pipeline to extract text, transcribe speech with Whisper and create summaries with T5. I connected the pipeline to FastAPI and MongoDB so material from different sources could be searched together.",
        ["Documents & audio", "Text & transcripts", "Semantic index", "Search results"],
        "The prototype brings summaries and semantic search into one application. A query can match related passages even when their wording differs.",
        "I’d test searches against a hand-labelled set of passages and compare retrieval quality for transcripts and clean text.",
        github + "/Lexient-AI_Powered_Second_Brain",
    ),
    Project(
        "ai-real-eye",
        "AI REAL EYE",
        "Computer vision",
        "A convolutional neural network for comparing real and AI-generated images.",
        ["TensorFlow", "CNN", "Streamlit"],
        "Generated images can look convincing. I wanted to explore which visual patterns a classifier could learn from examples.",
        "I trained a convolutional network in TensorFlow on real and generated images, then built a Streamlit interface for trying individual images.",
        ["Image", "Preprocessing", "CNN inference", "Prediction"],
        "The app exposes a single-image prediction. An unfamiliar generator or a compressed picture can change the result, so a prediction alone can’t establish provenance.",
        "I’d hold out an entire generator during training and measure false positives on compressed photographs.",
        github + "/Real-vs-AI-Generated-Image-Detection-System",
    ),
    Project(
        "machine-monitoring",
        "Machine Monitoring",
        "AI automation",
        "An alert workflow that routes simulated sensor warnings to a human reviewer.",
        ["n8n", "LLMs", "JavaScript"],
        "Sending every unusual sensor reading straight to an inbox makes urgent messages harder to spot.",
        "I built an n8n workflow that groups recent readings, asks a language model to assess changes, then uses Code and Switch nodes to route the response.",
        ["Simulated readings", "LLM analysis", "Condition check", "Review or notify"],
        "Normal readings stay quiet. A person reviews warnings before notification, while a critical classification triggers a direct email. All inputs are simulated.",
        "I’d replay identical sequences to check consistency and add a separate review path for malformed model responses.",
    ),
    Project(
        "vehicle-damage",
        "Vehicle Damage Detection",
        "Computer vision",
        "Comparing model predictions across different views of a vehicle.",
        ["PyTorch", "Python"],
        "A single view can hide damage on another side of a vehicle.",
        "I tested image classification across front, rear and side views and worked on comparing their outputs.",
        ["Vehicle views", "Classifier", "Per-view scores", "Comparison"],
        "The test output pairs a predicted class with a probability for each view. These scores don’t establish repair costs or severity.",
        "I’d test missing views and compare predictions under different lighting.",
        status="In progress",
    ),
    Project(
        "astra",
        "ASTRA",
        "Computer vision",
        "Image segmentation and visual scoring analysis.",
        ["Python", "YOLOv8", "CVAT"],
        "Small details in a photograph are hard to separate from the surrounding regions.",
        "I annotated training images, fine-tuned a segmentation model and wrote analysis code to summarize spatial patterns.",
        ["Image", "Segmentation", "Geometry", "Summary"],
        "The analysis combines region masks with spatial measurements. Evaluation figures and source images are excluded from this preview.",
        "I’d evaluate performance separately across lighting and image quality conditions.",
        review=True,
    ),
    Project(
        "bill-extraction",
        "Bill Extraction",
        "AI automation",
        "Turning invoice text into structured records with validation checks.",
        ["OCR", "n8n", "LLMs"],
        "Copying invoice details by hand takes time and can introduce transcription errors.",
        "I worked on connecting OCR and language model extraction in an automation workflow with checks before writing records.",
        ["Document", "OCR", "Field extraction", "Validation"],
        "The workflow produces structured fields for a spreadsheet. A legible scan still needs validation because OCR can confuse similar digits.",
        "I’d measure errors by field and route ambiguous values to a reviewer.",
        review=True,
    ),
]

sections = {
    "about": (
        "About me",
        "I’m Oshank, an AI and Data Science graduate working in machine learning in Indore, India.",
        [
            (
                "From models to applications",
                "I enjoy the steps between training a model and making it useful. In LEXIENT that meant turning audio into searchable text and building the API that serves it.",
            ),
            (
                "Where I’m headed",
                "I’m working toward AI backend engineering, with a focus on Python services, database design and testing how models behave on unfamiliar inputs.",
            ),
        ],
    ),
    "experience": (
        "Experience",
        "My path from text classification to computer vision and AI applications.",
        [
            (
                "Junior Machine Learning Engineer",
                "Robotronix Engineering Tech Pvt. Ltd. · October 2026 – present",
                "I work on computer vision and language model applications, from annotating training data to integrating models with Python services.",
            ),
            (
                "Agentic AI Intern",
                "Robotronix Engineering Tech Pvt. Ltd. · June – September 2026",
                "I explored how agents use tools and how to connect steps in automated workflows.",
            ),
            (
                "GenAI Intern",
                "Robotronix Engineering Tech Pvt. Ltd. · May – June 2026",
                "I worked with language models and document retrieval.",
            ),
            (
                "AI & Machine Learning Intern",
                "Robotronix Engineering Tech Pvt. Ltd. · January – April 2026",
                "I built Python projects around document chat, text-to-SQL and data processing.",
            ),
            (
                "Machine Learning Intern",
                "Edunet Foundation · December 2024 – January 2025",
                "I trained Naive Bayes and logistic regression classifiers on TF-IDF features to identify spam messages.",
            ),
        ],
    ),
    "skills": (
        "Technical skills",
        "Tools I’ve used across projects and internships.",
        [
            ("Python backend", "Python · FastAPI · Flask · SQL · MongoDB"),
            (
                "Computer vision",
                "PyTorch · TensorFlow · YOLOv8 · CVAT · Image segmentation",
            ),
            (
                "Language models",
                "LangChain · Embeddings · FAISS · Retrieval-augmented generation · Whisper",
            ),
            ("Automation & interfaces", "n8n · Streamlit · Git · JavaScript"),
            (
                "Currently learning",
                "LangGraph · Model Context Protocol · Agent tool selection",
            ),
        ],
    ),
    "education": (
        "Education",
        "My academic background in artificial intelligence and data science.",
        [
            (
                "B.Tech in Artificial Intelligence and Data Science",
                "Samrat Ashok Technological Institute, Vidisha · May 2026",
                "CGPA 8.57",
            ),
            ("Class XII", "Brij Sthali Academy · 2021 · 89%"),
            ("Class X", "Brij Sthali Academy · 2019 · 89%"),
        ],
    ),
    "certifications": (
        "Certifications",
        "Courses and credentials listed on my LinkedIn profile.",
        [
            ("5-Day AI Agents Intensive Course with Google", "AI agents"),
            ("Introduction to Generative AI", "Generative AI"),
            ("Introduction to Generative AI Concepts", "Generative AI foundations"),
        ],
    ),
    "learning": (
        "Learning journey",
        "Experiments and topics I’m studying alongside my projects.",
        [
            (
                "LangGraph",
                "I’m exploring how to carry state between steps and decide when a workflow should stop, retry or ask for input.",
            ),
            (
                "Model Context Protocol",
                "I’m studying how AI applications discover tools and pass structured arguments to them.",
            ),
            (
                "Retrieval quality",
                "My next experiment is to compare keyword and semantic search on the same set of questions and inspect the passages each method misses.",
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
    "": "AI and machine learning engineer working in computer vision, generative AI and Python backend development.",
    "projects": "Explore my work in computer vision, generative AI and workflow automation.",
    "contact": "Have a role, project or technical question in mind? Send me a message.",
    "resume": "A summary of my experience, education and technical skills.",
    "404": "The page you’re looking for couldn’t be found.",
}
