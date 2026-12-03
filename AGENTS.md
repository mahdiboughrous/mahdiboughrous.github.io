# AGENTS.md — Portfolio Website (`mahdiboughrous.github.io`)

Personal academic portfolio for **Mahdi Boughrous** (`https://boughrous.com`), built with Jekyll (`github-pages` gem) and deployed to GitHub Pages via `.github/workflows/jekyll.yml` on push to `main`.

## Repository Structure

- `_config.yml` — Site metadata, author info, SEO settings, and Jekyll `exclude` list.
- `_data/navigation.yml` — Primary navigation tabs (`/`, `/research/`, `/articles/`, `/cv/`).
- `_data/articles.yml` — Publications list (`title`, `authors`, `venue`, `year`, `status`, `doi`, `url`, `selected`, `abstract`, `bibtex`).
- `_layouts/default.html` — Base HTML shell (`Inter` + `Newsreader` Google Fonts, SEO includes, `header`, `main.container.main-content`, `footer`).
- `_includes/` — Partial templates: `header.html`, `footer.html`, `hero.html`, `pub-item.html`, `seo-person.html`, `seo-articles.html`.
- `index.md`, `research.md`, `articles.md`, `cv.md` — Top-level pages.
- `assets/css/style.css` — Vanilla CSS with `:root` custom properties and responsive media queries.
- `assets/img/` & `assets/pdf/` — Profile photo and downloadable CV PDF.
- `Dockerfile.dev`, `compose.yaml` — Local Dockerized Jekyll dev server with LiveReload.
- `package.json`, `scripts/screenshots.mjs` — Playwright multi-viewport screenshot & horizontal-overflow checker.

## Development & Verification Commands

Start the local Jekyll dev server with LiveReload (requires Docker Desktop):

```bash
docker compose up -d
```

- Site URL: `http://localhost:4000`
- LiveReload port: `35729` (uses `--force_polling` for Windows file watching)
- Stop server: `docker compose down` (or `npm run dev:down`)

Run multi-viewport responsiveness checks (captures full-page screenshots to `screenshots/` and exits non-zero if `scrollWidth > innerWidth`):

```bash
npm run screenshots
```

Viewports tested by `scripts/screenshots.mjs`:
- `mobile`: `375x812`
- `tablet`: `768x1024`
- `desktop`: `1280x800`

Routes tested: `/`, `/research/`, `/articles/`, `/cv/`.

## Coding & Deployment Guardrails

1. **GitHub Pages compatibility**: Do not introduce Jekyll plugins outside the `github-pages` gem (`Gemfile`), as production builds run via `actions/jekyll-build-pages@v1`.
2. **Exclude dev-only files**: Any new tooling, scripts, or docs not meant for the published site must be added to `exclude:` in `_config.yml` (and `.gitignore` if generated).
3. **Vanilla CSS**: Keep styling in `assets/css/style.css` using the existing `:root` CSS variables and `rem`/fluid units; avoid adding CSS frameworks or build steps unless explicitly requested.
4. **Verify responsiveness**: After any layout, template, or CSS change, run `npm run screenshots` against the running local server to confirm zero horizontal overflow across mobile, tablet, and desktop.
5. **Preserve existing metadata**: Keep SEO includes (`seo-person.html`, `seo-articles.html`, `{% seo title=false %}`), `CNAME`, and `robots.txt` intact.
