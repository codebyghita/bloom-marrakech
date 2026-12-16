"""Quick check: every page answers 200 in each language, direction is right,
and no English leftovers remain in the navigation."""
import re
import urllib.request

PATHS = ["/", "/riads/", "/hotels/", "/restaurants/", "/bouquets/",
         "/bouquets/coral-atelier/", "/bouquets/pampas-olive/"]
NAV = ["Home", "Riads", "Hotels", "Restaurants", "Bouquets", "Contact"]

for lang in ["en", "fr", "ar"]:
    prefix = "" if lang == "en" else "/" + lang
    for path in PATHS:
        url = "http://127.0.0.1:8000" + prefix + path
        body = urllib.request.urlopen(url).read().decode("utf-8")
        direction = re.search(r'<html[^>]*dir="(\w+)"', body).group(1)
        leftovers = sorted({m for m in NAV if re.search(">\\s*" + m + "\\s*<", body)})
        print(lang, path.ljust(28), len(body), "dir=" + direction,
              "english-left=" + str(leftovers))
