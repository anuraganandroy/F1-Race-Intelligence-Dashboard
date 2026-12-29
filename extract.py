"""
STEP 1 - extract.py
-------------------
Reads the Tableau Public embed codes (or plain links) you pasted into:

    embeds/dashboard_embed.txt
    embeds/story_embed.txt

and pulls out the important details (workbook/view name, link, preview image).
The result is saved in embeds/tableau_config.json for the next step.

Run:  python extract.py
"""

import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

BASE = Path(__file__).resolve().parent
EMBEDS = BASE / "embeds"
SOURCES = {
    "dashboard": EMBEDS / "dashboard_embed.txt",
    "story": EMBEDS / "story_embed.txt",
}
CONFIG_FILE = EMBEDS / "tableau_config.json"


def read_clean(path):
    """Read a file and drop the '#' instruction lines."""
    if not path.exists():
        return ""
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    return "\n".join(l for l in lines if not l.strip().startswith("#")).strip()


def get_param(code, key):
    """Value of <param name='key' value='...'> (single or double quotes)."""
    pattern = r"<param\s+name=['\"]%s['\"]\s+value=['\"]([^'\"]*)['\"]" % re.escape(key)
    match = re.search(pattern, code, flags=re.IGNORECASE)
    # Tableau writes '/' as &#47; inside the embed code, so decode HTML entities first
    return unquote(html.unescape(match.group(1))) if match else ""


def from_embed_code(code):
    name = get_param(code, "name")
    if not name:
        return None
    return {
        "viz_name": name,                       # e.g. WorkbookName/DashboardName
        "host_url": get_param(code, "host_url") or "https://public.tableau.com/",
        "static_image": get_param(code, "static_image"),
        "source": "embed code",
    }


def from_link(link):
    """Accepts links like
       https://public.tableau.com/views/Workbook/View
       https://public.tableau.com/app/profile/user/viz/Workbook/View
    """
    match = re.search(r"/(?:views|viz)/([^/?#\s]+)/([^/?#\s]+)", link)
    if not match:
        return None
    workbook, view = match.group(1), match.group(2)
    return {
        "viz_name": f"{workbook}/{view}",
        "host_url": "https://public.tableau.com/",
        "static_image": f"https://public.tableau.com/static/images/{workbook[:2]}/{workbook}/{view}/1.png",
        "source": "link",
    }


def main():
    config = {}
    problems = []

    for key, path in SOURCES.items():
        text = read_clean(path)
        if not text:
            problems.append(f"[{key}] {path.name} is empty. Paste your Tableau Public embed code (or link) into it.")
            continue

        info = from_embed_code(text) if "<" in text else from_link(text)
        if not info:
            problems.append(f"[{key}] Could not read {path.name}. Paste the full 'Embed Code' from Tableau Public (Share button).")
            continue

        info["view_url"] = "https://public.tableau.com/views/" + info["viz_name"]
        config[key] = info
        print(f"[{key}] OK  ->  {info['viz_name']}   (read from {info['source']})")

    if problems:
        print()
        for p in problems:
            print("PROBLEM:", p)

    if not config:
        print("\nNothing was extracted. Fix the problems above and run extract.py again.")
        sys.exit(1)

    CONFIG_FILE.write_text(json.dumps(config, indent=2), encoding="utf-8")
    print(f"\nSaved {CONFIG_FILE.relative_to(BASE)}")
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    main()
