#!/usr/bin/env python3
"""One line about life with AI assistants — waking up in installments."""
import os

LINE = "At 6:03 a.m. Siri heard '10 more minutes' and set 10 alarms a minute apart; I now wake up in installments."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
