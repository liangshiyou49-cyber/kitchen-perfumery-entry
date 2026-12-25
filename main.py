"""Kitchen Perfumery entry: write the Santal-inspired formula to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000

ENTRY = (
    "Santal-inspired 100g concentrate: top: cardamom 6g, violet leaf accord 4g, "
    "pink pepper 2g. Heart: iris butter accord 10g, ambrette seed 8g, papyrus "
    "accord 6g. Base: sandalwood oil 28g, cedarwood 14g, leather accord 8g, "
    "amber accord 14g. Dilute 18g concentrate in 82g perfumer's alcohol (18%). "
    "Mix base, heart, top; rest 48h, add alcohol, macerate 4 weeks dark, shake "
    "weekly, chill-filter. Patch test inner elbow 24h; avoid broken skin, eyes, "
    "pregnancy; flammable, keep from children."
)

def main() -> None:
    """Validate the entry length, write it out, and report what was written."""
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(ENTRY)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters written to {OUTPUT_PATH}]")


if __name__ == "__main__":
    main()
