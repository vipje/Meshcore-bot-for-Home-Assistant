#!/usr/bin/env python3
"""Source patch: US state names become their two-letter code without the optional `us` library.

GitHub #13 (2026-12-22): "Princeton, West Virginia: Tonight: ..." instead of "Princeton, WV". utils.normalize_us_state()
returns (None, None) when the optional library `us` is not installed, and upstream's requirements.txt does not list it,
so the add-on never has it. Every wx label that normalizes the state through it (ZIP codes, coordinates, cities) then
keeps the full name, which costs a reply up to a dozen characters.
Now normalize_us_state() falls back to a built-in table of the 50 states, DC and the territories. With `us` installed
nothing changes.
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
    "modules/utils.py",
    """    if not US_AVAILABLE:
        return None, None

    if not state_input:
        return None, None
""",
    """    if not state_input:
        return None, None

    if not US_AVAILABLE:
        # (add-on) the optional library `us` is not installed: use the built-in table (GitHub #13)
        _key = state_input.strip()
        if len(_key) == 2 and _key.upper() in _US_STATE_NAMES:
            return _key.upper(), _US_STATE_NAMES[_key.upper()]
        _abbr = _US_STATE_CODES.get(' '.join(_key.lower().replace('.', ' ').split()))
        if _abbr:
            return _abbr, _US_STATE_NAMES[_abbr]
        return None, None
""",
)

patch(
    "modules/utils.py",
    """def normalize_us_state(state_input: str) -> tuple[Optional[str], Optional[str]]:
""",
    """# (add-on) US states, DC and territories, for normalize_us_state() without the optional library `us`
_US_STATE_NAMES = {
    'AL': 'Alabama', 'AK': 'Alaska', 'AZ': 'Arizona', 'AR': 'Arkansas', 'CA': 'California',
    'CO': 'Colorado', 'CT': 'Connecticut', 'DE': 'Delaware', 'FL': 'Florida', 'GA': 'Georgia',
    'HI': 'Hawaii', 'ID': 'Idaho', 'IL': 'Illinois', 'IN': 'Indiana', 'IA': 'Iowa',
    'KS': 'Kansas', 'KY': 'Kentucky', 'LA': 'Louisiana', 'ME': 'Maine', 'MD': 'Maryland',
    'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota', 'MS': 'Mississippi', 'MO': 'Missouri',
    'MT': 'Montana', 'NE': 'Nebraska', 'NV': 'Nevada', 'NH': 'New Hampshire', 'NJ': 'New Jersey',
    'NM': 'New Mexico', 'NY': 'New York', 'NC': 'North Carolina', 'ND': 'North Dakota', 'OH': 'Ohio',
    'OK': 'Oklahoma', 'OR': 'Oregon', 'PA': 'Pennsylvania', 'RI': 'Rhode Island', 'SC': 'South Carolina',
    'SD': 'South Dakota', 'TN': 'Tennessee', 'TX': 'Texas', 'UT': 'Utah', 'VT': 'Vermont',
    'VA': 'Virginia', 'WA': 'Washington', 'WV': 'West Virginia', 'WI': 'Wisconsin', 'WY': 'Wyoming',
    'DC': 'District of Columbia', 'PR': 'Puerto Rico', 'GU': 'Guam', 'VI': 'U.S. Virgin Islands',
    'AS': 'American Samoa', 'MP': 'Northern Mariana Islands',
}
_US_STATE_CODES = {' '.join(_n.lower().replace('.', ' ').split()): _a for _a, _n in _US_STATE_NAMES.items()}
_US_STATE_CODES.update({'washington dc': 'DC', 'washington d c': 'DC', 'virgin islands': 'VI',
                        'united states virgin islands': 'VI'})


def normalize_us_state(state_input: str) -> tuple[Optional[str], Optional[str]]:
""",
)
