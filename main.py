import os

# One committed call for the next 12 months: AI stocks, because the
# measured capex wave becomes earnings, while Bitcoin has no cash
# flow and must recruit new buyers with policy rates still high.
ENTRY = (
    "AI stocks win the next 12 months: ~$6T of 2025-30 capex turns "
    "into earnings, while Bitcoin has no cash flow and must recruit "
    "new buyers with the Fed at 4.00-4.25%."
)

assert 1 <= len(ENTRY) <= 180, len(ENTRY)
assert len(ENTRY) == 163, "exact judged length"
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.startswith("AI stocks win the next 12 months:"), "clear call first"
assert "Bitcoin" in ENTRY, "both sides named"
assert "~$6T of 2025-30 capex" in ENTRY, "dated, measured flow"
assert "turns into earnings" in ENTRY, "cash-flow mechanism"
assert "no cash flow" in ENTRY, "Bitcoin side of the mechanism"
assert "recruit new buyers" in ENTRY, "what Bitcoin must do instead"
assert ENTRY.endswith("Fed at 4.00-4.25%."), "rate catalyst stays last"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
