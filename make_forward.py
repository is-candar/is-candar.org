"""Regenerate this forwarding site from a checkout of is-candar.github.io.

python3 -I make_forward.py ../is-candar.github.io
"""
import html, os, sys

SRC = os.path.join(sys.argv[1] if len(sys.argv) > 1 else "../is-candar.github.io", "docs")
OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://is-candar.github.io"
MOVED = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Moved</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{u}">
<meta http-equiv="refresh" content="0; url={u}">
<script>location.replace("{u}" + location.search + location.hash);</script>
</head><body><p>This page has moved to <a href="{u}">{u}</a>.</p></body></html>
"""
n = 0
for d, dirs, files in os.walk(SRC):
    if "index.html" not in files:
        continue
    rel = os.path.relpath(d, SRC)
    path = "/" if rel == "." else "/" + rel.replace(os.sep, "/") + "/"
    u = html.escape(SITE + path, quote=True)
    od = os.path.join(OUT, "" if rel == "." else rel)
    os.makedirs(od, exist_ok=True)
    with open(os.path.join(od, "index.html"), "w") as f:
        f.write(MOVED.format(u=u))
    n += 1
# anything else (old DokuWiki URLs, media files): same path and query on is-candar.github.io,
# whose own 404 page maps the old DokuWiki URLs to the new pages
with open(os.path.join(OUT, "404.html"), "w") as f:
    f.write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Moved</title>
<meta name="robots" content="noindex">
<script>location.replace("{SITE}" + location.pathname + location.search + location.hash);</script>
</head><body><p>This site has moved to <a href="{SITE}/">{SITE}/</a>.</p></body></html>
""")
print("moved pages:", n)
