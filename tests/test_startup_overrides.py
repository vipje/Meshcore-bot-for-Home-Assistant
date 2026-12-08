"""Plugin cards show what an add-on option or override.ini sets again at every start (GitHub issue #1, 1.6.2:
"activated plugins deactivate themselves over night").

Since 1.7.0 this uses upstream's own mechanism (v1.3.0, modules/managed_keys.py): generate_config.py writes
ha_managed_keys.json (a list of [section, key] pairs), run.sh exports its path as MESHCORE_HA_MANAGED_KEYS, and the
Plugins page shows those settings as read-only ("managed") and refuses to save over them.
Usage: test_startup_overrides.py <simulated tree>.
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

TESTS = pathlib.Path(__file__).resolve().parent
GEN = str(TESTS.parent / "meshcore-bot" / "generate_config.py")
RUN_SH = TESTS.parent / "meshcore-bot" / "run.sh"
FIXTURES = TESTS / "fixtures"
TREE = sys.argv[1] if len(sys.argv) > 1 else os.environ["SIM_TREE"]

fails = []


def check(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


opts = json.load(open(FIXTURES / "options_sample.json"))
opts.setdefault("commands", {})
opts["commands"]["enable"] = ["joke"]
opts["commands"]["disable"] = ["aurora"]
opts.setdefault("advanced", {})
opts["advanced"]["extra_config"] = ["Sports_Command.enabled = false"]

data, user = tempfile.mkdtemp(), tempfile.mkdtemp()
with open(f"{data}/options.json", "w") as fh:
    json.dump(opts, fh)


def start():
    r = subprocess.run([sys.executable, GEN, f"{data}/options.json", f"{data}/config.ini", data, user],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def managed():
    return {tuple(p) for p in json.load(open(f"{data}/ha_managed_keys.json", encoding="utf-8"))}


start()
with open(f"{user}/override.ini", "a") as fh:
    fh.write("\n[Path_Command]\nenabled = false\nmax_hops_shown = 3\n")
start()
m = managed()
check(("Joke_Command", "enabled") in m and ("Aurora_Command", "enabled") in m, "Commands → Enable / Disable are managed")
check(("Sports_Command", "enabled") in m, "an Extra config line is managed")
check(("Path_Command", "enabled") in m and ("Path_Command", "max_hops_shown") in m, "override.ini: every key managed")
check(not any(s == "Bot" and k == "bot_name" for s, k in m), "ordinary generated options are not managed")
check(not os.path.exists(f"{data}/startup_overrides.json"), "the old startup_overrides.json is no longer written")

opts["commands"]["disable"] = []
with open(f"{data}/options.json", "w") as fh:
    json.dump(opts, fh)
open(f"{user}/override.ini", "w").write("")
start()
check(not any(s in ("Aurora_Command", "Path_Command") for s, _ in managed()), "removed from the option: no longer managed")

run_sh = RUN_SH.read_text(encoding="utf-8")
check("export MESHCORE_HA_MANAGED_KEYS=/data/ha_managed_keys.json" in run_sh, "run.sh tells the bot and viewer the file")

# ------------------------------------------------------------------ upstream's card API reads it
os.environ["MESHCORE_HA_MANAGED_KEYS"] = f"{data}/ha_managed_keys.json"
sys.path.insert(0, TREE)
os.chdir(TREE)
from modules import managed_keys as MK  # noqa: E402

keys = MK.load_managed_keys()
check(MK.is_managed("Joke_Command", "enabled", keys) and MK.is_managed("joke_command", "ENABLED", keys),
      "upstream reads the pairs (section and key in any case)")
check(not MK.is_managed("Bot", "bot_name", keys), "upstream: an ordinary option stays editable")

print(f"\n{len(fails)} failures")
sys.exit(1 if fails else 0)
