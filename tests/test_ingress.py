"""Every page of the real (patched) viewer in Home Assistant's sidebar (ingress) and on the normal address.

Since 1.7.0 the sidebar is upstream's own support (v1.3.0, [Web_Viewer] ha_ingress = true, which generate_config.py
writes): a request from the Supervisor (172.30.32.2) with X-Ingress-Path gets that path as SCRIPT_NAME and counts as
admin. This checks that the add-on's own pages and menu items work under that prefix too (no absolute links left),
that a normal request shows no trace of the prefix, and that the normal address follows upstream's rule: without a
password it refuses, with one it asks to log in. Usage: test_ingress.py <tree> [password].
"""
import configparser
import os
import re
import sys
import tempfile

TREE = sys.argv[1]
PASSWORD = sys.argv[2] if len(sys.argv) > 2 else ""
os.chdir(TREE)
sys.path.insert(0, TREE)

work = tempfile.mkdtemp()
cfg = configparser.ConfigParser()
cfg["Bot"] = {"db_path": f"{work}/viewer.db", "bot_name": "Test|🤖"}
cfg["Web_Viewer"] = {"enabled": "true", "web_viewer_password": PASSWORD, "ha_ingress": "true"}
cfg["Channels"] = {"monitor_channels": "#test"}
with open(f"{work}/config.ini", "w") as f:
    cfg.write(f)

from modules.web_viewer.app import BotDataViewer  # noqa: E402

viewer = BotDataViewer(config_path=f"{work}/config.ini")
app = viewer.app
app.config["TESTING"] = True

PREFIX = "/api/hassio_ingress/TESTTOKEN"
HDR = {"X-Ingress-Path": PREFIX}
SUPERVISOR = {"REMOTE_ADDR": "172.30.32.2"}
OUTSIDE = {"REMOTE_ADDR": "198.51.100.50"}

pages = sorted({r.rule for r in app.url_map.iter_rules()
                if "GET" in r.methods and "<" not in r.rule
                and not r.rule.startswith(("/static", "/api/", "/socket.io", "/webui/"))
                and r.rule not in ("/logout", "/multibyte-rollout")})   # multibyte page: off by default upstream
print(f"{len(pages)} pagina's:", " ".join(pages))

ABS_ATTR = re.compile(r'(?:href|src|action)\s*=\s*["\']/(?!/)([^"\']*)', re.I)
problems, ok = [], 0

# ---- the sidebar: every page loads, as admin, with every link under the prefix
client = app.test_client()
for page in pages:
    r = client.get(page, headers=HDR, environ_base=SUPERVISOR, follow_redirects=False)
    loc = r.headers.get("Location", "")
    if r.status_code in (301, 302, 303, 307, 308):
        if loc.startswith("/") and not loc.startswith(PREFIX):
            problems.append(f"[zijbalk] {page}: redirect naar {loc} zonder voorvoegsel")
        elif "/login" in loc:
            problems.append(f"[zijbalk] {page}: vraagt om in te loggen")
        else:
            ok += 1
        continue
    if r.status_code >= 400:
        problems.append(f"[zijbalk] {page}: HTTP {r.status_code}")
        continue
    if "html" not in (r.content_type or ""):
        ok += 1
        continue
    body = r.get_data(as_text=True)
    bad = [m for m in ABS_ATTR.findall(body) if not m.startswith(PREFIX.lstrip("/"))]
    if bad:
        problems.append(f"[zijbalk] {page}: {len(bad)} absolute links, bv. /{bad[0][:60]}")
    if f'src="{PREFIX}/webui/webui.js' not in body:
        problems.append(f"[zijbalk] {page}: vertaalscripts niet onder het voorvoegsel")
    ok += 1

me = client.get("/webui/me.js", headers=HDR, environ_base=SUPERVISOR).get_data(as_text=True)
if '"ha": true' not in me or '"role": "admin"' not in me:
    problems.append(f"[zijbalk] me.js zegt niet admin: {me[:120]}")
r = client.get("/api/users", headers=HDR, environ_base=SUPERVISOR)
if r.status_code != 200:
    problems.append(f"[zijbalk] /api/users: HTTP {r.status_code} (zijbalk = admin)")

# ---- the header alone, from another address, is not the sidebar
r = app.test_client().get("/plugins", headers=HDR, environ_base=OUTSIDE, follow_redirects=False)
if r.status_code == 200:
    problems.append("ingress-header van een ander adres geeft toegang")
else:
    ok += 1

# ---- the normal address: upstream's rule
plain = app.test_client()
r = plain.get("/plugins", environ_base=OUTSIDE, follow_redirects=False)
if PASSWORD:
    if r.status_code not in (302, 303) or "/login" not in r.headers.get("Location", ""):
        problems.append(f"[gewoon] met wachtwoord: /plugins geeft {r.status_code}, verwacht doorsturen naar login")
    r = plain.post("/login", data={"password": PASSWORD}, environ_base=OUTSIDE, follow_redirects=False)
    if r.status_code not in (302, 303):
        problems.append(f"[gewoon] inloggen met het wachtwoord: HTTP {r.status_code}")
    for page in pages:
        rr = plain.get(page, environ_base=OUTSIDE, follow_redirects=False)
        if rr.status_code >= 500:
            problems.append(f"[gewoon] {page}: HTTP {rr.status_code}")
        elif "html" in (rr.content_type or "") and "hassio_ingress" in rr.get_data(as_text=True):
            problems.append(f"[gewoon] {page}: ingress-pad in een gewone pagina")
        else:
            ok += 1
else:
    if r.status_code != 403:
        problems.append(f"[gewoon] zonder wachtwoord: /plugins geeft {r.status_code}, verwacht 403 (upstream: dicht)")
    else:
        ok += 1

print(f"\n{ok} controles goed, {len(problems)} problemen")
for p in problems:
    print("  -", p)
sys.exit(1 if problems else 0)
