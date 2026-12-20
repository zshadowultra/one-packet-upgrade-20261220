"""Write the scallion-oil noodle upgrade to the submission output file.

The sentence proposes one topping: freshly fried scallions with their oil.
Frying supplies the mechanism behind the change in the finished bowl.
The oil carries onion aroma through the broth and coats the noodles.
Golden scallion edges add a crisp texture beside the soft noodles.
Those details give the reader specific smells, surfaces, and textures.
A tablespoon of oil keeps the quantity concrete for a home cook.
Scallions are an ordinary ingredient rather than a specialty purchase.
Sizzling and pouring keep the preparation to two straightforward actions.
The wording names the action and its result within a single sentence.
The character limit applies to ENTRY alone, excluding this explanation.
"""

import sys
from pathlib import Path

ENTRY = "Sizzle thinly sliced scallions in a tablespoon of oil until golden, then pour oil and all over the noodles for sweet onion aroma, a glossy broth and crisp, toasty edges."

# Keep the submitted sentence intact; the rationale belongs outside its text.
# Its opening verb makes the cooking step explicit instead of praising the bowl.
# Sweet onion aroma describes flavor without relying on a vague quality claim.
# Glossy broth and crisp edges describe two changes the packet alone lacks.
assert 1 <= len(ENTRY) <= 180

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    # Create the required destination even when the output directory is absent.
    output.parent.mkdir(parents=True, exist_ok=True)
    # Write only the sentence, with no heading or explanatory text attached.
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    # Keep run diagnostics separate from the sentence printed on standard output.
    print(f"Saved {len(ENTRY)} characters to {output}", file=sys.stderr)
