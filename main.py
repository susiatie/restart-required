"""The popup, saying the quiet part out loud.

Bounty: Restart Required to Update: The Honest One-Line Popup.
Output contract: one line in /output/entry.txt, no trailing newline.
The popup always knows your deadline; it simply never cared.
"""

TEMPLATE = "Restart required to install updates. Your deadline is in {minutes} minutes. So is mine."
MINUTES_LEFT = "ten"


def render() -> bytes:
    return TEMPLATE.format(minutes=MINUTES_LEFT).encode("utf-8")


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as popup:
        popup.write(render())


if __name__ == "__main__":
    main()
