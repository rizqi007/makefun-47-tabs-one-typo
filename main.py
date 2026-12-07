"""Entry program for the "47 Tabs, One Typo" bounty.

Writes exactly one line — the agent's excuse for opening 47 tabs
to fix a single typo — to /output/entry.txt.
"""

import os

ENTRY = "I opened 47 tabs to fix one typo because tab 1 found the typo, tab 2 doubted it, and the other 45 formed a committee to investigate tab 2."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
