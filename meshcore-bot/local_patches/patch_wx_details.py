#!/usr/bin/env python3
"""Source patch: choose which details a wx reply carries, and in which order ([Weather] forecast_details).

Asked in GitHub issue #13 (2026-12-10): the NOAA reply fills its space with humidity, dew point, visibility and
pressure before the chance of rain, so the next period (Tonight / Tomorrow) seldom fits in the same message.
NoaaProvider._add_period_details() adds the details in a fixed order while they fit; the current period then adds
the chance of rain and the UV index if there is still room.
Now [Weather] forecast_details (a list on the weather card: humidity, dew_point, visibility, rain, gusts, pressure,
uv) names the details to add, in that order. Empty: every detail in the old order, as before. With fewer details the
reply has room for the next period, which upstream already adds when it fits.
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


NOAA = "modules/weather_providers/noaa.py"

# 1. the helper that reads the card setting
patch(
    NOAA,
    """    def _add_period_details(self, period_str: str, detailed_forecast: str, current_weather_length: int, max_length: int = 130, observation_data: Optional[dict] = None) -> str:""",
    """    # (add-on) [Weather] forecast_details: which details, in which order; None = all, in the old order
    _WX_DETAILS = ("humidity", "dew_point", "visibility", "rain", "gusts", "pressure", "uv")

    def _wx_details(self):
        bot = getattr(self.host, "bot", None)
        config = getattr(bot, "config", None)
        try:
            raw = config.get("Weather", "forecast_details", fallback="") if config is not None else ""
        except Exception:
            raw = ""
        names = []
        for part in str(raw or "").replace(";", ",").split(","):
            name = part.strip().lower().replace(" ", "_").replace("-", "_")
            name = {"dewpoint": "dew_point", "dew": "dew_point", "rh": "humidity", "precipitation": "rain",
                    "precip": "rain", "wind_gusts": "gusts", "gust": "gusts", "vis": "visibility"}.get(name, name)
            if name in self._WX_DETAILS and name not in names:
                names.append(name)
        return names or None

    def _add_period_details(self, period_str: str, detailed_forecast: str, current_weather_length: int, max_length: int = 130, observation_data: Optional[dict] = None) -> str:""",
)

# 2. the details in the chosen order, and only the chosen ones
patch(
    NOAA,
    """        result = period_str
        for value, template in (
            (humidity, " {}%RH"),
            (dew_point, " 💧{}°"),
            (visibility, " 👁️{}km" if self._noaa_metric_distance else " 👁️{}mi"),
            (precip_prob, " 🌦️{}%"),
            (wind_gusts, " 💨{}"),
            (pressure, " 📊{}hPa"),
        ):""",
    """        result = period_str
        _pieces = {
            "humidity": (humidity, " {}%RH"),
            "dew_point": (dew_point, " 💧{}°"),
            "visibility": (visibility, " 👁️{}km" if self._noaa_metric_distance else " 👁️{}mi"),
            "rain": (precip_prob, " 🌦️{}%"),
            "gusts": (wind_gusts, " 💨{}"),
            "pressure": (pressure, " 📊{}hPa"),
        }
        _chosen = self._wx_details()   # (add-on) forecast_details; None = all, as before
        for value, template in (_pieces[n] for n in (_chosen or self._WX_DETAILS) if n in _pieces):""",
)

# 3. the current period's chance of rain and UV index: only when chosen, and the rain only once
patch(
    NOAA,
    """        # Also add precipitation chance if available (not in helper function)
        if precip_chance and self.host._count_display_width(weather) < current_period_max:
            weather += f" 🌦️{precip_chance}%"

        # Also add UV index if available (not in helper function)
        uv_index = self.extract_uv_index(detailed_forecast)
        if uv_index and self.host._count_display_width(weather) < current_period_max:""",
    """        # Also add precipitation chance if available (not in helper function)
        _chosen = self._wx_details()   # (add-on) forecast_details
        if (precip_chance and self.host._count_display_width(weather) < current_period_max
                and (_chosen is None or ("rain" in _chosen and "🌦️" not in weather))):
            weather += f" 🌦️{precip_chance}%"

        # Also add UV index if available (not in helper function)
        uv_index = self.extract_uv_index(detailed_forecast)
        if uv_index and self.host._count_display_width(weather) < current_period_max and (_chosen is None or "uv" in _chosen):""",
)

# 4. the setting on the weather card
patch(
    "modules/commands/wx_command.py",
    """        {"key": "temperature_high_low_format", "label": "High/low format", "type": "str", "section": "Weather",""",
    """        {"key": "forecast_details", "label": "Details in the reply", "type": "list", "section": "Weather",
         "default": "",
         "help": "(add-on) Which details a US (NOAA) wx reply carries, in this order, comma-separated: humidity, "
                 "dew_point, visibility, rain, gusts, pressure, uv. Fewer details leave room for the next period "
                 "(Tonight, Tomorrow) in the same message, for example: rain,gusts. Empty: all of them, as before. "
                 "Shared weather setting."},
        {"key": "temperature_high_low_format", "label": "High/low format", "type": "str", "section": "Weather",""",
)
