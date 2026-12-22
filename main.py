import os
from pathlib import Path

TEXT = (
    "Golden Hour, original J'adore-inspired kitchen perfume (25.00g: 5.00g fragrance oils/20% + 20.00g perfumer alcohol), not proprietary copy.\n"
    "Soft musky base: musk 0.30g, vanilla 0.20g, cedar 0.15g, blackberry 0.10g.\n"
    "White-floral heart: jasmine 0.55g, lily-of-the-valley 0.40g, tuberose 0.35g, rose 0.30g, freesia 0.25g, plum 0.25g, orchid 0.20g, violet 0.15g.\n"
    "Bright fruity top: pear 0.35g, bergamot 0.35g, magnolia 0.30g, peach 0.30g, melon 0.25g, mandarin 0.25g.\n"
    "At your kitchen table, tare bottle on scale; add base, swirl, stir in heart, then half the alcohol. "
    "Rest 1h, add top last with rest, cap, shake gently, label date. "
    "Macerate 14 days in the dark, shake daily; day-7 checkpoint sniff; chill-filter if cloudy. "
    "Opens juicy-bright, blooms radiant white-floral, dries to a clean warm musky trail. "
    "Patch-test a spray inside elbow; wait 24 hours before wearing."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
