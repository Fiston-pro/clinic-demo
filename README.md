# clinic-demo

Static demo pages, one folder per clinic, served by Vercel with no build step.

- `index.html` – neutral landing page (lists no clinics)
- `<clinic>/index.html` – generated demo page, served at `/<clinic>`
- `_src/template.html` – the page template (not deployed)
- `_src/build.py` – clinic facts, colours and fonts; run `python3 _src/build.py` to regenerate every page
- `vercel.json` – tells search engines not to index any page

To add a clinic: add one `c(...)` entry in `_src/build.py`, run the build, commit and push.

Each demo is labelled as a demo prepared by Etienne Ishimwe, uses sample conversations built from facts on the clinic's public website, and does not use the clinic's logo or photos.
