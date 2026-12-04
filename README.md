# is-candar.org

Forwards every page of https://is-candar.org/ to the same path on https://is-candar.github.io/ (the canonical site, repository is-candar/is-candar.github.io).
Old DokuWiki URLs (doku.php?id=..., lib/exe/fetch.php?media=...) are passed on unchanged;
the 404 page of is-candar.github.io maps them to the new pages.

After adding pages to is-candar.github.io, regenerate with `python3 -I make_forward.py ../is-candar.github.io`.

## Fallback: forwarding from valueserver

If GitHub Pages cannot issue a certificate for is-candar.org, point the DNS of is-candar.org
(and www) to valueserver (157.7.184.15), whose certificate for is-candar.org is valid,
and replace the `.htaccess` in its document root with `valueserver.htaccess` of this repository
(keep the old one as a backup). Then remove the custom domain from the Pages settings of this repository.
