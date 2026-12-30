"""Optional cross-check. Supply the path to a trusted pentagon-dissection checkout.

Uses the public analyze() routine from OpenAI Codex and Cinna Davis.
https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Radii/check.py
The upstream source is not included. Nothing is downloaded by this script.
"""
import argparse
import json
import sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("index", nargs="?", type=int, default=2, choices=(2, 3))
    args = parser.parse_args()
    root = args.checkout.resolve() / "exact"
    if not (root / "verify.py").is_file():
        parser.error("expected exact/verify.py in the supplied checkout")
    sys.path.insert(0, str(root))
    from verify import analyze, point
    index = args.index
    data = json.loads((Path(__file__).resolve().parents[1] / "examples" /
                       f"m{index}.json").read_text(encoding="utf-8"))
    expected = {2: ([0, 0, 3, 1, 20], (3284, 345, 4809, 629)),
                3: ([0, 0, 10, 7, 76], (52378, 985, 46170, 8028))}
    center, counts = expected[index]
    if data["center"] != center or data["rotation_steps"] != 2:
        raise ValueError("wrong pivot or rotation")
    result = analyze([list(map(point, face)) for face in data["convex_cells"]],
                     point(center), 2)
    keys = ("interior_segments", "interior_lines", "convex_cells_per_color", "regions_per_color")
    if tuple(result[k] for k in keys) != counts:
        raise ValueError(result)
    print(f"PASS m{index} via upstream analyze()", result)

if __name__ == "__main__":
    main()
