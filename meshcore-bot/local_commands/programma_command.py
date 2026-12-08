#!/usr/bin/env python3
"""'programma' (fixtures / spielplan / calendrier / kampe / calendario): the next matches of a team (in every
competition) or the next round of a competition (GitHub issue #8). Data: ESPN, see modules/sport_results.py; the
settings are on the uitslag card."""

from ..sport_results import SportMixin
from .base_command import BaseCommand


class ProgrammaCommand(SportMixin, BaseCommand):
    name = "programma"
    keywords = ["programma", "fixtures", "spielplan", "calendrier", "kampe", "calendario"]
    description = "Next matches of a team or competition (settings on the uitslag card)"
    short_description = "Sport fixtures"
    usage = "programma <team|competition>"
    examples = ["programma psv", "programma eredivisie"]
    sport_mode = "fixtures"

    def get_help_text(self) -> str:
        return self.translate("commands.sportres.help_fixtures")
