"""uitslag / programma / stand (GitHub issue #8): names, team lookup, lines and texts, with made-up ESPN data
(no network). Usage: test_sport_results.py <simulated tree>."""
import asyncio
import configparser
import json
import logging
import os
import pathlib
import re
import sys
import time
import types
from datetime import datetime, timedelta, timezone

TREE = sys.argv[1] if len(sys.argv) > 1 else os.environ["SIM_TREE"]
TESTS = pathlib.Path(__file__).resolve().parent
LOCAL = TESTS.parent / "meshcore-bot" / "local_shared" / "local_translations"
os.chdir(TREE)
sys.path.insert(0, TREE)
fails = []


def check(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


from modules import sport_results as S  # noqa: E402

NOW = time.time()


def iso(days):
    return datetime.fromtimestamp(NOW + days * 86400, tz=timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def ev(days, home, away, state, hs=None, as_=None, league=None, home_id="1", away_id="2"):
    e = {"date": iso(days), "competitions": [{"status": {"type": {"state": state, "completed": state == "post",
                                                                   "shortDetail": "FT"}, "displayClock": "62'"},
                                                "competitors": [
                                                    {"homeAway": "home", "score": hs,
                                                     "team": {"id": home_id, "abbreviation": home, "shortDisplayName": home.title()}},
                                                    {"homeAway": "away", "score": as_,
                                                     "team": {"id": away_id, "abbreviation": away, "shortDisplayName": away.title()}}]}]}
    if league:
        e["league"] = {"name": league}
    return e


def teams(*rows):
    return {"sports": [{"leagues": [{"teams": [{"team": {"id": i, "displayName": n, "shortDisplayName": n.split()[0],
                                                          "abbreviation": a, "location": n, "name": nick}}
                                               for i, n, a, nick in rows]}]}]}


FAKE = {
    "/soccer/ned.1/teams": teams(("148", "PSV Eindhoven", "PSV", "PSV Eindhoven"), ("139", "Ajax Amsterdam", "AJA", "Ajax")),
    "/soccer/ned.w.1/teams": teams(("9148", "PSV Eindhoven", "PSV", "PSV Eindhoven")),
    "/football/college-football/teams": teams(("204", "Oregon State Beavers", "ORST", "Beavers"),
                                              ("132", "Bemidji State Beavers", "BST", "Beavers"),
                                              ("2", "Auburn Tigers", "AUB", "Tigers"), ("228", "Clemson Tigers", "CLEM", "Tigers")),
    "/basketball/mens-college-basketball/teams": teams(("204", "Oregon State Beavers", "ORST", "Beavers")),
    "/soccer/ned.1/scoreboard": {"events": [ev(-1, "PSV", "AJA", "post", "3", "1", home_id="148", away_id="139"),
                                            ev(0, "FEY", "AZ", "in", "1", "0")]},
    "/soccer/all/teams/148/schedule?fixture=true": {"events": [ev(2, "PSV", "ATM", "pre", league="UEFA Champions League", home_id="148"),
                                                               ev(5, "TEL", "PSV", "pre", league="Dutch Eredivisie", away_id="148")]},
    "/soccer/all/teams/148/schedule": {"events": [ev(-1, "PSV", "AJA", "post", {"value": 3.0, "displayValue": "3"},
                                                     {"value": 1.0, "displayValue": "1"}, league="Dutch Eredivisie", home_id="148")]},
}
STAND = {"children": [{"abbreviation": "AFC", "standings": {"entries": [
    {"team": {"id": "10", "abbreviation": "TEN"}, "stats": [{"name": "playoffSeed", "displayValue": "14"}, {"name": "overall", "displayValue": "2-10"}]},
    {"team": {"id": "11", "abbreviation": "BUF"}, "stats": [{"name": "playoffSeed", "displayValue": "1"}, {"name": "overall", "displayValue": "10-2"}]}]}}]}
ERE = {"children": [{"name": "Eredivisie", "standings": {"entries": [
    {"team": {"id": str(i), "abbreviation": a}, "stats": [{"name": "rank", "displayValue": str(r)}, {"name": "points", "displayValue": str(p)},
                                                          {"name": "gamesPlayed", "displayValue": "15"}]}
    for i, a, r, p in (("148", "PSV", 1, 35), ("139", "AJA", 2, 32), ("1", "TWE", 3, 30), ("2", "HEE", 4, 30))]}}]}
CFB = {"children": [{"abbreviation": "pac12", "standings": {"entries": [
    {"team": {"id": "204", "abbreviation": "ORST"}, "stats": [{"name": "overall", "displayValue": "7-5"}, {"name": "rank", "displayValue": "4"}]}]}}]}


async def fake_get(self, url, ttl):
    if "/standings" in url:
        return STAND if "/nfl/" in url else ERE if "/ned.1/" in url else CFB if "college-football" in url else None
    if url.endswith("/rankings"):
        return {"rankings": [{"name": "Playoff", "ranks": []},
                             {"name": "AP Top 25", "shortName": "AP Poll",
                              "ranks": [{"current": 1, "team": {"id": "61", "abbreviation": "UGA"}}]}]}
    for key, value in FAKE.items():
        if url.split("/sports", 1)[1].split("?limit")[0] == key or url.endswith(key):
            return value
    return {"events": []} if "scoreboard" in url else None
S.Espn.get = fake_get


def translator(lang):
    data = json.load(open(LOCAL / f"{lang}.json", encoding="utf-8"))

    def t(key, **kw):
        node = data
        for part in key.split("."):
            node = node[part]
        return node.format(**kw) if kw else node
    return t


def cmd(lang="nl", card=None):
    cfg = configparser.ConfigParser()
    cfg["Bot"] = {"timezone": "Europe/Amsterdam"}
    if card is not None:
        cfg["Sport_Results"] = card
    return types.SimpleNamespace(translate=translator(lang), bot=types.SimpleNamespace(config=cfg), logger=logging.getLogger("t"))


def run(mode, query, c=None, channel=None):
    return asyncio.run(S.answer(c or cmd(), mode, query, channel))


only_nl_ncaa = {"group_europe": "false", "group_uefa": "false", "group_usa": "false"}
# ---- names and lookup
check(S.competition_for("Eredivisie", S.enabled_codes(cmd().bot.config)) == "ned.1", "competitie op naam")
check(S.competition_for("clasificación", ["ned.1"]) is None and S.norm("Clasificación") == "clasificacion", "accenten weg bij vergelijken")
check(S.split_competition("psv vrouwen eredivisie", ["ned.1", "ned.w.1"]) == ("psv", ["ned.w.1"]), "langste competitienaam wint")
check(len(S.enabled_codes(cmd(card={"group_usa": "false", "group_ncaa": "false"}).bot.config)) == 20, "groepen uit op de kaart")
c = cmd(card=only_nl_ncaa)
kind, team = asyncio.run(S.resolve(S.ESPN, "psv", S.enabled_codes(c.bot.config)))
check(kind == "team" and team["code"] == "ned.1", "zelfde naam bij mannen en vrouwen: de eerste competitie (heren)")
kind, team = asyncio.run(S.resolve(S.ESPN, "beavers", S.enabled_codes(c.bot.config)))
check(kind == "team" and team["id"] == "204" and team["code"] == "college-football",
      f"college: hoogste divisie, daarna de eerste competitie ({kind}, {team})")
kind, names = asyncio.run(S.resolve(S.ESPN, "tigers", S.enabled_codes(c.bot.config)))
check(kind == "many" and names == ["Auburn Tigers", "Clemson Tigers"], f"meerdere teams: opties ({names})")
check(asyncio.run(S.resolve(S.ESPN, "xyzzy", ["ned.1"]))[0] == "none", "onbekend")

# ---- replies (nl)
out = run("result", "eredivisie", c)[0]
check(out.startswith("⚽ Eredivisie ") and "PSV 3-1 AJA" in out and "LIVE 62' FEY 1-0 AZ" in out, f"uitslag competitie met live ({out})")
out = run("result", "psv", c)[0]
check("⚽ Eredivisie" in out and "Psv 3-1 Aja" in out, f"uitslag team, eigen competitienaam ({out})")
out = run("fixtures", "psv", c)[0]
check(out.startswith("⚽ PSV:") and "PSV-ATM (CL)" in out and "TEL-PSV (ERE)" in out, f"programma team, alle competities ({out})")
out = run("standings", "eredivisie", c)[0]
check(out == "⚽ Eredivisie: 1 PSV 35 · 2 AJA 32 · 3 TWE 30 · 4 HEE 30", f"stand competitie ({out})")
out = run("standings", "ajax", c)[0]
check(out == "⚽ Eredivisie: 1 PSV 35 · 2 AJA 32 (15 gesp.) · 3 TWE 30", f"stand team met buren ({out})")
out = run("standings", "oregon state", c)[0]
check("AP Poll: niet in de top 25" in out and "pac12: 4. (7-5)" in out, f"stand college-team ({out})")
out = run("standings", "nfl", cmd(card={"group_ncaa": "false"}))[0]
check(out.startswith("🏈 NFL: AFC: 1 BUF 10-2") or "BUF 10-2 · " in out, f"NFL: volgorde op plaatsing ({out})")
check(run("result", "xyzzy", c)[0] == "Geen team of competitie gevonden voor 'xyzzy'.", "niet gevonden")
check(run("result", "", c)[0].startswith("Gebruik: uitslag"), "zonder iets en zonder kaartteams: uitleg")
c2 = cmd(card=dict(only_nl_ncaa, teams="eredivisie", channel_teams="#psv=psv"))
check(run("standings", "", c2)[0].startswith("⚽ Eredivisie: 1 PSV"), "zonder iets: de teams van de kaart")
check("PSV-ATM" in run("fixtures", "", c2, "#psv")[0], "zonder iets in een kanaal met eigen team")

# ---- other languages: weekday and date order
for lang, piece in (("en", "Sat"), ("de", "."), ("es", "/")):
    w = S.Words(translator(lang), timezone.utc)
    sat = datetime(2026, 12, 12, 15, 0, tzinfo=timezone.utc).timestamp()
    check(piece in w.date(sat), f"datum in {lang}: {w.date(sat)}")
check(S.Words(translator("en"), timezone.utc).date(datetime(2026, 12, 12, tzinfo=timezone.utc).timestamp()) == "Sat 12/12",
      "Engels: maand/dag")
check(S.Words(translator("de"), timezone.utc).date(datetime(2026, 11, 22, tzinfo=timezone.utc).timestamp()) == "So 22.11.",
      "Duits: 22.11.")

# ---- texts: every language has every key, placeholders match, help fits
keys = None
for lang in ("nl", "en", "de", "fr", "da", "es"):
    texts = json.load(open(LOCAL / f"{lang}.json", encoding="utf-8"))["commands"]["sportres"]
    keys = keys or set(texts)
    check(set(texts) == keys, f"{lang}: alle sport-teksten")
    check(all(len(texts[k].encode()) <= 130 for k in texts if k.startswith("help")), f"{lang}: help past in een bericht")
    check(len(texts["days"].split(",")) == 7, f"{lang}: zeven dagnamen")

# ---- command words: no clash with any other command of the bot
words = {}
for f in sorted(pathlib.Path(TREE, "modules", "commands").glob("*_command.py")):
    m = re.search(r"^\s+keywords\s*=\s*\[([^\]]*)\]", f.read_text(encoding="utf-8"), re.M)
    if m:
        for k in re.findall(r"['\"]([^'\"]+)['\"]", m.group(1)):
            words.setdefault(k.lower(), set()).add(f.stem)
ours = {"uitslag_command", "programma_command", "stand_command"}
clash = {k: v for k, v in words.items() if v & ours and v - ours}
check(not clash, f"geen commandowoord dubbel ({clash})")
check({"uitslag", "result", "resultado", "programma", "calendario", "stand", "clasificacion"} <= set(words),
      "alle namen geladen, ook Spaans")

print(f"\n{len(fails)} fouten")
sys.exit(1 if fails else 0)
