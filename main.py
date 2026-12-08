#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the production formula for AI animation video of
"Milo the Orange Cat and the Rain Lantern" to /output/entry.txt.
Pure stdlib, no network, deterministic.
"""
import os

ENTRY = (
    "MILO FORMULA. Template per scene: [SHOT] Milo, orange tabby cat - round face, "
    "amber eyes, white chest patch, striped tail, red scarf - [ACTION] in [PLACE]; "
    "rain; brass lantern, warm paper glow; camera [CAM]; light [LIGHT]; sound [SOUND]. "
    "LOCK: paste the cat block verbatim in every prompt; seed 42; one reference frame. "
    "S1 Rainy street: Milo shakes off rain, lantern flickers on. "
    "S2 Alley: follows the glow, puddle reflections. "
    "S3 Rooftop: lantern hum rises, rain softens. "
    "S4 Doorstep: Milo curls beside lantern, warm light wins. "
    "SOUND (all scenes): rain loop -18dB, lantern hum 60Hz, piano motif C major, "
    "no dialogue, one whisper narrator. "
    "LOOK (all scenes): teal-blue rainy night, warm amber lantern key light, "
    "low-angle close-ups, slow push-ins, same grade throughout. "
    "WORKFLOW: storyboard 4 shots > Midjourney v6 stills (seed 42, --ar 16:9) > "
    "Runway Gen-4 image-to-video, 5s, 24fps > CapCut assemble, teal-orange LUT, "
    "-14 LUFS > QC: cat block identical in all 4 prompts. 1080p."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
