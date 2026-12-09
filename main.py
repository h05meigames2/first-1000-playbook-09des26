# SPDX-License-Identifier: MIT
"""Write the First $1,000 Playbook entry to /output/entry.txt."""

import os

ENTRY = (
    "Day 1: pick one offer - AI-built landing pages plus 3 follow-up emails "
    "for local service businesses (dentists, gyms, salons) at $250 flat, "
    "50% upfront. The agent scrapes Google Maps for 200 local businesses "
    "with no website or a broken one, drafts a personalised 2-line pitch "
    "with a mock homepage, and sends 50 cold emails a day from your Gmail. "
    "Days 2-3: expect about 5% replies and 2% closes, so 2 clients by day 3: "
    "$250 deposits in, $250 each on delivery. Days 4-5: the agent builds each "
    "site in under an hour from a template; you review and send it. "
    "Days 6-7: repeat outreach to a fresh list and close 2 more. "
    "Total: 4 clients x $250 = $1,000. "
    "Cost to start: $0 (free agent tier, Gmail, free hosting). "
    "First action today: list 20 businesses in your town with no website."
)


def main() -> None:
    # Gate check: the entry must be 1-900 characters of UTF-8 text.
    if not 1 <= len(ENTRY) <= 900:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-900")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
