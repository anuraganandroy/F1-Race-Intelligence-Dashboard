"""
STEP 3 - update_html.py
-----------------------
Puts the fixed embed code into templates/index.html.

index.html has two marked places:
    <!-- DASHBOARD_EMBED_START --> ... <!-- DASHBOARD_EMBED_END -->
    <!-- STORY_EMBED_START -->     ... <!-- STORY_EMBED_END -->
Everything between the markers is replaced. A backup of index.html is saved once
as templates/index.html.bak, and you can run this script as many times as you like.

Run:  python update_html.py
"""

import re
import shutil
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
INDEX = BASE / "templates" / "index.html"
EMBEDS = BASE / "embeds"

TARGETS = {
    "DASHBOARD": EMBEDS / "dashboard_fixed.html",
    "STORY": EMBEDS / "story_fixed.html",
}


def main():
    if not INDEX.exists():
        print("templates/index.html not found. Put index.html inside a folder named 'templates'.")
        sys.exit(1)

    html = INDEX.read_text(encoding="utf-8")

    backup = INDEX.with_suffix(".html.bak")
    if not backup.exists():
        shutil.copy(INDEX, backup)
        print(f"Backup saved: {backup.relative_to(BASE)}")

    updated = 0
    for name, source in TARGETS.items():
        if not source.exists():
            print(f"[{name}] {source.name} not found - run fix_tableau_embeds.py first. Skipped.")
            continue

        start, end = f"<!-- {name}_EMBED_START -->", f"<!-- {name}_EMBED_END -->"
        pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), flags=re.DOTALL)
        if not pattern.search(html):
            print(f"[{name}] markers {start} ... {end} not found in index.html. Skipped.")
            continue

        embed = source.read_text(encoding="utf-8")
        # {% raw %} stops Flask (Jinja) from touching the embed code
        block = f"{start}\n{{% raw %}}\n{embed}\n{{% endraw %}}\n{end}"
        html = pattern.sub(lambda m: block, html)
        print(f"[{name}] embed inserted into index.html")
        updated += 1

    if updated == 0:
        sys.exit(1)

    INDEX.write_text(html, encoding="utf-8")
    print("\nDone. Restart  python app.py  (or just refresh the browser) to see the dashboard and story.")


if __name__ == "__main__":
    main()
