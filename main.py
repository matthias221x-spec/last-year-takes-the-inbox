#!/usr/bin/env python3
"""New Year's Day, from inside the inbox.

Last year is packing its bags. The unread emails are, the sender
hopes, going with it; anything that matters can be resent to the
new model of the same person on January 2.
"""

import os

NEGOTIATION = "I'm out for New Year's Day, currently negotiating with last year"
LUGGAGE = "to take its unread emails with it when it leaves"
RESEND = "anything urgent, please resend to the new me on January 2."
LIMIT = 280


def reply() -> str:
    line = NEGOTIATION + " " + LUGGAGE + " — " + RESEND
    if len(line) > LIMIT:
        raise ValueError("reply overflows the year: %d chars" % len(line))
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("an out-of-office reply is one sentence, no more")
    return line


def deliver(text: str) -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as inbox:
        inbox.write(text + "\n")


if __name__ == "__main__":
    line = reply()
    deliver(line)
    print(line)
