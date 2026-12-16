"""Write locale/<lang>/LC_MESSAGES/django.po from the JSON dictionaries and
compile the .mo files. No gettext binaries needed (polib does the compiling).

Usage: venv\\Scripts\\python.exe scripts\\build_locale.py
"""
import glob
import json
import os

import polib

from extract_messages import ROOT, collect

LANGS = {
    "fr": "French",
    "ar": "Arabic",
}

HEADER = (
    "Language: {name}\n"
    "MIME-Version: 1.0\n"
    "Content-Type: text/plain; charset=UTF-8\n"
    "Content-Transfer-Encoding: 8bit\n"
    "Plural-Forms: nplurals=2; plural=(n > 1);\n"
)


def load(lang):
    merged = {}
    paths = sorted(glob.glob(os.path.join(ROOT, "locale", lang + "*.json")))
    for path in paths:
        with open(path, encoding="utf-8") as handle:
            merged.update(json.load(handle))
    return merged, paths


def build(lang):
    source = collect()
    translations, paths = load(lang)
    po = polib.POFile()
    po.metadata = {
        "Project-Id-Version": "BLOOM",
        "Language": HEADER.format(name=LANGS[lang]).split("\n")[0].split(": ")[1],
        "MIME-Version": "1.0",
        "Content-Type": "text/plain; charset=UTF-8",
        "Content-Transfer-Encoding": "8bit",
        "Plural-Forms": "nplurals=2; plural=(n > 1);",
    }
    missing = []
    for msgid, refs in source.items():
        entry = polib.POEntry(msgid=msgid, msgstr=translations.get(msgid, ""))
        entry.occurrences = [(ref, "") for ref in refs]
        if "%(" in msgid:
            entry.flags.append("python-format")
        if not entry.msgstr:
            missing.append(msgid)
        po.append(entry)
    target = os.path.join(ROOT, "locale", lang, "LC_MESSAGES")
    os.makedirs(target, exist_ok=True)
    po_path = os.path.join(target, "django.po")
    po.save(po_path)
    po.save_as_mofile(os.path.join(target, "django.mo"))
    print(
        lang,
        "| files:",
        ", ".join(os.path.basename(p) for p in paths),
        "| strings:",
        len(source),
        "| missing:",
        len(missing),
    )
    for msgid in missing[:10]:
        print("   missing:", msgid)


if __name__ == "__main__":
    import sys

    wanted = sys.argv[1:] or list(LANGS)
    for code in wanted:
        build(code)
