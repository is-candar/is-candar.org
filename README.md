# is-candar.org

Forwards every page of https://is-candar.org/ to the same path on https://is-candar.github.io/ (the canonical site, repository is-candar/is-candar.github.io).
Old DokuWiki URLs (doku.php?id=..., lib/exe/fetch.php?media=...) are passed on unchanged;
the 404 page of is-candar.github.io maps them to the new pages.

After adding pages to is-candar.github.io, regenerate with `python3 -I make_forward.py ../is-candar.github.io`.
