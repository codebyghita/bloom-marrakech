# Deploy BLOOM Marrakech from GitHub (0 DH — Cloudflare Workers static assets)

Flow: **GitHub repository → Cloudflare Workers Builds → automatic build → live site**.
Every push to `main` rebuilds and republishes the site. No server, no database,
no payment — all orders go to WhatsApp.

Cloudflare now sends new Git projects through Workers Builds (the old Pages
workflow is still available from the small "Continuer vers Pages" link at the
bottom of the Create screen, but this repo is configured for Workers).

## 1. Code on GitHub (`codebyghita`)

Repository: `https://github.com/codebyghita/bloom-marrakech`

## 2. Connect the repository in Cloudflare

1. Cloudflare dashboard → **Workers & Pages → Create application**
2. Choose **Continue with GitHub** → pick `codebyghita/bloom-marrakech`
3. On the **Set up your application** screen:
   - **Project name:** `bloom-marrakech` (must match `"name"` in
     `wrangler.jsonc`; this gives
     `https://bloom-marrakech.<your-subdomain>.workers.dev`)
   - **Build command:**
     ```bash
     python3 -m pip install -r requirements.txt && python3 scripts/export_static.py
     ```
   - **Deploy command:** leave the default `npx wrangler deploy`
   - **Preview command:** leave the default
   - **Enable Preview builds** / **Protect with Cloudflare Access:** optional
4. Click **Save and Deploy**.

How it works: `scripts/export_static.py` builds Tailwind CSS, compiles the FR /
AR translations, renders the 33 pages (EN / FR / AR) plus `404.html` into
`dist/`, copies `assets/` to `dist/static/` and checks every link.
`wrangler.jsonc` tells `wrangler deploy` to upload `dist/` as static assets and
serve `404.html` for unknown URLs. Static asset requests do not count against
the Worker request limit, so the free plan stays free.

Each `git push` to `main` redeploys automatically. The first build takes a
couple of minutes.

## Local check before pushing (optional)

```powershell
venv\Scripts\python.exe scripts\export_static.py
```

## Before sharing the real link

- Replace the placeholder bouquet prices and the non-Gueliz delivery fees in
  `pages/views.py` (`BOUQUETS`, `DELIVERY_ZONES`) once Nouamane confirms them.
- Replace the placeholder logo (`assets/images/logo.jpeg` is used only through
  `templates/partials/logo.html`).
- Have a native Arabic speaker review `locale/ar-*.json`.
- Fonts still come from Google Fonts (allowed for now); self-host them before
  a big campaign if you want zero third-party requests.
- Add the real domain in Cloudflare → Worker → Settings → Domains & Routes
  (free Cloudflare DNS; the domain name itself is the only possible cost).
