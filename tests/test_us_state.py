"""wx: US state names become their two-letter code without the optional library `us` (patch_us_state_fallback, GitHub #13)."""
import sys

sys.path.insert(0, sys.argv[1])
import modules.utils as utils  # noqa: E402

fails = []


def check(ok, what):
    print(("  ok    " if ok else "  FAIL  ") + what)
    if not ok:
        fails.append(what)


utils.US_AVAILABLE = False   # as in the add-on: `us` is not in upstream's requirements.txt
n = utils.normalize_us_state
check(n("West Virginia") == ("WV", "West Virginia"), "West Virginia -> WV")
check(n("North Carolina") == ("NC", "North Carolina"), "North Carolina -> NC")
check(n("  new   york ") == ("NY", "New York"), "spaces and case do not matter")
check(n("wv") == ("WV", "West Virginia"), "an abbreviation stays one")
check(n("District of Columbia")[0] == "DC" and n("Washington, D.C.".replace(",", ""))[0] == "DC", "DC")
check(n("Puerto Rico")[0] == "PR", "Puerto Rico -> PR")
check(n("Bavaria") == (None, None), "not a US state: nothing")
check(n("") == (None, None), "empty: nothing")
check(len(utils._US_STATE_NAMES) == 56, "50 states, DC and 5 territories")

print(f"\n{len(fails)} fouten")
sys.exit(1 if fails else 0)
