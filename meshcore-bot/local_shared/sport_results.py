"""Sport results, fixtures and standings for the commands uitslag / programma / stand (GitHub issue #8).

The three commands (local_commands/uitslag_command.py, programma_command.py, stand_command.py) share this module:

- COMPETITIONS: the competitions the bot knows (ESPN code, sport, name, what people type), grouped so a card can switch
  a whole group on or off (Netherlands, Europe, UEFA/FIFA, USA, NCAA).
- Espn: reads ESPN's public site API (the same one upstream's `sports` command uses, no key) with a small cache:
  team lists a day, standings 30 minutes, schedules 10 minutes, scoreboards 2 minutes.
- resolve(): what someone typed -> a competition, one team, several teams (the bot lists them) or nothing.
  Football clubs have one ESPN id across competitions; college teams are many (all divisions), so a name that matches
  several prefers the teams of the top division (the ones in the standings) before asking which one.
- format_*(): the reply lines, in the bot's language (weekday names and date order from the translations).

Nothing here sends anything over the radio; the commands do that with send_response.
"""
from __future__ import annotations

import asyncio
import time
import unicodedata
from datetime import datetime, timedelta, timezone
from typing import Any, Optional

import aiohttp

SITE = "https://site.api.espn.com/apis/site/v2/sports"
STANDINGS = "https://site.api.espn.com/apis/v2/sports"

# code, sport, name, short tag, group, what people type
COMPETITIONS = [
    ("ned.1", "soccer", "Eredivisie", "ERE", "nl", ["eredivisie"]),
    ("ned.2", "soccer", "Keuken Kampioen Divisie", "KKD", "nl", ["kkd", "eerste divisie", "keuken kampioen divisie"]),
    ("ned.cup", "soccer", "KNVB Beker", "KNVB", "nl", ["knvb beker", "knvb", "beker"]),
    ("ned.w.1", "soccer", "Vrouwen Eredivisie", "VE", "nl", ["vrouwen eredivisie"]),
    ("eng.1", "soccer", "Premier League", "EPL", "europe", ["epl", "premier league"]),
    ("esp.1", "soccer", "LaLiga", "LL", "europe", ["laliga", "la liga"]),
    ("esp.2", "soccer", "LaLiga 2", "LL2", "europe", ["segunda", "laliga2", "laliga 2"]),
    ("esp.copa_del_rey", "soccer", "Copa del Rey", "CDR", "europe", ["copa del rey"]),
    ("ger.1", "soccer", "Bundesliga", "BL", "europe", ["bundesliga"]),
    ("ita.1", "soccer", "Serie A", "SA", "europe", ["serie a"]),
    ("fra.1", "soccer", "Ligue 1", "L1", "europe", ["ligue 1"]),
    ("bel.1", "soccer", "Jupiler Pro League", "JPL", "europe", ["jupiler", "pro league", "jupiler pro league"]),
    ("den.1", "soccer", "Superliga", "SL", "europe", ["superliga"]),
    ("por.1", "soccer", "Liga Portugal", "LP", "europe", ["liga portugal"]),
    ("uefa.champions", "soccer", "Champions League", "CL", "uefa", ["cl", "champions league"]),
    ("uefa.europa", "soccer", "Europa League", "EL", "uefa", ["el", "europa league"]),
    ("uefa.europa.conf", "soccer", "Conference League", "ECL", "uefa", ["ecl", "conference league"]),
    ("uefa.nations", "soccer", "Nations League", "NL", "uefa", ["nations league"]),
    ("uefa.euro", "soccer", "EURO", "EURO", "uefa", ["ek", "euro"]),
    ("fifa.world", "soccer", "World Cup", "WC", "uefa", ["wk", "world cup"]),
    ("usa.1", "soccer", "MLS", "MLS", "usa", ["mls"]),
    ("usa.nwsl", "soccer", "NWSL", "NWSL", "usa", ["nwsl"]),
    ("nfl", "football", "NFL", "NFL", "usa", ["nfl"]),
    ("cfl", "football", "CFL", "CFL", "usa", ["cfl"]),
    ("nba", "basketball", "NBA", "NBA", "usa", ["nba"]),
    ("wnba", "basketball", "WNBA", "WNBA", "usa", ["wnba"]),
    ("mlb", "baseball", "MLB", "MLB", "usa", ["mlb"]),
    ("nhl", "hockey", "NHL", "NHL", "usa", ["nhl"]),
    ("college-football", "football", "College Football", "NCAAF", "ncaa", ["ncaaf", "college football", "cfb"]),
    ("mens-college-basketball", "basketball", "College Basketball", "NCAAB", "ncaa",
     ["ncaab", "college basketball", "cbb"]),
    ("womens-college-basketball", "basketball", "Women's College Basketball", "NCAAW", "ncaa", ["ncaaw"]),
]
BY_CODE = {c[0]: c for c in COMPETITIONS}
GROUPS = ("nl", "europe", "uefa", "usa", "ncaa")
EMOJI = {"soccer": "⚽", "football": "🏈", "basketball": "🏀", "baseball": "⚾", "hockey": "🏒"}
SECTION = "Sport_Results"
# full keys (the translation test checks every key that appears in the code)
HELP_KEYS = {"result": "commands.sportres.help_result", "fixtures": "commands.sportres.help_fixtures",
             "standings": "commands.sportres.help_standings"}
USAGE_KEYS = {"result": "commands.sportres.usage_result", "fixtures": "commands.sportres.usage_fixtures",
              "standings": "commands.sportres.usage_standings"}


def norm(text: str) -> str:
    """Lower case without accents and extra spaces ('Clasificación' -> 'clasificacion')."""
    text = unicodedata.normalize("NFKD", str(text or ""))
    return " ".join("".join(c for c in text if not unicodedata.combining(c)).lower().split())


def enabled_codes(config: Any) -> list:
    """The competitions switched on on the card (every group on by default)."""
    out = []
    for code, _sport, _name, _tag, group, _aliases in COMPETITIONS:
        on = True
        try:
            if config.has_section(SECTION):
                on = config.getboolean(SECTION, f"group_{group}", fallback=True)
        except (ValueError, AttributeError):
            on = True
        if on:
            out.append(code)
    return out


def competition_for(query: str, codes: list) -> Optional[str]:
    q = norm(query)
    for code in codes:
        if q in BY_CODE[code][5] or q == norm(BY_CODE[code][2]) or q == code:
            return code
    return None


class Espn:
    """ESPN's public site API with a small in-memory cache (shared by the three commands)."""

    def __init__(self, timeout: float = 10.0, logger: Any = None):
        self.timeout = aiohttp.ClientTimeout(total=timeout)
        self.logger = logger
        self._cache: dict = {}

    async def get(self, url: str, ttl: float) -> Optional[dict]:
        now = time.monotonic()
        hit = self._cache.get(url)
        if hit and now - hit[0] < ttl:
            return hit[1]
        try:
            async with aiohttp.ClientSession(timeout=self.timeout) as session:
                async with session.get(url) as resp:
                    if resp.status != 200:
                        if self.logger:
                            self.logger.debug("Sport: ESPN HTTP %s for %s", resp.status, url)
                        return hit[1] if hit else None
                    data = await resp.json(content_type=None)
        except Exception as e:  # noqa: BLE001
            if self.logger:
                self.logger.debug("Sport: ESPN %s: %s", url, e)
            return hit[1] if hit else None
        self._cache[url] = (now, data)
        return data

    @staticmethod
    def path(code: str) -> str:
        return f"{BY_CODE[code][1]}/{code}"

    async def teams(self, code: str) -> list:
        data = await self.get(f"{SITE}/{self.path(code)}/teams?limit=1000", 86400)
        try:
            raw = data["sports"][0]["leagues"][0]["teams"]
        except (TypeError, KeyError, IndexError):
            return []
        out = []
        for item in raw:
            t = item.get("team") or {}
            if t.get("id"):
                out.append({"id": str(t["id"]), "name": t.get("displayName") or t.get("name") or "",
                            "short": t.get("shortDisplayName") or t.get("displayName") or "",
                            "abbr": t.get("abbreviation") or "", "location": t.get("location") or "",
                            "nick": t.get("name") or "", "code": code})
        return out

    async def standings(self, code: str) -> list:
        """[(group name, [row, ...])]; row = {id, abbr, name, rank, points, played, record}."""
        data = await self.get(f"{STANDINGS}/{self.path(code)}/standings", 1800)
        if not data:
            return []
        groups = []

        def walk(node: dict) -> None:
            entries = (node.get("standings") or {}).get("entries")
            if entries:
                rows = []
                for e in entries:
                    t = e.get("team") or {}
                    stats = {s.get("name"): s.get("displayValue") for s in e.get("stats") or []}
                    rows.append({"id": str(t.get("id", "")), "abbr": t.get("abbreviation") or "",
                                 "name": t.get("shortDisplayName") or t.get("displayName") or "",
                                 "rank": _int(stats.get("rank")), "points": stats.get("points"),
                                 "played": stats.get("gamesPlayed"), "record": stats.get("overall"),
                                 "wins": stats.get("wins"), "losses": stats.get("losses"),
                                 "seed": _int(stats.get("playoffSeed")), "pct": _float(stats.get("winPercent"))})
                rows.sort(key=lambda r: (r["rank"] or 999, r["seed"] or 999, -(r["pct"] or 0.0)))
                for i, r in enumerate(rows, 1):
                    r["rank"] = r["rank"] or i
                groups.append((node.get("abbreviation") or node.get("name") or "", rows))
            for child in node.get("children") or []:
                walk(child)
        walk(data)
        return groups

    async def rankings(self, code: str) -> tuple:
        """(poll name, [(rank, team id, abbr, name)]) for college sports: AP Top 25 when there is one."""
        data = await self.get(f"{SITE}/{self.path(code)}/rankings", 3600)
        polls = (data or {}).get("rankings") or []
        if not polls:
            return "", []
        poll = next((p for p in polls if "ap" in norm(p.get("shortName") or p.get("name") or "").split()), polls[0])
        ranks = []
        for r in poll.get("ranks") or []:
            t = r.get("team") or {}
            ranks.append((_int(r.get("current")), str(t.get("id", "")), t.get("abbreviation") or "",
                          t.get("location") or t.get("name") or ""))
        return poll.get("shortName") or poll.get("name") or "", ranks

    async def scoreboard(self, code: str, day: Optional[str] = None) -> list:
        url = f"{SITE}/{self.path(code)}/scoreboard" + (f"?dates={day}" if day else "")
        data = await self.get(url, 120)
        return [ev for ev in (parse_event(e, code) for e in (data or {}).get("events") or []) if ev]

    async def schedule(self, code: str, team_id: str, upcoming: bool) -> list:
        sport = BY_CODE[code][1]
        league = "all" if sport == "soccer" else code   # a club's matches in every competition at once
        url = f"{SITE}/{sport}/{league}/teams/{team_id}/schedule" + ("?fixture=true" if upcoming else "")
        data = await self.get(url, 600)
        return [ev for ev in (parse_event(e, code) for e in (data or {}).get("events") or []) if ev]


def _int(value: Any) -> Optional[int]:
    try:
        return int(float(str(value)))
    except (TypeError, ValueError):
        return None


def _float(value: Any) -> Optional[float]:
    try:
        return float(str(value))
    except (TypeError, ValueError):
        return None


def _score(value: Any) -> Optional[str]:
    if isinstance(value, dict):
        value = value.get("displayValue", value.get("value"))
    if value is None or value == "":
        return None
    try:
        return str(int(float(value)))
    except (TypeError, ValueError):
        return str(value)


def parse_event(event: dict, code: str) -> Optional[dict]:
    try:
        comp = (event.get("competitions") or [])[0]
        ts = datetime.fromisoformat(str(event["date"]).replace("Z", "+00:00")).timestamp()
    except (IndexError, KeyError, TypeError, ValueError):
        return None
    status = (comp.get("status") or event.get("status") or {})
    stype = status.get("type") or {}
    sides = {}
    for c in comp.get("competitors") or []:
        t = c.get("team") or {}
        sides[c.get("homeAway") or ("home" if not sides else "away")] = {
            "id": str(t.get("id", "")), "abbr": t.get("abbreviation") or "",
            "short": t.get("shortDisplayName") or t.get("displayName") or t.get("abbreviation") or "",
            "score": _score(c.get("score"))}
    if "home" not in sides or "away" not in sides:
        return None
    league = event.get("league") if isinstance(event.get("league"), dict) else {}
    tag = tag_for((league or {}).get("name"), code)
    known = next((c[2] for c in COMPETITIONS if c[3] == tag), None)
    return {"ts": ts, "state": stype.get("state") or "", "completed": bool(stype.get("completed")),
            "clock": status.get("displayClock") or "", "detail": stype.get("shortDetail") or "",
            "home": sides["home"], "away": sides["away"], "code": code,
            "league": known or (league or {}).get("name") or BY_CODE[code][2], "tag": tag}


def tag_for(league_name: Optional[str], code: str) -> str:
    if league_name:
        n = norm(league_name)
        for c in COMPETITIONS:
            if norm(c[2]) == n or n.endswith(norm(c[2])):
                return c[3]
        return league_name[:4].upper()
    return BY_CODE[code][3]


def split_competition(query: str, codes: list) -> tuple:
    """'oregon state ncaab' -> ('oregon state', ['mens-college-basketball']); no competition named -> (query, codes)."""
    q = norm(query)
    pairs = sorted(((alias, code) for code in codes for alias in set(BY_CODE[code][5]) | {norm(BY_CODE[code][2])}),
                   key=lambda pair: len(pair[0]), reverse=True)
    for alias, code in pairs:
        for rest in (q[: -len(alias)] if q.endswith(" " + alias) else None,
                     q[len(alias):] if q.startswith(alias + " ") else None):
            if rest and rest.strip():
                return rest.strip(), [code]
    return query, codes


async def resolve(espn: Espn, query: str, codes: list) -> tuple:
    """('competition', code) | ('team', team) | ('many', [names]) | ('none', None)."""
    code = competition_for(query, codes)
    if code:
        return "competition", code
    query, codes = split_competition(query, codes)
    q = norm(query)
    if len(q) < 2:
        return "none", None
    lists = await asyncio.gather(*(espn.teams(c) for c in codes))
    exact, partial, seen = [], [], set()
    for team_list in lists:
        for t in team_list:
            key = (BY_CODE[t["code"]][1], t["id"])
            names = {norm(t["name"]), norm(t["short"]), norm(t["abbr"]), norm(t["location"]), norm(t["nick"])}
            hit = q in names
            if not hit and len(q) >= 4 and (q in norm(t["name"]) or q in norm(t["short"])):
                if key not in seen:
                    seen.add(key)
                    partial.append(t)
                continue
            if hit and key not in seen:
                seen.add(key)
                exact.append(t)
    found = exact or partial
    if not found:
        return "none", None
    one = _one_name(found)
    if one:
        return "team", one
    top = await _top_division(espn, found)
    found = top or found
    one = _one_name(found)
    if one:
        return "team", one
    return "many", sorted({t["name"] for t in found})[:8]


def _one_name(found: list) -> Optional[dict]:
    """One name in one or more competitions (PSV men/women, Oregon State football/basketball): the first competition
    in the list wins. Several different names: None."""
    if not found or len({norm(t["name"]) for t in found}) != 1:
        return None
    order = {c[0]: i for i, c in enumerate(COMPETITIONS)}
    return min(found, key=lambda t: order.get(t["code"], 99))


async def _top_division(espn: Espn, teams: list) -> list:
    """Of several matching teams, the ones in their league's standings (college: the top division)."""
    keep = []
    for t in teams:
        if BY_CODE[t["code"]][4] != "ncaa":
            keep.append(t)
            continue
        ids = {r["id"] for _g, rows in await espn.standings(t["code"]) for r in rows}
        if t["id"] in ids:
            keep.append(t)
    return keep


# ---------------------------------------------------------------- formatting


class Words:
    """The language bits the lines need, from the translations (commands.sportres.*)."""

    def __init__(self, translate: Any, tz: Any):
        self.t = translate
        self.tz = tz
        self.days = [d.strip() for d in str(translate("commands.sportres.days")).split(",")]
        if len(self.days) != 7:
            self.days = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
        self.date_fmt = str(translate("commands.sportres.date")) or "{wd} {d}/{m}"

    def local(self, ts: float) -> datetime:
        return datetime.fromtimestamp(ts, tz=timezone.utc).astimezone(self.tz)

    def date(self, ts: float) -> str:
        d = self.local(ts)
        return self.date_fmt.format(wd=self.days[d.weekday()], d=d.day, m=d.month)

    def when(self, ts: float) -> str:
        return f"{self.date(ts)} {self.local(ts):%H:%M}"


def result_line(ev: dict, w: Words, names: str = "abbr") -> str:
    h, a = ev["home"], ev["away"]
    score = f"{h[names]} {h['score'] or '?'}-{a['score'] or '?'} {a[names]}"
    if ev["state"] == "in":
        clock = ev["clock"] or ev["detail"]
        return f"{w.t('commands.sportres.live')} {clock} {score}".replace("  ", " ")
    return score


def fixture_line(ev: dict, w: Words, tag: bool = False) -> str:
    line = f"{w.when(ev['ts'])} {ev['home']['abbr']}-{ev['away']['abbr']}"
    return f"{line} ({ev['tag']})" if tag else line


def standing_value(row: dict, sport: str) -> str:
    if sport in ("soccer", "hockey") and row.get("points") not in (None, ""):
        return str(row["points"])
    if row.get("record"):
        return str(row["record"])
    if row.get("wins") is not None and row.get("losses") is not None:
        return f"{row['wins']}-{row['losses']}"
    return str(row.get("points") or "")


def standing_cells(rows: list, sport: str) -> str:
    return " · ".join(f"{r['rank']} {r['abbr']} {standing_value(r, sport)}".strip() for r in rows)


def upcoming(events: list, now: Optional[float] = None) -> list:
    now = time.time() if now is None else now
    return sorted((e for e in events if e["state"] == "pre" and e["ts"] >= now - 3 * 3600), key=lambda e: e["ts"])


def finished_or_live(events: list) -> list:
    return sorted((e for e in events if e["state"] in ("in", "post")), key=lambda e: e["ts"], reverse=True)


def day_strings(start: datetime, days: int) -> list:
    return [(start + timedelta(days=i)).strftime("%Y%m%d") for i in range(days)]


# ---------------------------------------------------------------- the commands (shared logic)

ESPN = Espn()

# the card fields; on the uitslag card (the other two cards point to it)
SHARED_SCHEMA = [
    {"key": "teams", "label": "Default teams", "type": "list", "default": "", "section": SECTION,
     "help": "Teams or competitions shown when someone types the command without anything after it, "
             "for example: psv, eredivisie. Also for programma and stand."},
    {"key": "channel_teams", "label": "Team per channel", "type": "str", "default": "", "section": SECTION,
     "help": "channel=team, channel2=team2: the default for that channel instead of the list above."},
    {"key": "group_nl", "label": "Netherlands", "type": "bool", "default": True, "section": SECTION,
     "help": "Eredivisie, Keuken Kampioen Divisie, KNVB Beker, Vrouwen Eredivisie."},
    {"key": "group_europe", "label": "Europe", "type": "bool", "default": True, "section": SECTION,
     "help": "Premier League, LaLiga (and LaLiga 2, Copa del Rey), Bundesliga, Serie A, Ligue 1, Jupiler Pro League, "
             "Superliga, Liga Portugal."},
    {"key": "group_uefa", "label": "UEFA and FIFA", "type": "bool", "default": True, "section": SECTION,
     "help": "Champions League, Europa League, Conference League, Nations League, EURO, World Cup."},
    {"key": "group_usa", "label": "USA and Canada", "type": "bool", "default": True, "section": SECTION,
     "help": "NFL, CFL, NBA, WNBA, MLB, NHL, MLS, NWSL."},
    {"key": "group_ncaa", "label": "NCAA (college)", "type": "bool", "default": True, "section": SECTION,
     "help": "College football and basketball (men and women). Team names are looked up at ESPN once a day."},
]


def _tz(config: Any) -> Any:
    try:
        from zoneinfo import ZoneInfo
        name = (config.get("Bot", "timezone", fallback="") or "").strip()
        if name:
            return ZoneInfo(name)
    except Exception:  # noqa: BLE001
        pass
    return datetime.now().astimezone().tzinfo


def _from_card(config: Any, channel: Optional[str]) -> list:
    """What to show without an argument: the channel's own team, else the card's list."""
    if not config.has_section(SECTION):
        return []
    if channel:
        for pair in str(config.get(SECTION, "channel_teams", fallback="") or "").split(","):
            if "=" in pair:
                ch, team = pair.split("=", 1)
                if norm(ch).lstrip("#") == norm(channel).lstrip("#") and team.strip():
                    return [team.strip()]
    raw = str(config.get(SECTION, "teams", fallback="") or "").strip("[]").replace("'", "")
    return [t.strip() for t in raw.split(",") if t.strip()][:3]


async def answer(cmd: Any, mode: str, query: str, channel: Optional[str]) -> list:
    """The messages for 'result' / 'fixtures' / 'standings' and what was typed (empty = the card's defaults)."""
    t = cmd.translate
    config = cmd.bot.config
    codes = enabled_codes(config)
    words = Words(t, _tz(config))
    queries = [query] if query.strip() else _from_card(config, channel)
    if not queries:
        return [t(USAGE_KEYS[mode])]
    out = []
    for q in queries:
        kind, what = await resolve(ESPN, q, codes)
        if kind == "none":
            out.append(t("commands.sportres.not_found", query=q))
        elif kind == "many":
            out.append(t("commands.sportres.many", names=", ".join(what)))
        elif kind == "competition":
            out.append(await _competition(mode, what, words))
        else:
            out.append(await _team(mode, what, words))
    return out


async def _competition(mode: str, code: str, w: Words) -> str:
    _c, sport, name, _tag, group, _a = BY_CODE[code]
    head = f"{EMOJI.get(sport, '🏆')} {name}"
    if mode == "result":
        events = finished_or_live(await ESPN.scoreboard(code))
        if not events:
            back = datetime.now(w.tz) - timedelta(days=14)
            for day in reversed(day_strings(back, 15)):
                events = finished_or_live(await ESPN.scoreboard(code, day))
                if events:
                    break
        if not events:
            return w.t("commands.sportres.no_results", name=name)
        events.sort(key=lambda e: e["ts"])
        return f"{head} {w.date(events[-1]['ts'])}: " + " · ".join(result_line(e, w) for e in events[-6:])
    if mode == "fixtures":
        start = datetime.now(w.tz)
        found: list = []
        for day in day_strings(start, 14):
            found += upcoming(await ESPN.scoreboard(code, day))
            if len(found) >= 5:
                break
        if not found:
            return w.t("commands.sportres.no_fixtures", name=name)
        return f"{head}: " + " · ".join(fixture_line(e, w) for e in found[:5])
    # standings
    if group == "ncaa":
        poll, ranks = await ESPN.rankings(code)
        if not ranks:
            return w.t("commands.sportres.no_standings", name=name)
        return f"{head} {poll}: " + " · ".join(f"{r} {abbr}" for r, _id, abbr, _n in ranks[:8])
    groups = await ESPN.standings(code)
    if not groups:
        return w.t("commands.sportres.no_standings", name=name)
    if len(groups) == 1:
        return f"{head}: {standing_cells(groups[0][1][:5], sport)}"
    return f"{head}: " + " | ".join(f"{g}: {standing_cells(rows[:3], sport)}" for g, rows in groups[:4])


async def _team(mode: str, team: dict, w: Words) -> str:
    code = team["code"]
    _c, sport, _name, _tag, group, _a = BY_CODE[code]
    head = f"{EMOJI.get(sport, '🏆')} {team['short'] or team['name']}"
    if mode == "result":
        events = finished_or_live(await ESPN.schedule(code, team["id"], upcoming=False))
        if not events:
            events = [e for e in finished_or_live(await ESPN.scoreboard(code))
                      if team["id"] in (e["home"]["id"], e["away"]["id"])]
        if not events:
            return w.t("commands.sportres.no_results", name=team["short"] or team["name"])
        ev = events[0]
        return f"{EMOJI.get(sport, '🏆')} {ev['league']} {w.date(ev['ts'])}: {result_line(ev, w, 'short')}"
    if mode == "fixtures":
        events = upcoming(await ESPN.schedule(code, team["id"], upcoming=True))
        if not events and sport != "soccer":
            events = upcoming(await ESPN.schedule(code, team["id"], upcoming=False))
        if not events:
            return w.t("commands.sportres.no_fixtures", name=team["short"] or team["name"])
        tags = len({e["tag"] for e in events[:3]}) > 1 or sport == "soccer"
        return f"{head}: " + " · ".join(fixture_line(e, w, tag=tags) for e in events[:3])
    # standings
    if group == "ncaa":
        poll, ranks = await ESPN.rankings(code)
        rank = next((r for r, tid, _ab, _n in ranks if tid == team["id"]), None)
        parts = [f"{poll} #{rank}" if rank else f"{poll}: {w.t('commands.sportres.not_ranked')}"] if poll else []
        for g, rows in await ESPN.standings(code):
            row = next((r for r in rows if r["id"] == team["id"]), None)
            if row:
                parts.append(f"{g}: {row['rank']}. ({standing_value(row, sport)})")
                break
        return f"{head}: " + " · ".join(parts) if parts else w.t("commands.sportres.no_standings", name=team["name"])
    for g, rows in await ESPN.standings(code):
        idx = next((i for i, r in enumerate(rows) if r["id"] == team["id"]), None)
        if idx is None:
            continue
        near = rows[max(0, idx - 1): idx + 2]
        label = BY_CODE[code][2] if len(await ESPN.standings(code)) == 1 else g
        cells = []
        for r in near:
            cell = f"{r['rank']} {r['abbr']} {standing_value(r, sport)}"
            if r["id"] == team["id"] and r.get("played") and sport == "soccer":
                cell += " (" + w.t("commands.sportres.played", n=r["played"]) + ")"
            cells.append(cell)
        return f"{EMOJI.get(sport, '🏆')} {label}: " + " · ".join(cells)
    return w.t("commands.sportres.no_standings", name=team["short"] or team["name"])




class SportMixin:
    """Shared behaviour of uitslag / programma / stand. A command file defines its class as
    `class UitslagCommand(SportMixin, BaseCommand)` with `sport_mode` set; the plugin loader only picks classes that
    are defined in the command file itself, which this keeps true."""

    sport_mode = "result"
    requires_internet = True
    category = "general"

    def get_help_text(self) -> str:
        return self.translate(HELP_KEYS[self.sport_mode])

    async def execute(self, message: Any) -> bool:
        ESPN.logger = self.logger
        try:
            content = (message.content or "").strip()
            words = content.split(maxsplit=1)
            keys = {norm(k) for k in self.keywords}
            query = (words[1] if len(words) > 1 else "") if words and norm(words[0]) in keys else content
            channel = None if getattr(message, "is_dm", False) else getattr(message, "channel", None)
            replies = await answer(self, self.sport_mode, query, channel)
            return await self.send_response(message, " | ".join(r for r in replies if r))
        except Exception as e:  # noqa: BLE001
            self.logger.error(f"Error in {self.name}: {e}", exc_info=True)
            return await self.send_response(message, self.translate("commands.sportres.error"))
