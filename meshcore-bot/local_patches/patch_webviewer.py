#!/usr/bin/env python3
"""Source patches applied to the vendored meshcore-bot web viewer.

Runs once during the Docker build, right after `git clone`, against the
freshly cloned source tree (cwd = WORKDIR, i.e. /opt/meshcore-bot). Each
patch is an exact string replacement that asserts its anchor text exists
exactly once — if a future upstream release changes the code around it,
the build fails loudly here instead of silently leaving the bug in place
(or silently no-op'ing the patch).
"""
import pathlib
import sys

ROOT = pathlib.Path.cwd()


def patch(path: str, old: str, new: str) -> None:
    p = ROOT / path
    text = p.read_text()
    count = text.count(old)
    if count != 1:
        sys.exit(
            f"PATCH FAILED - anchor text found {count} time(s) in {path} "
            f"(expected 1; upstream code likely changed):\n{old!r}"
        )
    p.write_text(text.replace(old, new))
    print(f"Patched {path}")


# 1. (vervallen in upstream v1.1.0) /api/maintenance/backup_now gaf altijd 503 omdat de webviewer
#    een apart proces is zonder bot.scheduler. Upstream maakt vanaf v1.1.0 zelf een
#    MaintenanceRunner aan in de viewer (app.py, self._maintenance_runner), dus onze
#    eigen backup-code is niet meer nodig.

# 2. (vervallen in 1.7.0, besluit gebruiker 2026-12-08) Esri-kaart op de Mesh-pagina: upstream v1.3.0 heeft een
#    eigen donkere kaart (OpenFreeMap, MapLibre) en overdag OpenStreetMap; die gebruiken we nu, dus ook geen
#    extra CSP-host meer.

# 3. `X-Frame-Options: SAMEORIGIN` blocks HA's "Webpagina"/panel_iframe
#    sidebar shortcut from rendering this app: that panel embeds the URL in
#    an <iframe> served from HA Core's own origin (host:8123), a different
#    origin than the webviewer's (host:8081), so SAMEORIGIN makes the browser
#    refuse to render it - same result for any host in the iframe URL, LAN IP
#    or 127.0.0.1, since the origin never matches. Dropped entirely rather
#    than allow-listing a specific origin via CSP frame-ancestors, since
#    there's no single fixed HA origin to allow-list here (LAN IP, .local
#    hostname, remote/VPN URL can all load the same dashboard). Acceptable
#    given this add-on already sits behind host_network (LAN-only) plus its
#    own webviewer_password.
patch(
    "modules/web_viewer/app.py",
    """            response.headers['X-Content-Type-Options'] = 'nosniff'
            response.headers['X-Frame-Options'] = 'SAMEORIGIN'
            response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'""",
    """            response.headers['X-Content-Type-Options'] = 'nosniff'
            response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'""",
)
