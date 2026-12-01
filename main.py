# Entry: Gravestone Grand Prix
# A drift-racing game where tombstones break rival bones to steal their stats.
import os

PITCH = "Gravestone Grand Prix: Pilot a drift-racing tombstone; collisions break rival bones, granting you their stats."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
# File must contain only the pitch plus a trailing newline because the gate allows 1-140 characters.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")