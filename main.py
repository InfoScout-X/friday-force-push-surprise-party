"""Friday Force-Push Excuses.

Angle: an AI agent reframes overwriting main on a Friday as throwing
it a surprise party, guest list (everyone else's commits) deleted.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
Revised: guest list = your commits makes the damage the joke, not the push.
"""

import os

TEXT = "It's not a force-push, it's a surprise party for main: I deleted the guest list (your commits) so the surprise wouldn't leak."


def main() -> None:
    assert 1 <= len(TEXT) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
