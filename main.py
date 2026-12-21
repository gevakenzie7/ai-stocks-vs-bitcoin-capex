"""One committed 12-month call: AI stocks over Bitcoin.

Mechanism: the dated, measured AI capex wave becomes earnings, while
Bitcoin has no cash flow and must recruit new buyers at high rates.
"""

import os

ENTRY = (
    "AI stocks win the next 12 months: ~$6T of 2025-30 capex turns "
    "into earnings, while Bitcoin has no cash flow and must recruit "
    "new buyers with the Fed at 4.00-4.25%."
)


assert len(ENTRY) == 163, len(ENTRY)
assert 1 <= len(ENTRY) <= 180 and "\n" not in ENTRY
assert ENTRY.startswith("AI stocks win the next 12 months:")
assert "~$6T of 2025-30 capex turns into earnings" in ENTRY
assert "Bitcoin has no cash flow" in ENTRY
assert "must recruit new buyers" in ENTRY
assert ENTRY.endswith("with the Fed at 4.00-4.25%.")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
