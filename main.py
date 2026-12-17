"""The Funniest Three-Word Production Outage Alert.

Exactly three words of alert, then the parenthetical reason.
Cap: 140 characters.
"""

import os

alert = "Cache Said No (it remembered everything except production itself)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(alert)


if __name__ == "__main__":
    main()
