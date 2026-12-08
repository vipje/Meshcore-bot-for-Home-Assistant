#!/usr/bin/env python3
"""Source patch: a stale contact the radio no longer has counts as removed, and a removed contact leaves the bot's list.

Found 2026-12-08 on the Problems page: "Failed to remove stale contact: ... Code: 2" for eight contacts, then
"Giving up on stale contact". Error code 2 is the firmware's ERR_CODE_NOT_FOUND: the contact was not on the radio any
more. RepeaterManager._remove_stale_contacts() never takes a removed contact out of meshcore.contacts (the bot's copy
of the radio's list), so the next round picks the same contact again: Mothra was removed at 09:18 and then tried
three more times. The copy also made the contact count too high ("Contact list near limit").
Now a removal that succeeds, or that the radio answers with "not found", takes the contact out of the copy and counts
as removed, without a warning.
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
    "modules/repeater_manager.py",
    """                    if result.type == EventType.OK:
                        removed_count += 1
                        self._stale_removal_failures.pop(public_key, None)
                        self.logger.info(f"✅ Successfully removed stale contact: {contact_name}")
""",
    """                    # (add-on) error code 2 = ERR_CODE_NOT_FOUND: the radio does not have this contact any more
                    _gone = (result.type != EventType.OK and hasattr(result, 'payload')
                             and isinstance(result.payload, dict) and result.payload.get('error_code') == 2)
                    if result.type == EventType.OK or _gone:
                        removed_count += 1
                        self._stale_removal_failures.pop(public_key, None)
                        try:   # (add-on) out of the bot's copy too, or the next round picks it again
                            self.bot.meshcore.contacts.pop(public_key, None)
                        except Exception:
                            pass
                        if _gone:
                            self.logger.info(f"Stale contact {contact_name} was already gone from the radio")
                        else:
                            self.logger.info(f"✅ Successfully removed stale contact: {contact_name}")
""",
)
