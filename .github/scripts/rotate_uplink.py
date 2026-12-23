#!/usr/bin/env python3
"""ghost protocol :: rotates the spoofed 'last seen' line in README.md.

Every IP comes from the RFC 5737 documentation ranges (192.0.2.0/24,
198.51.100.0/24, 203.0.113.0/24). They route nowhere. Neither do I.
"""
import datetime
import random
import re
import sys

EXIT_NODES = [
    ("Reykjavík", "IS"), ("Zürich", "CH"), ("Tallinn", "EE"), ("Bucharest", "RO"),
    ("Amsterdam", "NL"), ("Helsinki", "FI"), ("Oslo", "NO"), ("Montréal", "CA"),
    ("Panama City", "PA"), ("Singapore", "SG"), ("Tokyo", "JP"), ("Seoul", "KR"),
    ("Frankfurt", "DE"), ("Stockholm", "SE"), ("Luxembourg", "LU"), ("Prague", "CZ"),
    ("McMurdo Station", "AQ"), ("Low Earth Orbit", "LEO"), ("Mariana Trench", "??"),
]
NETS = ["192.0.2", "198.51.100", "203.0.113"]
OUTCOMES = [
    "trace failed", "trace dropped at hop 3", "signal lost", "attribution: none",
    "fingerprint: inconclusive", "honeypot detected · rerouting", "packets: 0 returned",
]

START, END = "<!--UPLINK:START-->", "<!--UPLINK:END-->"


def main(path: str) -> int:
    rng = random.SystemRandom()
    city, cc = rng.choice(EXIT_NODES)
    ip = f"{rng.choice(NETS)}.{rng.randint(1, 254)}"
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    line = (f'<p align="center"><code>⟨ last seen {now} · exit node {ip} ({city}, {cc}) · '
            f'{rng.randint(3, 9)} hops · {rng.choice(OUTCOMES)} ⟩</code></p>')

    with open(path, encoding="utf-8") as f:
        readme = f.read()

    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(readme):
        print(f"markers {START} / {END} not found in {path}", file=sys.stderr)
        return 1

    updated = pattern.sub(lambda _: f"{START}\n{line}\n{END}", readme, count=1)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(updated)
    print(line)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "README.md"))
