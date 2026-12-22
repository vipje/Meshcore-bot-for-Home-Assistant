#!/usr/bin/env python3
"""Source patch: the wind arrow can point where the wind goes ([Weather] wind_arrow_downwind).

GitHub #13 (2026-12-22): the compass letters name where the wind comes from (a south wind is "S"), and the arrow
points that way too: "⬇️S". Weather maps draw the arrow the way the wind blows, so a south wind is "⬆️S" there.
Both readings are in use, so it is a choice: [Weather] wind_arrow_downwind (a switch on the weather card) turns the
arrow round in every weather source (NOAA, Open-Meteo, MET Norway, Environment Canada). The letters stay as they are.
Off (the default) keeps the arrow as it was.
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


patch(
    "modules/weather_common.py",
    """_ARROWS_8 = ("⬆️", "↗️", "➡️", "↘️", "⬇️", "↙️", "⬅️", "↖️")
""",
    """_ARROWS_8 = ("⬆️", "↗️", "➡️", "↘️", "⬇️", "↙️", "⬅️", "↖️")
# (add-on) the same arrows turned round: pointing where the wind goes ([Weather] wind_arrow_downwind, GitHub #13)
_ARROWS_8_DOWNWIND = _ARROWS_8[4:] + _ARROWS_8[:4]


def _wind_arrows(host) -> tuple:
    \"\"\"(add-on) The arrow per 45° sector: towards where the wind comes from (default), or where it goes.\"\"\"
    try:
        config = host.bot.config
        if config.getboolean("Weather", "wind_arrow_downwind", fallback=False):
            return _ARROWS_8_DOWNWIND
    except Exception:
        pass
    return _ARROWS_8
""",
)

for path in ("modules/weather_providers/eccc.py", "modules/weather_providers/metno.py",
             "modules/weather_providers/openmeteo.py"):
    patch(path, "from ..weather_common import _ARROWS_8, _COMPASS_16",
          "from ..weather_common import _ARROWS_8, _COMPASS_16, _wind_arrows")
    patch(path, "        arrow = _ARROWS_8[int(index / 2 + 0.5) % 8]\n",
          "        arrow = _wind_arrows(self.host)[int(index / 2 + 0.5) % 8]\n")

patch("modules/weather_providers/noaa.py", "from ..weather_common import _ARROWS_8, _COMPASS_16",
      "from ..weather_common import _ARROWS_8, _COMPASS_16, _wind_arrows")
patch("modules/weather_providers/noaa.py",
      "            arrow = _ARROWS_8[int(_COMPASS_16.index(direction) / 2 + 0.5) % 8]\n",
      "            arrow = _wind_arrows(self.host)[int(_COMPASS_16.index(direction) / 2 + 0.5) % 8]\n")
patch("modules/weather_providers/noaa.py",
      "                arrow = _ARROWS_8[_COMPASS_16.index(point) // 2]\n",
      "                arrow = _wind_arrows(self.host)[_COMPASS_16.index(point) // 2]\n")

patch(
    "modules/commands/wx_command.py",
    """        {"key": "always_show_location", "label": "Always name the location", "type": "bool", "section": "Weather",
""",
    """        {"key": "wind_arrow_downwind", "label": "Wind arrow points where the wind goes", "type": "bool",
         "section": "Weather", "default": False,
         "help": "(add-on) The letters always name where the wind comes from (a south wind is S). Off: the arrow "
                 "points there too (⬇️S). On: the arrow points where the wind goes, as on weather maps (⬆️S). "
                 "For every weather source. Shared weather setting."},
        {"key": "always_show_location", "label": "Always name the location", "type": "bool", "section": "Weather",
""",
)
