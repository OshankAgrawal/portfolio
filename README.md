# Oshank Agrawal — Portfolio Website

A fast, accessible, light-mode developer portfolio built with **FastAPI**, **Jinja2**, **PostgreSQL**, and vanilla **HTML/CSS/JS**, with automated static export to **GitHub Pages**.

**Live Preview:** [oshankagrawal.github.io/portfolio](https://oshankagrawal.github.io/portfolio/)

---

## Highlights

- **Hybrid Architecture:** Single-page scrolling landing page (`/`) paired with a complete project index (`/projects`) and dedicated case-study pages (`/projects/{slug}`).
- **Interactive Preview Modal:** Clicking any project card opens a native `<dialog>` quick preview with summary, problem statement, tech tags, optional Live Demo & GitHub links, and a **Read Full Case Study →** link.
- **Sticky Scroll-Spy Navigation:** Clean single-line header (`Home · About · Skills · Experience · Projects · Achievements · Certifications · Learning · Contact`) that tracks the active section as you scroll, collapsing to a keyboard-accessible menu on mobile.
- **Complete Project Catalog:** 13 public projects spanning Generative AI, Computer Vision, RAG, Agentic Workflows, Data Analysis, and Full-Stack Web (with review-only drafts gated behind `PRODUCTION=true`).
- **Verified Credentials & Profiles:** Direct links to NPTEL, Cisco, IBM, Infosys Springboard, and GeeksforGeeks certificates, NCACSIT-2025 research paper, plus Codolio, LeetCode, GeeksforGeeks, HackerRank, and CodeStudio profiles.
- **Accessible & Responsive:** Verified across 9 viewports (`320px`–`1920px`), `prefers-reduced-motion` support, solid no-blur fallback, and **0 WCAG 2.0/2.1 A/AA violations** (`axe-core`).
- **Dual Deployment Mode:**
  - **Dynamic mode (local / AWS / Render):** FastAPI + SQLAlchemy + Alembic + PostgreSQL (`contact_messages` persistence, rate limiting, honeypot spam protection, optional SMTP alerts, retention script).
  - **Static mode (GitHub Pages):** Automated export via `build_static.py` and `.github/workflows/pages.yml` with SHA-256 asset cache-busting (`?v=<hash>`) and optional Formspree/Web3Forms contact delivery.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python 3.13, FastAPI, Jinja2, Pydantic v2, Uvicorn |
| **Database** | PostgreSQL 18, SQLAlchemy 2.x, Alembic |
| **Frontend** | Semantic HTML5, CSS3 (CSS variables), Vanilla JavaScript |
| **Hosting & CI** | GitHub Pages, GitHub Actions, static export (`build_static.py`) |
| **Quality** | Pytest, Ruff, Mypy, Playwright, axe-core |

---

## Project Structure

```text
portfolio/
├── app/
│   ├── main.py              # FastAPI entry point, middleware, error handlers
│   ├── core.py              # Pydantic environment settings
│   ├── content.py           # Curated profile, projects, skills, credentials
│   ├── models.py            # SQLAlchemy ContactMessage model
│   ├── schemas.py           # Request/response Pydantic schemas
│   ├── repositories.py      # PostgreSQL persistence & retention queries
│   ├── services.py          # Contact submission & in-memory rate limiting
│   ├── notifications.py     # Optional SMTP receipt notification adapter
│   ├── retention.py         # CLI tool for expiring old contact records
│   ├── routers/
│   │   ├── api.py           # /api/v1/health & /api/v1/contact
│   │   └── pages.py         # /, /projects, /projects/{slug}, /resume/download
│   ├── templates/           # Jinja2 templates (base, home, projects, case_study, modal, 404)
│   └── static/              # Stylesheet, JS, profile image, and original SVG thumbnails
├── migrations/              # Alembic database migrations
├── tests/                   # Pytest suite, Playwright responsive checks, axe-core audit
├── .github/workflows/       # Automated GitHub Pages build & deploy workflow
├── build_static.py          # Static site generator for GitHub Pages
└── pyproject.toml           # Python dependencies and tooling config
```

---

## Local Development

**Prerequisites:** Python 3.13 and PostgreSQL 18.

```powershell
# 1. Create virtual environment and install dependencies
python -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"

# 2. Configure environment variables
Copy-Item .env.example .env
# Update DATABASE_URL in .env to match your PostgreSQL instance

# 3. Apply database migrations
.venv\Scripts\alembic upgrade head

# 4. Run the development server
.venv\Scripts\uvicorn app.main:app --reload --reload-dir app --no-access-log
```

Open **http://127.0.0.1:8000** (API health: `/api/v1/health`, dev docs: `/docs`).

---

## Static Build (GitHub Pages)

Export the portfolio as a standalone static site (automatically excludes review-only drafts and applies SHA-256 cache-busting hashes to CSS/JS):

```powershell
# Project repository (https://<username>.github.io/<repo-name>/)
.venv\Scripts\python build_static.py --out dist --base-path /portfolio

# User site (https://<username>.github.io/)
.venv\Scripts\python build_static.py --out dist
```

On GitHub, enable **Settings → Pages → Build and deployment → Source: GitHub Actions**. Every push to `main` builds and deploys `dist/` automatically via `.github/workflows/pages.yml`.

### Optional Contact Form Delivery on GitHub Pages
To receive contact form submissions directly in your email while hosted on GitHub Pages:
1. Create a form endpoint on [Formspree](https://formspree.io) or Web3Forms.
2. Add it as a repository variable under **Settings → Secrets and variables → Actions → Variables**:
   - **Name:** `CONTACT_FORM_ENDPOINT`
   - **Value:** `https://formspree.io/f/<your-form-id>`

Without that variable, visitors see direct **LinkedIn**, **GitHub**, and **Email** contact buttons under the form.

---

## Verification

```powershell
.venv\Scripts\pytest -q          # Unit & HTTP route tests
.venv\Scripts\ruff check .       # Linting & formatting checks
.venv\Scripts\mypy app           # Static type checking
.venv\Scripts\alembic check      # Database schema drift check

# With local server running on port 8000:
.venv\Scripts\python tests/browser_check.py   # Responsive, modal & form checks
.venv\Scripts\python tests/accessibility.py   # WCAG 2.0/2.1 A/AA audit (axe-core)
```

---

## Privacy & Security

- `.env`, `.local/`, `Data-Source/`, `docs/`, and `dist/` are excluded via `.gitignore`.
- Private personal details (phone number, home address) are excluded from public code and templates.
- `PRODUCTION=true` disables OpenAPI docs (`/docs`, `/redoc`) and hides draft case studies.

---

## Connect

- **Portfolio:** [oshankagrawal.github.io/portfolio](https://oshankagrawal.github.io/portfolio/)
- **GitHub:** [github.com/OshankAgrawal](https://github.com/OshankAgrawal)
- **LinkedIn:** [linkedin.com/in/oshankagrawal](https://www.linkedin.com/in/oshankagrawal/)
- **Codolio:** [codolio.com/profile/oshankagrawal](https://codolio.com/profile/oshankagrawal)
- **Email:** [oshankagrawal@gmail.com](mailto:oshankagrawal@gmail.com)
