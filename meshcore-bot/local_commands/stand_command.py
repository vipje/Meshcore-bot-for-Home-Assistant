#!/usr/bin/env python3
"""'stand' (standings / tabelle / classement / stilling / clasificacion): the table of a competition (top 5), or where
a team stands with its neighbours; college sports: the AP Top 25 and the team's conference (GitHub issue #8).
Data: ESPN, see modules/sport_results.py; the settings are on the uitslag card."""

from ..sport_results import SportMixin
from .base_command import BaseCommand


class StandCommand(SportMixin, BaseCommand):
    name = "stand"
    keywords = ["stand", "standings", "tabelle", "classement", "stilling", "clasificacion", "clasificación"]
    description = "Table of a competition, or where a team stands (settings on the uitslag card)"
    short_description = "Sport standings"
    usage = "stand <team|competition>"
    examples = ["stand eredivisie", "stand ajax", "stand ncaaf"]
    sport_mode = "standings"

    def get_help_text(self) -> str:
        return self.translate("commands.sportres.help_standings")
