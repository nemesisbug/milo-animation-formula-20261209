"""Write the Milo animation formula entry to the output directory."""

import os

ENTRY = (
    "MILO LOCK (paste verbatim each prompt): Milo, small orange tabby cat, "
    "cream muzzle/belly/paws, striped tail, teal scarf, amber eyes, round "
    "head, short legs, "
    "2D storybook style, soft gouache, thick clean outlines. "
    "SCENE LOCK: same rainy cobblestone street, blue-grey dusk, warm shop "
    "windows, wet reflections; only camera moves. "
    "SOUND LOCK: gentle rain, soft piano, tiny bell on scarf, no dialogue. "
    "TOOL CHAIN: image model (fixed seed, character + style reference sheets) "
    "-> image-to-video (5s/clip, low motion, 16:9) -> edit and upscale. "
    "BEATS: 1 Milo shelters under an awning, spots a dim paper lantern. "
    "2 Pads through puddles, scarf dripping, follows the faint glow. "
    "3 Nudges the lantern; fireflies rise around him. "
    "4 Lantern flares warm gold, rain sparkles, Milo sits proud, bell rings. "
    "NEGATIVE: no redesign, extra limbs, morphing scarf, text, watermark, "
    "style shift, daylight. "
    "CHECK every clip: markings, scarf and eyes identical, lantern shape and "
    "palette fixed; regenerate drifted frames."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
