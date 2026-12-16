"""Export the whole site as plain HTML files for Cloudflare Pages.

What it does:
  1. builds the Tailwind CSS and compiles the FR / AR translations
  2. renders every page in English, French and Arabic with Django's test client
  3. copies assets/ to dist/static/
  4. writes 404.html and checks that every internal link points to a real file

Usage:
    venv\\Scripts\\python.exe scripts\\export_static.py
    venv\\Scripts\\python.exe scripts\\export_static.py --skip-build
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
LANG_PREFIX = {"en": "", "fr": "/fr", "ar": "/ar"}


def run(command):
    print(">", " ".join(str(part) for part in command))
    subprocess.run(command, cwd=ROOT, check=True)


def build_assets():
    run([sys.executable, "manage.py", "tailwind", "build"])
    run([sys.executable, "scripts/build_locale.py"])


def setup_django():
    sys.path.insert(0, str(ROOT))
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    import django

    django.setup()


def output_file(url_path):
    rel = url_path.strip("/")
    if not rel:
        return DIST / "index.html"
    return DIST / rel / "index.html"


def export_pages():
    from django.test import Client, override_settings
    from pages.views import BOUQUETS

    page_paths = [
        "/",
        "/riads/",
        "/hotels/",
        "/restaurants/",
        "/bouquets/",
    ] + ["/bouquets/{}/".format(bouquet["slug"]) for bouquet in BOUQUETS]

    exported = []
    with override_settings(DEBUG=False, ALLOWED_HOSTS=["testserver"]):
        client = Client(raise_request_exception=False)
        for code, prefix in LANG_PREFIX.items():
            for path in page_paths:
                url = prefix + path
                response = client.get(url)
                if response.status_code != 200:
                    raise SystemExit(
                        "{} returned HTTP {}".format(url, response.status_code)
                    )
                html = response.content.decode("utf-8")
                if 'lang="{}"'.format(code) not in html:
                    raise SystemExit("{} is not in language {}".format(url, code))
                target = output_file(url)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(html, encoding="utf-8", newline="\n")
                exported.append(url)
                print("  {:<42} -> {}".format(url, target.relative_to(ROOT)))

        # 404.html at the site root (Cloudflare Pages uses it for unknown URLs).
        response = client.get("/bouquets/this-page-does-not-exist/")
        if response.status_code != 404:
            raise SystemExit("404 page check failed: HTTP {}".format(response.status_code))
        html = response.content.decode("utf-8")
        if "Page Not Found" not in html:
            raise SystemExit("templates/404.html was not used for the 404 page")
        (DIST / "404.html").write_text(html, encoding="utf-8", newline="\n")
        print("  {:<42} -> {}".format("/404.html", "dist/404.html"))

    return exported


def copy_static():
    shutil.copytree(ROOT / "assets", DIST / "static")


def check_site(exported):
    """Fail the build if a page links to a page or file that was not exported."""
    pages = set(exported)
    problems = []
    link_re = re.compile(r'(?:href|src)="(/[^"]*)"')

    html_files = sorted(DIST.rglob("*.html"))
    for html_file in html_files:
        html = html_file.read_text(encoding="utf-8")
        if "{{" in html or "{%" in html:
            problems.append("{}: unrendered template tag".format(html_file))
        for raw in link_re.findall(html):
            parsed = urlsplit(raw)
            path = parsed.path
            if not path:
                continue
            if path.startswith("/static/"):
                target = DIST / path.lstrip("/")
                if not target.is_file():
                    problems.append("{}: missing asset {}".format(html_file, path))
            elif path.endswith("/") or path.endswith(".html"):
                if path not in pages and html_file.name != "404.html":
                    # Anchor-only links to the current page are fine.
                    if path != "/":
                        problems.append("{}: broken page link {}".format(html_file, path))
            elif not path.endswith((".xml", ".txt", ".ico", ".png", ".svg")):
                problems.append("{}: unknown link {}".format(html_file, path))

    if problems:
        for problem in problems[:30]:
            print("  PROBLEM:", problem)
        raise SystemExit("Static export check failed ({} problems)".format(len(problems)))

    css_files = list((DIST / "static" / "css").glob("*.css"))
    if not css_files:
        raise SystemExit("No CSS file found in dist/static/css")
    print(
        "Checked {} HTML files, {} pages, {} static files: all links resolve.".format(
            len(html_files),
            len(pages),
            sum(1 for item in (DIST / "static").rglob("*") if item.is_file()),
        )
    )


def main():
    skip_build = "--skip-build" in sys.argv
    if not skip_build:
        build_assets()
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    setup_django()
    print("Exporting pages...")
    exported = export_pages()
    copy_static()
    check_site(exported)
    print("\nDone. Static site is in: {}".format(DIST))


if __name__ == "__main__":
    main()
