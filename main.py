"""Write the product-photo prompt formula entry to /output/entry.txt.

The entry is one fill-in formula (every photographic decision a labelled
slot with a concrete default) plus one filled example, under the gate of
780 characters and 120 words.
"""
import os

ENTRY = 'FORMULA: Studio e-commerce photo of [product], [camera angle: 45-degree front three-quarter] through [lens: 85mm], centered, filling 70% of frame, top third empty for a headline. On [background: seamless matte backdrop with matching surface], lit by [lighting: large softbox upper-left, white fill card right], in [style: clean catalog realism]: true colors, crisp label, soft contact shadow, faint reflection below. No hands, text, watermark, extra props, warped logo, or duplicates. Swap only [product] and backdrop color; keep every other slot fixed.\nEXAMPLE: Matte-black 350ml steel bottle, cream label, sage seamless backdrop, 45-degree view, 85mm, softbox upper-left, headline space above, faint reflection below.\n'


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
