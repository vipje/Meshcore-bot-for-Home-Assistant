#!/usr/bin/env python3
"""'uitslag' (result / ergebnis / resultat / resultado): the last result, or the score of a match being played, of a
team or a competition (GitHub issue #8). Data: ESPN, see modules/sport_results.py. This card also holds the settings
of programma and stand: default teams, a team per channel, and which groups of competitions the bot knows."""

from ..sport_results import SHARED_SCHEMA, SportMixin
from .base_command import BaseCommand


class UitslagCommand(SportMixin, BaseCommand):
    name = "uitslag"
    keywords = ["uitslag", "result", "results", "ergebnis", "resultat", "resultado"]
    description = "Latest result or live score of a team or competition (football, US sports, NCAA)"
    short_description = "Sport result"
    usage = "uitslag <team|competition>"
    examples = ["uitslag psv", "uitslag eredivisie", "result oregon state"]
    sport_mode = "result"
    settings_schema = list(SHARED_SCHEMA)

    def get_help_text(self) -> str:
        return self.translate("commands.sportres.help_result")
