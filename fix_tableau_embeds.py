"""
STEP 2 - fix_tableau_embeds.py
------------------------------
Takes the details saved by extract.py and builds clean, responsive Tableau Public
embed HTML (full width, correct height, loads the Tableau JavaScript API).

The original embed code from Tableau has a fixed size and often gets cut off on a
web page - this script fixes that.

Output:
    embeds/dashboard_fixed.html
    embeds/story_fixed.html

Run:  python fix_tableau_embeds.py
Optional:  python fix_tableau_embeds.py --dashboard-ratio 0.567 --story-ratio 0.62
           (ratio = height / width of your dashboard or story.
            Dashboard 1500 x 850  ->  850 / 1500 = 0.567)
"""

import argparse
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
EMBEDS = BASE / "embeds"
CONFIG_FILE = EMBEDS / "tableau_config.json"

TEMPLATE = """<div class='tableauPlaceholder' id='__ID__' style='position: relative; width: 100%;'>
  __NOSCRIPT__
  <object class='tableauViz' style='display:none;'>
    <param name='host_url' value='__HOST__' />
    <param name='embed_code_version' value='3' />
    <param name='site_root' value='' />
    <param name='name' value='__NAME__' />
    <param name='tabs' value='no' />
    <param name='toolbar' value='yes' />
    __STATIC__
    <param name='animate_transition' value='yes' />
    <param name='display_static_image' value='__SHOW_STATIC__' />
    <param name='display_spinner' value='yes' />
    <param name='display_overlay' value='yes' />
    <param name='display_count' value='yes' />
    <param name='language' value='en-US' />
  </object>
</div>
<script type='text/javascript'>
  (function () {
    var divElement = document.getElementById('__ID__');
    var vizElement = divElement.getElementsByTagName('object')[0];
    var width = divElement.offsetWidth;
    vizElement.style.width = '100%';
    vizElement.style.height = Math.max(__MIN_H__, Math.round(width * __RATIO__)) + 'px';
    var scriptElement = document.createElement('script');
    scriptElement.src = 'https://public.tableau.com/javascripts/api/viz_v1.js';
    vizElement.parentNode.insertBefore(scriptElement, vizElement);
  })();
</script>
"""


def build_embed(key, info, ratio, min_height):
    static = info.get("static_image", "")
    noscript = (
        "<noscript><a href='%s'><img alt='Tableau %s' src='%s' style='border: none' /></a></noscript>"
        % (info["view_url"], key, static)
        if static
        else ""
    )
    static_param = "<param name='static_image' value='%s' />" % static if static else ""
    host = info.get("host_url") or "https://public.tableau.com/"
    host = host.replace(":", "%3A").replace("/", "%2F")  # Tableau expects it URL-encoded

    html = TEMPLATE
    replacements = {
        "__ID__": "viz_" + key,
        "__NOSCRIPT__": noscript,
        "__HOST__": host,
        "__NAME__": info["viz_name"],
        "__STATIC__": static_param,
        "__SHOW_STATIC__": "yes" if static else "no",
        "__MIN_H__": str(min_height),
        "__RATIO__": str(ratio),
    }
    for old, new in replacements.items():
        html = html.replace(old, new)
    return html


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dashboard-ratio", type=float, default=0.567, help="height/width of the dashboard (1500x850 = 0.567)")
    parser.add_argument("--story-ratio", type=float, default=0.62, help="height/width of the story")
    args = parser.parse_args()

    if not CONFIG_FILE.exists():
        print("embeds/tableau_config.json not found. Run  python extract.py  first.")
        sys.exit(1)

    config = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    settings = {
        "dashboard": (args.dashboard_ratio, 520),
        "story": (args.story_ratio, 560),
    }

    made = 0
    for key, (ratio, min_h) in settings.items():
        if key not in config:
            print(f"[{key}] skipped - not found in tableau_config.json")
            continue
        out = EMBEDS / f"{key}_fixed.html"
        out.write_text(build_embed(key, config[key], ratio, min_h), encoding="utf-8")
        print(f"[{key}] saved {out.relative_to(BASE)}")
        made += 1

    if made == 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
