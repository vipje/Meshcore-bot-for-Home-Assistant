"""Stale contacts: "not found" (code 2) counts as removed, and removed contacts leave meshcore.contacts (patch_stale_contact_gone)."""
import asyncio
import logging
import sys
import types

sys.path.insert(0, sys.argv[1])
from meshcore import EventType  # noqa: E402
import modules.repeater_manager as rm  # noqa: E402

fails = []


def check(ok, what):
    print(("  ok    " if ok else "  FAIL  ") + what)
    if not ok:
        fails.append(what)


class Cap(logging.Handler):
    def __init__(self):
        super().__init__(); self.lines = []

    def emit(self, r):
        self.lines.append((r.levelname, r.getMessage()))


cap = Cap()
log = logging.getLogger("stale-test"); log.addHandler(cap); log.setLevel(logging.DEBUG)

answers = {"aa": types.SimpleNamespace(type=EventType.OK, payload={}),
           "bb": types.SimpleNamespace(type=EventType.ERROR, payload={"error_code": 2}),
           "cc": types.SimpleNamespace(type=EventType.ERROR, payload={"error_code": 6})}


async def remove_contact(key):
    return answers[key]

contacts = {k: {"public_key": k, "name": k.upper()} for k in answers}
mc = types.SimpleNamespace(contacts=contacts, commands=types.SimpleNamespace(remove_contact=remove_contact))
m = object.__new__(rm.RepeaterManager)
import configparser  # noqa: E402
m.bot = types.SimpleNamespace(meshcore=mc, config=configparser.ConfigParser())
m.logger = log
m._stale_removal_failures = {}
m.log_purging_action = lambda *a, **k: None


async def nosleep(_):
    return None
rm.asyncio.sleep = nosleep

stale = [{"name": k.upper(), "public_key": k, "days_stale": 30} for k in answers]
n = asyncio.run(m._remove_stale_contacts(stale))
check(n == 2, f"OK and 'not found' both count as removed ({n})")
check(set(contacts) == {"cc"}, f"removed and gone contacts leave meshcore.contacts ({sorted(contacts)})")
check(m._stale_removal_failures == {"cc": 1}, f"only a real refusal counts as a failed attempt ({m._stale_removal_failures})")
warn = [t for lvl, t in cap.lines if lvl == "WARNING"]
check(len(warn) == 1 and "CC" in warn[0], f"one warning, for the real refusal only ({warn})")
check(any("BB was already gone" in t for _, t in cap.lines), "the 'not found' contact gets an info line")

print(f"\n{len(fails)} fouten")
sys.exit(1 if fails else 0)
