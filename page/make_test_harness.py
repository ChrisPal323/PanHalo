#!/usr/bin/env python3
"""Wrap the page fragment in a minimal skeleton for local testing.

The hosting surface adds its own <!doctype html><html><head>...</head><body> around the fragment;
this script imitates that (charset, viewport with viewport-fit=cover, the small reset with the
safe-area padding on :root) so the page can be opened from a local web server:

    python3 /home/user/panhalo/page/make_test_harness.py
    cd /home/user/panhalo/page && python3 -m http.server 8811
    open http://localhost:8811/test_harness.html            (system theme)
         http://localhost:8811/test_harness.html?theme=dark (data-theme="dark" on the root)
         http://localhost:8811/test_harness.html?theme=light

fetch() needs http, so the page will not load its assets from file://.
"""
import os

PAGE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(PAGE, "panhalo_v2_design_review.html")
OUT = os.path.join(PAGE, "test_harness.html")

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>
:root { color-scheme: light; padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }
body { margin: 0; font: 14px system-ui, sans-serif; }
img { max-width: 100%; }
[hidden] { display: none !important; }
</style>
<script>
/* test only: ?theme=dark or ?theme=light sets data-theme on the root, as the host's theme toggle does */
(function () { var t = new URLSearchParams(location.search).get('theme'); if (t) document.documentElement.setAttribute('data-theme', t); })();
</script>
</head>
<body>
"""
TAIL = "\n</body>\n</html>\n"


def main():
    frag = open(SRC, encoding="utf-8").read()
    low = frag.lower()
    for bad in ("<!doctype", "<html", "<head>", "<body"):
        if bad in low:
            raise SystemExit("the fragment must not contain %s" % bad)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(HEAD + frag + TAIL)
    print("wrote %s (%d bytes of page)" % (OUT, len(frag.encode("utf-8"))))


if __name__ == "__main__":
    main()
