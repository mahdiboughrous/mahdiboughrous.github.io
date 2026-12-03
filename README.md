# mahdiboughrous.github.io

Personal academic website for **Mahdi Boughrous** (`https://boughrous.com`), built with Jekyll and deployed via GitHub Pages.

## Updating Content

- **Profile & links:** `_config.yml`
- **Navigation tabs:** `_data/navigation.yml`
- **Articles:** `_data/articles.yml`
- **Pages:** `index.md`, `research.md`, `articles.md`, `cv.md`
- **CV PDF:** `assets/pdf/CV_Mahdi_Boughrous.pdf`

Every push to `main` triggers `.github/workflows/jekyll.yml` to build and deploy automatically.

## Custom Domain Setup (`boughrous.com`)

The `CNAME` file is already set to `boughrous.com`. At your domain registrar (DNS provider), configure:

1. **Apex domain (`boughrous.com`)** — add `A` records pointing to GitHub Pages IPs:
   - `185.199.108.153`
   - `185.199.109.153`
   - `185.199.110.153`
   - `185.199.111.153`
2. **Optional `www` subdomain (`www.boughrous.com`)** — add a `CNAME` record pointing to `mahdiboughrous.github.io`.
3. In GitHub **Settings → Pages**, enable **Enforce HTTPS** once DNS propagation completes.

## Local Development & Responsiveness Testing

Start the Jekyll dev server with LiveReload via Docker Desktop:

```bash
docker compose up
```

Then open `http://localhost:4000`. Edits to CSS, layouts, includes, and Markdown files auto-refresh the browser.

To capture full-page screenshots and check for horizontal overflow across mobile (`375x812`), tablet (`768x1024`), and desktop (`1280x800`) viewports (with the dev server running):

```bash
npm run screenshots
```

Screenshots are saved to `screenshots/` (gitignored).

### Native Ruby (Optional)

If you prefer running Ruby and Bundler directly without Docker:

```bash
bundle install
bundle exec jekyll serve --livereload
```
