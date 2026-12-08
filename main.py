"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to /output/entry.txt (UTF-8, 1-1000 chars).
Deterministic, no network, no secrets, reads nothing outside this repo.
"""

import os

FORMULA = """TEMPLATE: [CHAR]+[ACTION]+[PLACE]+[LIGHT]+[CAM]+[SOUND]; paste CHAR+SOUND verbatim every prompt.
CHAR (locked): Milo, orange tabby kitten, green eyes, cream belly, red collar+brass bell, round head, short legs, head:body 1:1.5. Same ref sheet, seed 42, every scene.
S1 Rainy street: Milo shelters under an awning, rain streaks, neon reflections; dolly-in, eye level.
S2 Alley: Milo follows a warm glow, puddles mirror amber; low tracking shot.
S3 Lantern shop: old keeper lights a paper lantern; close-up, Milo's eyes widen.
S4 Glow: lantern lifts, rain stops, Milo smiles; crane-up wide, gold wash.
SOUND (locked): rain loop -18dB, lantern hum 220Hz, soft piano+strings 70bpm, no dialogue, one meow.
WORKFLOW: storyboard>ref sheet>stills (Midjourney v6, --ar 16:9 --seed 42)>Runway Gen-4, 5s clips, 24fps, CFG 7>Topaz 4K>DaVinci teal-orange grade, rain grain.
VISUALS: teal-blue night, amber lantern key light, rim light on fur, shallow depth of field, same palette first to last frame."""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
