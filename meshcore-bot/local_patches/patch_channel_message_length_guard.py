#!/usr/bin/env python3
"""Hooks the LongReplies card into upstream's channel length guard.

Runs once during the Docker build, right after `git clone` (see
patch_webviewer.py for the shared rationale/mechanics).

Up to upstream v1.1.0 send_channel_message had no length guard: content longer
than the radio's packet budget was cut off silently, mid-word. This patch added
one. Since v1.3.0 upstream has its own guard: it splits to
channel_body_budget() (bot name and flood scope counted) and tags each part
" (i/n)". This patch now only decides how the split is made:

- LongReplies card off (or off for channels): upstream's numbered split, as is.
  modules/long_replies.py still logs its one line about the too-long reply, so
  the Problems page keeps counting them per command.
- LongReplies card on for channels: modules/long_replies.py shapes the reply
  (leave parts out first, split at a separator, at most N parts with a mark),
  without upstream's " (i/n)" tags, since a cut-off reply would otherwise say
  "(1/3)" while only one part goes out.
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
    "modules/command_manager.py",
    """                chunks = self.split_text_into_numbered_utf8_chunks(content, budget)
""",
    """                # (add-on) LongReplies card (modules/long_replies.py): on = leave parts out, split at a
                # separator, at most N parts; off = upstream's numbered split. Logs one line either way.
                from .long_replies import settings as _long_replies_settings, shape as _long_replies_shape
                _lr = _long_replies_settings(self.bot.config)
                if _lr["enabled"] and _lr["channel"]:
                    _split = self.split_text_into_utf8_chunks
                else:
                    def _split(text, max_bytes, *_ignored):
                        return self.split_text_into_numbered_utf8_chunks(text, max_bytes)
                chunks = _long_replies_shape(self.bot, content, budget, "channel", _split, self.logger)
""",
)

patch(
    "modules/command_manager.py",
    """                self.logger.warning(
                    "Channel message to %s exceeds %d UTF-8 bytes (%d); "
                    "auto-splitting into %d chunk(s)",
                    channel,
                    budget,
                    content_bytes,
                    len(chunks),
                )
""",
    """                # (add-on) upstream's split warning left out: modules/long_replies.py logged one line already
""",
)
