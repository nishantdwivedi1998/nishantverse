# NishantVerse

Personal knowledge hub and portfolio site for [Nishant Dwivedi](https://www.linkedin.com/in/nishant-dwivedi-4a2036184), covering AI/ML, VLSI, semiconductors, SSD storage, programming, interview preparation and emerging technology.

**Live site:** https://nishantdwivedi1998.github.io/nishantverse/

## How to edit

The published pages are static HTML, CSS and JavaScript in this repository, served from the `main` branch root by GitHub Pages.

1. Edit content and layout in `build.py` (shared header, footer, sections and articles).
2. Site-wide styles live in `css/styles.css`. Client-side behaviour (navigation, glossary search, code copy) is in `js/main.js`.
3. Photos: update the source path in `prepare_photo.py` if needed, then run `python3 prepare_photo.py` to regenerate the web-optimized, metadata-stripped copies in `assets/`.
4. Rebuild the HTML from the template:

   ```bash
   python3 build.py
   ```

5. Preview the files locally, then commit and push to `main`. GitHub Pages will update the live site.

`publish.py` is an optional helper for an older hosting path. It is not used for GitHub Pages, and it does not store credentials in this repository.

Do not commit `__pycache__/` or `deployment-public.json`.
