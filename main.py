"""Best AI Shorts Formula — entry program.

Writes a complete AI Shorts formula to /output/entry.txt in at most
280 characters: hook lock, caption system, retention beat map and
tool chain. Gate: UTF-8 text, 1 to 280 characters.
"""

import os

FORMULA = (
    "Hook 0-2s: mid-action frame, text 'Wait for second 41', TTS "
    "opens a loop. Captions: word-by-word karaoke, bold white, "
    "keyword yellow, bottom third. "
    "Beats: 3-15 setup, 16 re-hook, 17-40 build, 41 payoff, 56-60 "
    "ending mirrors frame one. Chain: video gen, ElevenLabs, "
    "CapCut, 9:16."
)


def main() -> None:
    text = " ".join(FORMULA.split())
    assert 1 <= len(text) <= 280, f"formula is {len(text)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
