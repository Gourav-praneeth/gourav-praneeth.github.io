# Gourav Bhimavarapu’s portfolio

A Flask and Jinja portfolio built as a static site for GitHub Pages.

- Edit profile details, case studies, experience, skills, training and links in [content/data.py](content/data.py).
- [templates/base.html](templates/base.html) owns metadata, navigation and the footer. [templates/index.html](templates/index.html) sets the order of the section partials.
- [static/css/custom.css](static/css/custom.css) defines the palette, self-hosted fonts, responsive layout and motion. Tailwind provides the base styles and utilities.
- [static/js/main.js](static/js/main.js) enhances navigation, Pacific time, project tabs, section entrances and form feedback. Without JavaScript, visitors can still read both panels and submit the form.
- The hero uses `static/img/portrait.webp` and the link preview uses `static/img/profile.jpg`. Replace the résumé in `static/files/` or update `profile.resume_url`.
- Add [project images](static/img/projects/README.md) to `static/img/projects/` and use the filename alone in the project's `image` field.
- The contact form posts to `site.formspree_endpoint`. Set it to an empty string to show the direct contact links alone.

## 🚀 Run it locally

You need **Python 3.10+** and **Node.js 20+** installed. From this folder:

```bash
# 1. Create and activate a virtual environment (keeps packages tidy)
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install the dependencies
pip install -r requirements.txt

# 3. Install the CSS build dependency and generate the production stylesheet
npm ci
npm run build:css

# 4. Start the dev server
python app.py
```

Open **http://127.0.0.1:5000** in your browser. Edit `content/data.py`, save, and refresh to see changes.

---

## 🏗️ Build the static site

When you're happy with it, rebuild the stylesheet and generate the static version:

```bash
npm run build:css
python freeze.py
```

This writes the finished site into `docs/`. Preview that exact static build with:

```bash
python -m http.server -d docs 8000     # then open http://localhost:8000
```

---

## Deployment

[GitHub Actions](.github/workflows/deploy.yml) rebuilds and publishes the site on pushes to `main`. Keep generated `docs/` out of version control.
