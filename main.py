"""Write one deterministic one-line excuse to /output/entry.txt.

Self-contained: no imports from this folder, no network, no secrets, no git reads.
The grader runs: python3 -P -s /bot/main.py
"""

import os

LINE = "DHCP leased your call for 24 hours. I revoked it at 'hello'."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
