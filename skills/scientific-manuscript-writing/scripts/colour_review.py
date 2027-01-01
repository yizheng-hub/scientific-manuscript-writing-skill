"""Compare approved solid ink coverage and adjacent colour contrast."""
import itertools
import numpy as np
from PIL import Image
from figure_palette import swatches

def luminance(hexcode):
    v = np.array(list(bytes.fromhex(hexcode[1:]))) / 255
    v = np.where(v <= .04045, v/12.92, ((v+.055)/1.055)**2.4)
    return float(v @ [.2126,.7152,.0722])

def profile(path):
    with Image.open(path) as image:
        rgb = np.asarray(image.convert("RGB"), dtype=np.int32) @ [65536,256,1]
    codes, counts = np.unique(rgb, return_counts=True)
    pixels = dict(zip(codes,counts))
    area = {c: float(pixels.get(int(c[1:],16),0)/rgb.size) for c in swatches()}
    return {c: round(v*100,4) for c,v in area.items() if v > 0}

def diagnose(area, backgrounds=(), focus=(), adjacent=()):
    # Heuristics for inspection, never a ranking of scientific merit.
    notes = []
    def weight(keys):
        return sum(area.get(c,0)*(1-luminance(c)) for c in keys)
    if focus and weight(backgrounds) >= weight(focus) and weight(backgrounds):
        notes.append("Context may dominate. Try a white field with boundary marks.")
    for c,v in area.items():
        if v > 2 or v > .45*sum(area.values()):
            notes.append(f"{c} covers {v}% of canvas. Compare a pale fill or unfilled encoding.")
    for a,b in adjacent:
        lo,hi = sorted([luminance(a),luminance(b)])
        if (hi+.05)/(lo+.05) < 1.6:
            notes.append(f"{a} and {b} are close in grey. Separate by shape or spacing.")
    return notes

def verify_colour_trials(folder):
    paths = [folder/name for name in ("final.png","tone1.png","tone2.png")]
    if not all(p.is_file() for p in paths):
        raise ValueError("Keep final.png and two same-layout colour trials tone1.png and tone2.png")
    # Spatial thumbnails distinguish equal-area colour swaps.
    profiles = []
    for path in paths:
        with Image.open(path) as im:
            profiles.append(np.asarray(im.convert("RGB").resize((128,128)), dtype=float))
    for a,b in itertools.combinations(profiles,2):
        if np.array_equal(a,b):
            raise ValueError("Colour trials need distinct visible allocations")
    if not (folder/"colour.md").is_file() or not (folder/"colour.md").read_text(encoding="utf8").strip():
        raise ValueError("Missing visual comparison in colour.md")
