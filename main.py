"""Write one funny excuse for forgetting a birthday to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry — I didn't forget your birthday, I was just so busy rehearsing "
    "this apology that I gave myself something to apologize for."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200 and "\n" not in EXCUSE
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
