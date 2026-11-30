# Emmanuel Sampson — academic website

Live at https://www.emmanuelsampson.com/ on GitHub Pages.

The website is authored in Quarto. It uses a compact academic layout: a 770 px reading column, Roboto typography, a biography beside the portrait, and plain research and publication lists.

## Edit and publish

1. Install [Quarto](https://quarto.org/docs/get-started/).
2. Edit `index.qmd`, `research.qmd`, `publications.qmd`, or `cv.qmd`.
3. Run `quarto render` and then `python scripts/sync-rendered.py`.
4. Commit and push the source and generated files to `main`. GitHub Pages serves the repository root.

Use `quarto preview` for local review. `_site/` is temporary render output and is ignored by Git.

## Files and routes

- `_quarto.yml` — navigation, metadata, canonical domain, and render settings.
- `styles.css`, `theme*.scss` — responsive academic layout and monochrome display modes.
- `assets/` — portrait, original project figures, locally hosted fonts, and academic CV.
- `Emmanuel_Sampson_CV.pdf` — compatibility copy of the current academic CV for existing links.
- `professional/` — the existing professional profile and résumé.
- `academic/` and `site/` — existing redirects to the academic homepage.
- `CNAME` — the existing custom domain, `www.emmanuelsampson.com`.

The academic content follows the approved November 2026 website. Course projects and research reports are distinguished from publications, and modeled results are identified as such. The prior design remains available in Git history.
