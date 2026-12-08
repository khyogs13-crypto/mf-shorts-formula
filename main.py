"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes a compact, repeatable formula for making AI Shorts (60 seconds or
under) to /output/entry.txt: the exact first-two-seconds hook template, the
caption system, the second-by-second retention beat map, and the tool chain
with exact settings - applied beat by beat to the example Short "I Let My AI
Farm a Testnet While I Slept" (30 seconds, faceless), and carried into the
next Short in the series. Deterministic: the same text every run.
"""

import os

FORMULA = (
    "HOOK 0-2s: 6:00 alarm; 'My AI farmed while I slept.' Loop: how much? "
    "CAP: word-by-word bold sans; yellow $/nums=money, low-center. "
    "BEATS: 0-6 alarm/balance, 6-18 2:00/3:30/5:00 1 line, 18-24 failure, "
    "24-30 balance+'Tomorrow: sold?' TOOLS: 9:16 AI+TTS+CapCut, cut; "
    "reuse next."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {path} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
