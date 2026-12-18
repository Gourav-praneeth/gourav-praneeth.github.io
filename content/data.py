"""Public portfolio copy, based on portfolio-content.md (December 2026)."""

CONTENT = {
    "site": {
        "title": "Gourav Bhimavarapu · Software Engineer",
        "description": "Software engineer in Snoqualmie, Washington. Explore my work in applied AI, full-stack development and offline-first software.",
        "url": "https://gourav-praneeth.github.io",
        "social_image": "img/profile.jpg",
        "formspree_endpoint": "https://formspree.io/f/mqpkkjpb",
    },
    "profile": {
        "name": "Gourav Bhimavarapu",
        "role": "Software Engineer",
        "specialty": "Applied AI & Full-Stack Development",
        "intro": "I build software that works offline and AI tools that let people check the evidence behind a decision.",
        "location": "Snoqualmie, WA",
        "email": "gouravprb610@gmail.com",
        "resume_url": "files/Gourav_Bhimavarapu_Resume.pdf",
        "about": (
            "I built autograders as a teaching assistant at Arizona State University. "
            "Back then, my Python scripts checked the output of C++ programs. Today, I’m exploring "
            "how instructors can review and correct AI grading suggestions in GradeLens."
        ),
        "interests": (
            "I’m drawn to the moments when software has to reconcile two versions of the same thing. "
            "What happens when two people edit a kitchen inventory offline? What should an instructor "
            "see when they disagree with a model’s score?"
        ),
        "community": (
            "I founded ASU’s Board Games Club and served as president from July 2024 to May 2026. "
            "We grew to 280+ members in eight months. I organized 60+ events and secured $1,800 in university funding."
        ),
        "club_url": "https://sundevilcentral.eoss.asu.edu/bgcasu/home/",
        "availability": "I’m looking for software engineering roles in full-stack development and applied AI. Have a role or a project in mind?",
    },
    "socials": [
        {"label": "GitHub", "url": "https://github.com/gourav-praneeth"},
        {"label": "LinkedIn", "url": "https://www.linkedin.com/in/gouravbh/"},
    ],
    "projects": [
        {
            "title": "GradeLens",
            "role": "Primary engineer · ASU research",
            "image": "gradelens.webp",
            "summary": "Instructors can trace a suggested grade to the student’s own words, edit the rubric and make the final call on each score.",
            "stack": "Next.js, Node.js, Prisma, PostgreSQL, Canvas API",
            "decisions": (
                "I built the Canvas import and grading workflow across OpenAI, Anthropic and Groq. "
                "I store instructor overrides separately so the original score stays available for review."
            ),
            "validation": "I compared AI and human grades for 20+ submissions across three assignments. The project has 164 passing Vitest tests across 44 files.",
            "demo": "https://gradelens-j97n.onrender.com/",
            "action": "Research MVP",
            "github": "https://github.com/Gourav-praneeth/GradeLens",
        },
        {
            "title": "Mise",
            "role": "Solo developer · Private beta",
            "image": "mise-kitchen.jpg",
            "summary": "A shared kitchen inventory that turns scanned receipts into ingredients for meal plans and grocery lists. Household members can update it offline.",
            "stack": "React, TypeScript, Supabase, PostgreSQL, OCR",
            "decisions": "Beta feedback led me to track what’s on hand instead of exact quantities. I built row-level sync to preserve edits made by other household members while a device was offline.",
            "validation": "I verified collaboration with two accounts and tested reconnects, concurrent edits and deletions. Mise has 161 passing Vitest tests across 31 files.",
            "demo": "https://misekitchen-ten.vercel.app/",
            "action": "Private beta",
            "github": "https://github.com/Gourav-praneeth/misekitchen",
        },
        {
            "title": "GentleSpend",
            "role": "Solo developer · Public app",
            "image": "gentle-spend.webp",
            "summary": "An installable expense tracker that saves transactions on your device. You can record expenses without a connection and opt into cross-device sync.",
            "stack": "React, TypeScript, IndexedDB, Dexie, Supabase",
            "decisions": "I gave recurring payments predictable IDs to avoid duplicates and kept deletion records so an offline device couldn’t bring an old expense back.",
            "validation": "In a production recovery test, I restored 44 transactions and three recurring rules without duplicates. All 96 unit and integration tests and 51 Playwright checks passed.",
            "demo": "https://gourav-praneeth.github.io/gentle-spend/",
            "action": "Live app",
        },
        {
            "title": "AutoResearch",
            "role": "Solo developer · Class project",
            "image": "multi-agent-autoresearch.jpg",
            "summary": "Five agents turn a question into a Markdown report. Readers can follow each step from planning to writing and check claims against linked sources.",
            "stack": "Pydantic, Streamlit, Wikipedia REST API, DuckDuckGo",
            "decisions": "I built the pipeline and the live progress view. Pydantic validates each handoff, and the critic can request at most two more rounds of research.",
            "validation": "I added execution traces so I could inspect malformed model responses, retrieval timeouts and duplicate URLs alongside the final report.",
            "demo": "https://multi-agent-autoresearch.streamlit.app",
            "action": "Live app",
            "github": "https://github.com/Gourav-praneeth/autoresearch",
        },
        {
            "title": "Tactile Campus Map",
            "role": "ASU EPICS · Fall 2022 – Spring 2023",
            "summary": "A 3D-printed campus map prototype for visually impaired students. Raised textures, Braille and doorway markers help distinguish buildings and paths by touch.",
            "stack": "Fusion 360, CAD, 3D printing",
            "decisions": "I led 3D modeling and then prototyping. I helped divide the map into 30 sections so the team could print and replace individual parts.",
            "validation": "I refined the tactile details using feedback from two visually impaired ASU students, coordinated fabrication with the campus lab and trained two teammates.",
        },
    ],
    "experience": [
        {
            "company": "Arizona State University",
            "role": "Volunteer Research Assistant",
            "dates": "Aug 2026 – Present",
            "location": "Snoqualmie, WA · Remote",
            "text": "I lead engineering for GradeLens, from course permissions and Canvas imports to deployment. I isolate failures by submission so one error doesn’t interrupt the grading run. I’ve compared model scores with human grades on 20+ submissions across three assignments.",
        },
        {
            "company": "Beam Group",
            "role": "Full Stack Developer Intern",
            "dates": "Aug 2024 – May 2025",
            "location": "Capstone externship · Remote",
            "text": "On a five-person team, I helped deploy a prototype that guides older adults through Canadian benefits applications. I built sign-in, dashboards and chat with Next.js and Firebase, and refined how Gemini used conversation history.",
        },
        {
            "company": "Arizona State University",
            "role": "Graduate and Undergraduate Teaching Assistant",
            "dates": "Aug 2022 – May 2026",
            "location": "Tempe, AZ",
            "text": "I supported 1,000+ student enrollments across seven courses through labs, tutoring and exam reviews. I wrote Python and pytest autograders for 12 C++ lab directories to reduce repetitive grading in Gradescope.",
            "url": "https://github.com/Gourav-praneeth/autograder-CSE100",
        },
    ],
    "education": [
        ("MS in Computer Science", "May 2026 · GPA 3.95"),
        ("BS in Computer Science", "May 2025 · GPA 4.0", "Business minor · Summa Cum Laude · Moeur Award"),
    ],
    "skills": {
        "Languages": "Python, TypeScript, JavaScript, SQL, C++, Bash, HTML/CSS, Java",
        "Frontend": "React, Next.js, Vite, Tailwind CSS, Recharts, Radix UI, progressive web apps",
        "Backend & APIs": "Node.js, REST APIs, JSON, Canvas API, API contract validation",
        "Data & storage": "PostgreSQL, Prisma, Supabase, IndexedDB, Dexie, Cloud Firestore, Neon, S3-compatible storage",
        "Security": "Supabase Auth, Firebase Authentication, OAuth with PKCE, role-based access, row-level security",
        "Applied AI": "OpenAI, Anthropic, Groq, Gemini, Pydantic, Streamlit, OCR, structured outputs, multi-agent workflows",
        "Testing": "Vitest, Testing Library, Playwright, axe-core, pytest, Gradescope, ESLint",
        "Delivery & tools": "Git, GitHub Actions, GitHub Pages, Docker, Render, Vercel, Dev Containers, Codex, Claude Code, Cursor",
        "Design & accessibility": "Fusion 360, CAD, 3D printing, rapid prototyping, accessible interfaces, qualitative user testing",
    },
    "training": [
        ("Foundations of AI Engineering", "CodePath · Honors, Spring 2026"),
        ("Applied AI Foundations", "OpenAI Academy · August 2026", "https://academy.openai.com/public/certificate/66j0ft4fej"),
        ("AI Fluency: Framework & Foundations", "Anthropic", "https://verify.skilljar.com/c/cnuxcoi2kp5n"),
        ("Claude 101", "Anthropic", "https://verify.skilljar.com/c/3q8jqhc69cg9"),
        ("Intro to Technical Interview Prep", "CodePath · Summer 2025"),
        ("Claude Forward Deployed Engineer", "In progress as of December 2026"),
    ],
}
