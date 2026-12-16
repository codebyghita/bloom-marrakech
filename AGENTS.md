# BLOOM project rules
 
## What BLOOM is
Premium florist and event decoration brand in Marrakech ("From Flowers to Moments").
Two kinds of customers, two different flows:
 
1. Riads, Hotels, Restaurants (B2B): the customer fills a request form, then BLOOM
   confirms the quote on WhatsApp. NO online payment on these pages.
2. Individuals: choose one bouquet, reserve it on WhatsApp, pay by bank transfer
   (RIB sent in WhatsApp) or cash on delivery. Delivery fee by zone.
   No login, no cart (one bouquet per order).
 
Languages: English, French, Arabic (RTL). Currency: MAD.
 
## Current phase: FRONTEND ONLY
- Build the pages from the Stitch design. Nothing is saved, there are no business
  models or database tables, no real payment, no login. Use fake data where needed.
- The backend comes later (saving requests, Django admin, real prices, payment gateway).
 
## Stack
- Django (server-rendered templates), django-tailwind-cli (Tailwind 4), plain
  JavaScript files for small interactions (HTMX only if really needed).
- Do NOT use React, Next.js, Vue, or a separate API.
- One Django project. Apps: pages.
- Templates in templates/, static files in assets/ (css/, js/, images/).
- No Tailwind CDN. No external image URLs.
- Google Fonts links (Playfair Display, Montserrat, Material Symbols Outlined) are
  allowed for now. They will be self-hosted before launch.
 
## Design source (read-only: never edit anything inside design/)
design/
- bloom_marrakech/DESIGN.md                                  design notes
- bloom_marrakech_luxury_florist_sc_nographie/code.html      Home          /
- bloom_marrakech_riads_floral_concierge/code.html           Riads         /riads/
- bloom_marrakech_hotels_palaces_floral_service/code.html    Hotels        /hotels/
- bloom_marrakech_restaurant_sc_nographie/code.html          Restaurants   /restaurants/
 
Convert the Stitch HTML. Do not redesign it: keep the same layout, spacing, colors
and copy. If something in the design conflicts with these rules, stop and ask me.
- The navbar deliberately differs from Stitch (6 links: Home, Riads, Hotels, Restaurants, Bouquets, Contact; no admin or person icons, no tagline). Do not restore the Stitch navbar.
 
### Tailwind setup (important)
- tailwind/source.css is OUR OWN hand-written file. django-tailwind-cli overwrites
  its auto-generated source.css on every build, so settings.py must set
  TAILWIND_CLI_SRC_CSS to our file. The assets/ folder must exist on disk.
- The file starts with: @import "tailwindcss"; then
  @source "../templates"; and @source "../assets/js"; then the @theme block.
  (Tailwind 4 only scans the folders listed with @source, and Stitch's JavaScript
  adds Tailwind classes dynamically, so the JS folder must be listed too.)
- Dev server command: python manage.py tailwind runserver
 
### How to convert a Stitch page
- The tailwind.config inside the Stitch HTML is identical on all 4 pages. Port it
  fully into the Tailwind 4 theme in tailwind/source.css: colors, fontFamily,
  fontSize (with line-height, letter-spacing, weight), spacing, borderRadius.
  Keep the Stitch token names so classes like bg-dusty-rose, text-headline-lg,
  font-label-caps and px-margin-desktop work unchanged.
- Stitch overrides border radius (rounded = 0.125rem, rounded-lg = 0.25rem,
  rounded-xl = 0.5rem, rounded-full = 0.75rem). Reproduce these exactly. If the
  Tailwind 4 theme cannot, define a small custom utility and tell me what you did.
- Head, navbar and footer are written once (templates/base.html and partials).
  Pages extend base.html.
- All links in Stitch are "#". Replace them with real Django URLs ({% url %}).
  Links to pages that do not exist yet stay "#".
- Images: Stitch uses 24 external googleusercontent.com images (the logo included).
  Download them to assets/images/ and use {% static %}.
- Stitch already contains working inline JavaScript (live estimates). Move it to
  assets/js/ (one file per page) and keep the behavior identical. Do not rewrite it.
  Text shown by the JS goes in data-* attributes rendered with {% trans %}, never
  hardcoded in the JS file.
- Icons are Material Symbols Outlined: the icon name is the text inside the span.
 
## Languages and RTL
- Django i18n with EN, FR, AR, i18n_patterns, and a language switcher. In Stitch,
  the EN/FR/AR buttons and the "عربي" link both just switch language.
- <html lang dir> must follow the current language (dir="rtl" for Arabic).
- Every visible text goes inside {% trans %} or {% blocktrans %}. Translations live
  in locale/.
- Use only logical Tailwind classes: ms- me- ps- pe- start- end- text-start text-end
  border-s border-e rounded-s rounded-e. Never ml- mr- pl- pr- left- right-
  text-left text-right border-l border-r. Each Stitch page contains about 11 to 17
  of these: convert them. Flip directional arrow icons in RTL (rtl:-scale-x-100).
- Arabic must read naturally (Modern Standard Arabic). Add a comment next to any
  translation you are unsure about so it can be reviewed.
 
## Page behavior
### Riads, Hotels, Restaurants (same pattern)
- Keep the live estimate that Stitch shows, and label it "Estimated":
  riads = quantity x tier price, hotels = weekly tier price x 4 weeks (monthly),
  restaurants = a price range from covers, chapters and timeline.
- These numbers are PLACEHOLDERS from Stitch, not confirmed by BLOOM. Keep them in
  one place per page so they are easy to replace.
- The main button says "Send request" (not "Order and pay"). On click, build a
  WhatsApp message from the form values and open wa.me, exactly like the Restaurants
  page already does. Nothing is saved.
- The WhatsApp number (212642880848) lives in one place only (WHATSAPP_NUMBER in
  settings, exposed to templates). Never repeat it inside templates.
 
### Home
- "Contact" and "how it works" are sections of the Home page (#contact-concierge and
  the 3-step section). No separate Contact or How it works pages.
- The footer email form ("Inquire") stays non-functional for now.
 
### Bouquet page (individuals) — /bouquets/ and /bouquets/<slug>/
- It is a COLLECTION of six ready-made bouquets, each with a fixed price in MAD.
  Not a build-your-own-flower picker. One bouquet per order, chosen from the list.
- Flow: choose a bouquet → delivery details (date, zone, name, phone, address) →
  write the card (pick one of 3 card designs + a message, included in the price) →
  reserve on WhatsApp.
- No cart, no login. "Cart" never meant a shopping cart here: the "card" is the
  hand-written greeting card that travels with the bouquet.
- "Reserve on WhatsApp" builds one message (bouquet, price, delivery, total, date,
  name, phone, address, card design, message) and opens wa.me. Payment is by bank
  transfer (the RIB is sent in WhatsApp, never shown on the page) or cash on
  delivery. Nothing is charged and nothing is saved.
- Prices and zone fees are PLACEHOLDERS in one place only: `BOUQUETS` and
  `DELIVERY_ZONES` in pages/views.py. Gueliz = 30 MAD is confirmed; the other
  zones and all bouquet prices are invented until Nouamane sends the real list.
- The page was built from existing components (no Stitch design exists for it).
 
## Not now (do not build)
Admin panel and dashboards (later: Django admin), florist portal, CMS or automatic
translation, login and accounts, cart, real payment (CMI or PayZone later), saving
to a database, "immobilier" pages, a wedding page.
 
## Working rules
- One small task at a time. Show a plan first, then build.
- After each task: list the files you created or changed, explain in simple words,
  and tell me which command to run.
- Do not touch settings.py beyond what the task needs.
- Never run git commit or git push. I do that myself.
- Do not delete or rewrite files outside the current task.
- Logo: used only through templates/partials/logo.html. The current image is a placeholder from Stitch. The real logo is pending from Nouamane.
 