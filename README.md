# Jonathan Jay Clark — portfolio website

Public, recruiter-facing GitHub Pages site for enterprise automation and Microsoft Power Platform architecture. The [technical portfolio](https://github.com/jclark1377/m365-ai-architecture-portfolio) remains the canonical source of evidence and project documentation; all existing links are preserved.

## Files
- `index.html` — accessible, responsive website (all six case studies available without JavaScript).
- `styles.css` — layout, visual system, and mobile styles.
- `script.js` — optional project filtering.
- `projects.json` — centralized featured-project data; edit this catalog, then run `python3 build.py` to regenerate the static cards.

- `build.py` — optional standard-library generator for data-driven project updates.

## Run locally
Open `index.html` in a browser, or run `python3 -m http.server 8000` from the repository root and open http://localhost:8000.

## Publish
GitHub Pages: Settings → Pages → Deploy from a branch → main / (root). No paid hosting, build dependencies, or secrets required.

## Evidence and privacy
All project descriptions derive from the existing public portfolio. Live, bounded validation and synthetic examples are explicitly distinguished. Do not add employer-owned code, customer data, environment identifiers, credentials, or private logs. The displayed dashboard metrics are illustrative only.
