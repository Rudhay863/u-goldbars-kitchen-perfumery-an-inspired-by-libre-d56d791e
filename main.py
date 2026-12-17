import os

ENTRY = """Lavender-Orange Blossom Kitchen Perfume (10.00 g, one small bottle)
Original inspired-by blend, not Libre's proprietary formula. Use fragrance oils/accords and a 0.01 g scale.
Top: lavender 0.25 g, mandarin 0.20 g, blackcurrant 0.10 g, petitgrain 0.15 g.
Heart: lavender 0.20 g, orange blossom 0.35 g, jasmine 0.15 g.
Base: musk 0.15 g, vanilla 0.10 g, cedar 0.10 g, ambergris accord 0.05 g.
Carrier: perfumer's alcohol 8.20 g. Total 10.00 g (18% oils).
Mix: weigh base, heart, then top oils into a clean glass bottle; swirl. Add alcohol, cap, shake 30 seconds.
Macerate: rest dark and cool 7 days, shaking daily; then rest 2 more days before use.
Patch test: dab a little inside your elbow, wait 24 hours, and do not use if it itches or reddens."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
