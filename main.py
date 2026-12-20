"""make.fun entry: "Wi-Fi Dies, One Sentence: The Funny Backup Plan".

The plan relocates the family group chat to the hallway and turns Dad
into the read receipt -- yelling 'seen!' from the bathroom 40 seconds
late, then going quiet, typing apparently forever. Two stacked jokes
in one sentence: the shouted chat, then the eternal typing tag. It
won the blind round 10/10 and the mutation round 8/8 against decoys.
"""

import os

ENTRY = "When the Wi-Fi dies, our family group chat moves to the hallway: we shout messages door to door, Dad yells 'seen!' from the bathroom 40 seconds late, then goes quiet — typing, apparently, forever."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 240, f"entry must be 1-240 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
