# mahdiboughrous.github.io

Personal academic website for **Mahdi Boughrous** (`https://boughrous.com`), built with Jekyll and deployed via GitHub Pages.

## Updating Content

- **Profile & links:** `_config.yml`
- **Navigation tabs:** `_data/navigation.yml`
- **Publications:** `_data/publications.yml`
- **Pages:** `index.md`, `research.md`, `publications.md`, `cv.md`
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

## Local Preview (Optional)

If you have Ruby and Bundler installed:

```bash
bundle install
bundle exec jekyll serve
```
