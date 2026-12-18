"""Write the three-step burnt-rice rescue to entry.txt."""

import os
from pathlib import Path

# Draft 1: stop the scorch, vent the smoke, lift only the pale layer,
# then let a dry towel catch steam before fluffing. Kept short on
# purpose: every clause either protects texture or cuts burnt smell.
STEPS = (
    "1. Heat off, pot on a cold damp towel, lid cracked away: "
    "scorch stops, smoke vents.",
    "2. Spoon pale top loosely into bowl, no digging/packing, "
    "1 cm over crust.",
    "3. Dry towel over bowl 3 min to catch steam; "
    "fluff with spoon edge.",
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = " ".join(STEPS)
    assert 1 <= len(text) <= 280
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
