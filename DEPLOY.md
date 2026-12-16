# Deploy BLOOM Marrakech (0 DH — Cloudflare Pages)

The site is a set of plain HTML files. `scripts/export_static.py` renders every
page in EN / FR / AR, builds the CSS and copies images, fonts and JavaScript
into `dist/`. Nothing runs on a server, nothing is saved, all orders go to
WhatsApp.

## 1. Push the code to GitHub (`codebyghita`)

Run these yourself (I never commit or push):

```powershell
git add .
git commit -m "BLOOM website: EN/FR/AR, bouquets, mobile, static export"
git branch -M main
git remote add origin https://github.com/codebyghita/bloom-marrakech.git
git push -u origin main
```

Create the empty repository `bloom-marrakech` on GitHub first.
`dist/` is in `.gitignore`; Cloudflare builds it from the source.

## 2. Connect Cloudflare Pages to the GitHub repository

In the Cloudflare dashboard (free plan):

1. **Workers & Pages → Create → Pages → Connect to Git**
2. Pick the `codebyghita/bloom-marrakech` repository.
3. Build settings:
   - **Framework preset:** None
   - **Build command:**
     ```bash
     python3 -m pip install -r requirements.txt && python3 scripts/export_static.py
     ```
   - **Build output directory:** `dist`
   - **Environment variable (optional if the default Python is old):**
     `PYTHON_VERSION = 3.11`
4. Save and Deploy.

Cloudflare gives you a free `https://bloom-marrakech.pages.dev` address with
HTTPS. Every push to `main` redeploys the site automatically.

Build command explained: `requirements.txt` installs Django, django-tailwind-cli
and polib; `scripts/export_static.py` builds Tailwind CSS, compiles the
translations, renders the 33 pages + `404.html` into `dist/`, copies
`assets/` to `dist/static/` and checks every link.

## Optional: deploy straight from your PC without the Git build

If you prefer uploading the already-built folder:

```powershell
venv\Scripts\python.exe scripts\export_static.py
npx wrangler pages deploy dist --project-name=bloom-marrakech
```

The first `wrangler` run opens the browser so you can log in to Cloudflare.
`wrangler.toml` already points to `dist/` and the project name
`bloom-marrakech` (rename both if you pick another project name).

## Before sharing the real link

- Replace the placeholder bouquet prices and the non-Gueliz delivery fees in
  `pages/views.py` (`BOUQUETS`, `DELIVERY_ZONES`) once Nouamane confirms them.
- Replace the placeholder logo (`assets/images/logo.jpeg` is used only through
  `templates/partials/logo.html`).
- Have a native Arabic speaker review `locale/ar-*.json`.
- Fonts still come from Google Fonts (allowed for now); self-host them before
  a big campaign if you want zero third-party requests.
- Add the real domain in Cloudflare Pages → Custom domains (the DNS is free on
  Cloudflare; the domain name itself is the only possible cost).
