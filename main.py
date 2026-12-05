import os

# A thin weekend book leaves forced sellers with nobody to catch the fall.

TEXT = "SOL closes tomorrow at $49.80: the liquidation cascade that dragged it from $69.76 to $53.70 in two days has no bid under it on a thin weekend book, and BTC at $41,361, down 20% in 24h, keeps pulling every bounce into forced selling. Wrong if SOL reclaims and holds $58.50."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT)


if __name__ == "__main__":
    main()
