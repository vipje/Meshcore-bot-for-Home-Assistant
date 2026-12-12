"""wx: [Weather] forecast_details picks the details of a NOAA reply and their order (patch_wx_details, GitHub #13)."""
import configparser
import logging
import sys
import types

sys.path.insert(0, sys.argv[1])
from modules.weather_providers.base import WeatherUnits  # noqa: E402
from modules.weather_providers.noaa import NoaaProvider  # noqa: E402

fails = []


def check(ok, what):
    print(("  ok    " if ok else "  FAIL  ") + what)
    if not ok:
        fails.append(what)


def host(details=None):
    cfg = configparser.ConfigParser()
    cfg.add_section("Weather")
    if details is not None:
        cfg.set("Weather", "forecast_details", details)
    return types.SimpleNamespace(
        bot=types.SimpleNamespace(config=cfg), logger=logging.getLogger("wx-test"),
        translate=lambda key, **kw: key, get_max_message_length=lambda m: 150,
        _count_display_width=lambda t: len(t.encode("utf-8")), response_translator=None)


PERIODS = [
    {"number": 1, "name": "This Afternoon", "temperature": 51, "temperatureUnit": "F", "isDaytime": True,
     "windSpeed": "10 mph", "windDirection": "NW", "shortForecast": "Mostly Cloudy",
     "startTime": "2026-12-10T13:00:00-05:00",
     "detailedForecast": "Mostly cloudy, with a high near 51. Northwest wind around 10 mph. "
                         "Chance of precipitation is 30%. Humidity 65%. Dew point 38. Visibility 10 miles. "
                         "Pressure 1016 mb. UV index 2."},
    {"number": 2, "name": "Tonight", "temperature": 34, "temperatureUnit": "F", "isDaytime": False,
     "windSpeed": "5 mph", "windDirection": "W", "shortForecast": "Partly Cloudy",
     "startTime": "2026-12-10T18:00:00-05:00",
     "detailedForecast": "Partly cloudy, with a low around 34. West wind around 5 mph."},
    {"number": 3, "name": "Thursday", "temperature": 48, "temperatureUnit": "F", "isDaytime": True,
     "windSpeed": "8 mph", "windDirection": "SW", "shortForecast": "Chance Rain",
     "startTime": "2026-12-11T06:00:00-05:00",
     "detailedForecast": "A chance of rain, with a high near 48. Chance of precipitation is 40%."},
]


class Resp:
    def __init__(self, data):
        self.data = data

    def json(self):
        return self.data


def reply(details=None):
    p = NoaaProvider(host(details), WeatherUnits("fahrenheit", "mph", "inch"))
    p._noaa_fetch = lambda url, what, point=None: Resp(
        {"properties": {"forecast": "https://x/forecast"}} if what == "weather data" else {"properties": {"periods": PERIODS}})
    p.get_observation_data = lambda points: {"humidity": "65", "dew_point": "38", "visibility": "10",
                                             "wind_gusts": "18", "pressure": "1016"}
    text, _ = p.get_noaa_weather(40.0, -75.0, max_length=125)   # 150 minus a place name such as "Springfield, MS: "
    return text


old = reply()
print("  default :", old)
check("%RH" in old and "💧" in old and "📊" in old, "empty setting: every detail, as before")
check(reply("") == old, "empty value: same as no setting")

new = reply("rain, gusts")
print("  rain,gusts:", new)
check("%RH" not in new and "💧" not in new and "👁️" not in new and "📊" not in new and "UV" not in new,
      "only the chosen details")
check("🌦️30%" in new and "💨18" in new, "the chosen details are there (rain 30%, gusts 18)")
check(new.count("🌦️30%") == 1, "the chance of rain only once")
check("Tonight" in new and "Tonight" not in old, "fewer details leave room for the next period (Tonight)")
check(len(new.encode()) <= 125, f"still within the budget ({len(new.encode())} bytes)")

order = reply("gusts,rain")
check(order.index("💨") < order.index("🌦️"), f"the order of the setting is kept ({order})")

odd = reply("Dew Point; RH, bogus")
check("💧" in odd and "%RH" in odd and "📊" not in odd and "bogus" not in odd, f"spelling variants work, unknown words are ignored ({odd})")

print(f"\n{len(fails)} fouten")
sys.exit(1 if fails else 0)
