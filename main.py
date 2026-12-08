# SPDX-License-Identifier: MIT
"""Write the Milo animation formula to /output/entry.txt.

Deterministic, stdlib-only, offline. The formula text is a single constant;
the program writes it byte-identically on every run.
"""

import os

FORMULA = (
    "FORMULA: Milo the Orange Cat and the Rain Lantern. "
    "TEMPLATE, same order every shot: [CHAR LOCK]+[BEAT]+[LIGHT/CAM]+[SOUND LOCK]. "
    "CHARACTER LOCK (verbatim, every scene): 'Milo, ginger tabby, round face, "
    "big amber eyes, white chest patch, short dark-tipped tail, head:body "
    "1:1.2, soft 3D Pixar-style fur.' "
    "SCENES: 1) Rainy street, dusk: Milo under an awning, looks up. "
    "2) He paws a paper lantern; it lights. "
    "3) Glow spreads, rain turns gold, Milo walks home lit. "
    "SOUND LOCK: rain loop -18dB always; lantern hum 220Hz sine -24dB from "
    "scene 2 on; piano 72BPM A minor, one motif; no dialogue, whispered "
    "narration scene 1 only. "
    "WORKFLOW: 1) Midjourney character sheet, --cref --cw 100, seed 42. "
    "2) Runway Gen-4 keyframes, 24fps, 1280x720, motion 5, locked camera. "
    "3) Topaz 2x upscale; DaVinci: teal shadows, amber highlights, sat +8. "
    "4) Audacity mix to LUFS -14. "
    "LOOK: amber lantern light vs cool blue rain; low-angle close-ups, slow "
    "dolly-in, rain bokeh; same palette, same lens, every frame."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
