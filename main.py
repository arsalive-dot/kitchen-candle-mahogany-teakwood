import os

ENTRY = """Mahogany Teakwood Inspired-By Candle (original, public notes only)
One 240 ml amber jar, 70 mm wide. Need: 200 g soy wax flakes; 20 g fragrance (10% load): 8 g rich mahogany, 6 g black teakwood, 4 g dark oak, 2 g frosted lavender; one 2 g ECO-10 cotton wick, 15 cm, with sticker; thermometer, heatproof jug.
1. Stick wick dead-centre, peg it upright across the rim; warm jar briefly so wax grips glass.
2. Melt wax in jug set in simmering water to 75C, stirring; keep water out.
3. Off heat at 60C, add fragrance; stir slowly 2 minutes, scraping base. Mahogany and teakwood give warm wood, oak deepens it, lavender is a cool frost on top, not soap.
4. Pour at 55C slowly down jug side to avoid bubbles; recentre wick. Cool untouched 24 hours on a level board.
5. Lid, cure 12 days, trim wick to 5 mm before first burn.
Safety: burn on a heatproof surface away from curtains and drafts, never unattended or over 4 hours; stop with 12 mm wax left.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
