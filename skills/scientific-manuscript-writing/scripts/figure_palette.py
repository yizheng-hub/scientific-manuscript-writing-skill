"""Read swatches in display order. Check source colours before alpha compositing."""
from pathlib import Path
import xml.etree.ElementTree as ET
from matplotlib.colors import to_hex, to_rgba_array
from matplotlib.lines import Line2D
from matplotlib.collections import Collection
from matplotlib.patches import Patch
from matplotlib.text import Text
from matplotlib.image import AxesImage

def groups():
    root = ET.parse(Path(__file__).resolve().parents[1]/"assets/figure-palette.svg")
    result = {g.attrib["id"]: tuple(e.attrib["fill"].upper() for e in g.findall("{*}rect"))
              for g in root.findall("{*}g")}
    if list(result) != [f"G{i:02}" for i in range(1,21)] or any(
            len(v) != (3 if k in ("G08","G09","G10","G13") else 2) for k,v in result.items()):
        raise ValueError("Invalid palette groups")
    return result


def swatches():
    return [c for group in groups().values() for c in group]


def allow_density(artist, reason):
    from matplotlib.collections import PathCollection
    if not isinstance(artist, (Line2D, PathCollection)) or not reason.strip():
        raise ValueError("Document dense paths or scatter only")
    artist._density_reason = reason


def check_palette(fig):
    fig.canvas.draw()
    allowed = set(swatches()) | {"#000000", "#FFFFFF"}
    bad = set()
    def inspect(value):
        if value is None:
            return
        for rgba in to_rgba_array(value):
            if 0 < rgba[3] < 1 and not getattr(obj, "_density_reason", None):
                bad.add("translucent " + type(obj).__name__)
            if rgba[3] and to_hex(rgba).upper() not in allowed:
                bad.add(to_hex(rgba).upper())
    for obj in fig.findobj():
        if not obj.get_visible():
            continue
        alpha = obj.get_alpha()
        if (isinstance(obj, (Text, Line2D, AxesImage)) and alpha is not None
                and not getattr(obj, "_density_reason", None)):
            import numpy as np
            if np.any((np.asarray(alpha) > 0) & (np.asarray(alpha) < 1)):
                bad.add("translucent " + type(obj).__name__)
        if isinstance(obj, Text) and obj.get_text():
            inspect(obj.get_color())
        elif isinstance(obj, Line2D):
            if obj.get_linestyle() != 'None':
                inspect(obj.get_color())
            if obj.get_marker() not in ('None', None, '', ' '):
                inspect(obj.get_markerfacecolor())
                inspect(obj.get_markeredgecolor())
        elif isinstance(obj, (Patch, Collection)):
            inspect(obj.get_facecolor())
            if isinstance(obj, Collection) or obj.get_linewidth():
                inspect(obj.get_edgecolor())
        elif isinstance(obj, AxesImage) and obj.get_array().ndim == 2:
            inspect(obj.to_rgba(obj.get_array()).reshape(-1,4))
    if bad:
        raise ValueError("Outside approved palette: " + ", ".join(sorted(bad)))

def flat_colours(path):
    """Screen repeated solid interiors. Review blends manually against source."""
    import numpy as np
    from PIL import Image
    pixels = np.asarray(Image.open(path).convert("RGB"), dtype=int)
    rgb = pixels @ [65536,256,1]
    mid = rgb[1:-1,1:-1]
    flat = (mid == rgb[:-2,1:-1]) & (mid == rgb[2:,1:-1]) & (mid == rgb[1:-1,:-2]) & (mid == rgb[1:-1,2:])
    values, counts = np.unique(mid[flat],return_counts=True)
    return {f"#{v:06X}": int(n) for v,n in zip(values,counts)
            if n >= 40 and v not in (0,16777215)}


def check_render(path, reviewed=None):
    """Flag every repeated foreign fill, including mixed approved and foreign inks."""
    reviewed = reviewed or {}
    unexpected = set(flat_colours(path)) - set(swatches())
    unresolved = [c for c in sorted(unexpected) if not reviewed.get(c, "").strip()]
    if unresolved:
        raise ValueError("Review off-palette interiors: " + ", ".join(unresolved))
    return sorted(unexpected)
