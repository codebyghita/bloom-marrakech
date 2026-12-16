"""Collect every translatable string from templates and views.

This project has no gettext binaries on Windows, so we extract the msgids
ourselves. Run scripts/build_locale.py to write and compile the .po/.mo files.
"""
import ast
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TRANS_RE = re.compile(r"{%\s*trans\s+(?:\"([^\"]*)\"|'([^']*)')\s*%}")
BLOCK_RE = re.compile(r"{%\s*blocktrans([^%]*)%}(.*?){%\s*endblocktrans\s*%}", re.S)
VAR_RE = re.compile(r"{{\s*(\w+)\s*}}")


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def django_msgid(text):
    """Django's {% trans %} doubles every % before looking the string up.

    Variable.resolve() does `msgid = value.replace("%", "%%")`, so the catalog
    entry for {% trans "100% Marrakech Flora" %} is stored as
    "100%% Marrakech Flora". The translation must double its % the same way:
    Django then turns "%%" back into "%" when it renders.
    """
    return text.replace("%", "%%")


def template_strings():
    found = {}
    paths = sorted(
        glob.glob(os.path.join(ROOT, "templates", "**", "*.html"), recursive=True)
    )
    for path in paths:
        rel = os.path.relpath(path, ROOT).replace("\\", "/")
        source = open(path, encoding="utf-8").read()
        for match in TRANS_RE.finditer(source):
            msgid = match.group(1) if match.group(1) is not None else match.group(2)
            found.setdefault(django_msgid(msgid), []).append(rel)
        for match in BLOCK_RE.finditer(source):
            body = clean(match.group(2))
            body = VAR_RE.sub(lambda m: "%(" + m.group(1) + ")s", body)
            # blocktrans formats with %(...)s itself, so it is NOT doubled.
            found.setdefault(body, []).append(rel)
    return found


def python_strings():
    found = {}
    paths = sorted(glob.glob(os.path.join(ROOT, "pages", "*.py")))
    for path in paths:
        rel = os.path.relpath(path, ROOT).replace("\\", "/")
        tree = ast.parse(open(path, encoding="utf-8").read())
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "_"
                and node.args
            ):
                try:
                    value = ast.literal_eval(node.args[0])
                except Exception:
                    continue
                if isinstance(value, str):
                    found.setdefault(value, []).append(rel)
    return found


def collect():
    found = template_strings()
    for msgid, refs in python_strings().items():
        found.setdefault(msgid, []).extend(refs)
    return {key: sorted(set(value)) for key, value in sorted(found.items())}


if __name__ == "__main__":
    data = collect()
    print(len(data), "strings")
    for msgid in data:
        print(msgid)
