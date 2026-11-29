"""Write docs/index.html: the viewer as one self-contained page with a panel run's data inlined.

Usage: python3 scripts/build_viewer_html.py runs/panel_v0.1.yaml

Opens straight from disk, and serves as-is from GitHub Pages (Settings → Pages → branch main, folder /docs).
Only the two small rendering libraries (marked, DOMPurify) load from cdnjs, so it needs a connection.
"""
import json
import sys

from build_viewer_data import build
from render_questions_md import ROOT

HEAD = ('<!doctype html>\n<html lang="en">\n<head>\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n')


def main() -> None:
    data = json.dumps(build(sys.argv[1]), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = (ROOT / "viewer" / "index.html").read_text()
    out = ROOT / "docs" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(HEAD + page.replace("<script>\n", f'<script id="viewer-data" type="application/json">{data}</script>\n<script>\n', 1)
                   + "\n</html>\n")
    print(f"wrote {out} ({out.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
