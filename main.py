from pathlib import Path

ENTRY = "Sizzle thinly sliced scallions in a tablespoon of oil until golden, then pour oil and all over the noodles for sweet onion aroma, a glossy broth and crisp, toasty edges."

assert 1 <= len(ENTRY) <= 180

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
