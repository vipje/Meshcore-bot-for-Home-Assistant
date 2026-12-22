"""wx/gwx: [Weather] wind_arrow_downwind turns the wind arrow round in every source (patch_wind_arrow, GitHub #13)."""
import configparser
import logging
import sys
import types

sys.path.insert(0, sys.argv[1])
from modules.weather_providers.base import WeatherUnits  # noqa: E402
from modules.weather_providers.noaa import NoaaProvider  # noqa: E402
from modules.weather_providers.openmeteo import OpenMeteoProvider  # noqa: E402
from modules.commands.wx_command import WxCommand  # noqa: E402

fails = []


def check(ok, what):
    print(("  ok    " if ok else "  FAIL  ") + what)
    if not ok:
        fails.append(what)


def host(downwind=None):
    cfg = configparser.ConfigParser()
    cfg.add_section("Weather")
    if downwind is not None:
        cfg.set("Weather", "wind_arrow_downwind", downwind)
    return types.SimpleNamespace(
        bot=types.SimpleNamespace(config=cfg), logger=logging.getLogger("wind-test"),
        translate=lambda key, **kw: key.rsplit(".", 1)[-1] if key.startswith("common.wind_directions.") else key,
        get_max_message_length=lambda m: 150, response_translator=None,
        _count_display_width=lambda t: len(t.encode("utf-8")), _without_arrow=lambda t: t)


def noaa(h):
    p = NoaaProvider.__new__(NoaaProvider)
    p.host = h
    return p


def openmeteo(h):
    p = OpenMeteoProvider.__new__(OpenMeteoProvider)
    p.host = h
    return p


# NOAA: compass letters from the forecast
check(noaa(host()).abbreviate_wind_direction("S").startswith("⬇️"), "NOAA default: south wind ⬇️S (as before)")
check(noaa(host("false")).abbreviate_wind_direction("WNW").startswith("↖️"), "NOAA off: WNW ↖️")
check(noaa(host("true")).abbreviate_wind_direction("S").startswith("⬆️"), "NOAA on: south wind ⬆️S")
check(noaa(host("true")).abbreviate_wind_direction("WNW").startswith("↘️"), "NOAA on: WNW ↘️")
check(noaa(host("true")).abbreviate_wind_direction("Southwest").startswith("↗️"), "NOAA on: Southwest ↗️")
check(noaa(host("true")).abbreviate_wind_direction("S").endswith("S"), "the letters stay S")

# Open-Meteo: degrees
om_compass = OpenMeteoProvider._degrees_to_direction
if True:
    check(om_compass(openmeteo(host()), 180).startswith("⬇️"), "Open-Meteo default: 180° ⬇️")
    check(om_compass(openmeteo(host("true")), 180).startswith("⬆️"), "Open-Meteo on: 180° ⬆️")
    check(om_compass(openmeteo(host("true")), 45).startswith("↙️"), "Open-Meteo on: 45° (NE wind) ↙️")

# the switch is on the weather card
field = next((f for f in WxCommand.settings_schema if f.get("key") == "wind_arrow_downwind"), None)
check(field is not None and field.get("type") == "bool" and field.get("default") is False
      and field.get("section") == "Weather", "weather card: switch wind_arrow_downwind, off by default")

print(f"\n{len(fails)} fouten")
sys.exit(1 if fails else 0)
