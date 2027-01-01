"""Validate live Matplotlib artists before export. See references/figure-layout.md."""

import re
from itertools import combinations
from math import isfinite
from string import ascii_lowercase

import numpy as np
from matplotlib import font_manager
from matplotlib.collections import PathCollection
from matplotlib.container import BarContainer
from matplotlib.legend import Legend
from matplotlib.text import Text
from matplotlib.transforms import Bbox


class LayoutError(ValueError):
    """Blocking failures. Only identifiers and geometry are reported."""


def _data_hit(ax, box, renderer):
    for line in ax.lines:
        if not line.get_visible():
            continue
        path = line.get_transform().transform_path(line.get_path())
        if line.get_linestyle() not in ("None", "", " "):
            if path.intersects_bbox(
                box.padded(renderer.points_to_pixels(line.get_linewidth() / 2)),
                filled=False,
            ):
                return True
        if line.get_marker() not in (None, "None", "", " "):
            area = box.padded(renderer.points_to_pixels(line.get_markersize() / 2))
            if any(area.contains(*point) for point in path.vertices):
                return True
    for patch in ax.patches:
        if patch.get_visible() and patch.get_transform().transform_path(
            patch.get_path()
        ).intersects_bbox(box):
            return True
    for art in ax.collections:
        if not art.get_visible():
            continue
        if isinstance(art, PathCollection) and len(art.get_sizes()):
            points = art.get_offset_transform().transform(art.get_offsets())
            sizes = np.resize(art.get_sizes(), len(points))
            for point, size in zip(points, sizes):
                if box.padded(renderer.points_to_pixels(np.sqrt(size) / 2)).contains(
                    *point
                ):
                    return True
        else:
            for path in art.get_paths():
                if (
                    art.get_transform()
                    .transform_path(path)
                    .intersects_bbox(box, filled=False)
                ):
                    return True
    return False


def validate_figure_layout(
    fig, panels, legends=None, *, title_pt=12, body_pt=11, auxiliary=(), peer_grid=None, primary=None
):
    """Raise LayoutError on failure. Return measurements and visual-review flags.

    panels: ordered (Axes, Text) pairs. Include every main panel.
    legends: {Legend: ([associated axes], 'bottom'|'top'|'left'|'right'|'inside')}.
    Use the final Agg canvas size and DPI. No changes to artist styling.
    """
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    pt = renderer.points_to_pixels(1)
    panels = list(panels)
    if not 1 <= len(panels) <= 26:
        raise LayoutError("Declare 1–26 panels in reading order")
    legends = {} if legends is None else legends
    issues, review, gaps = [], [], []
    axes = [ax for ax, _ in panels]
    headers = [t for _, t in panels]
    if len(set(axes)) != len(axes) or len(set(headers)) != len(headers):
        raise LayoutError("Each panel needs its own axes and title object")
    if any(ax not in fig.axes or not ax.get_visible() for ax in axes):
        raise LayoutError("Unknown or hidden panel")
    if set(axes) & set(auxiliary) or set(axes) | set(auxiliary) != {
        a for a in fig.axes if a.get_visible()
    }:
        raise LayoutError(
            "Declare all visible axes, including auxiliary color bars and insets"
        )
    by_id = dict(zip(ascii_lowercase, axes))
    if primary is not None and primary not in by_id:
        raise LayoutError("Unknown primary panel")
    if peer_grid is None:
        if len(axes) > 1:
            review.append("Declare peer_grid for alignment or document a specialist layout")
    else:
        rows = list(peer_grid)
        ids = [key for row in rows for key in row]
        if (not ids or len(set(map(len, rows))) != 1 or len(ids) != len(set(ids))
                or set(ids) != set(by_id) - {primary}):
            raise LayoutError("Declare each peer exactly once in a rectangular grid")
        for groups, edges in [(rows, ("y0", "y1")), (zip(*rows), ("x0", "x1"))]:
            for group in groups:
                for edge in edges:
                    values = [getattr(by_id[key].bbox, edge) for key in group]
                    if max(values) - min(values) > .5 * pt:
                        issues.append(f"Peer alignment {''.join(group)}: {edge} differs by >0.5 pt")
    visible = [a for a in fig.findobj(Legend) if a.get_visible()]
    if set(legends) != set(visible):
        raise LayoutError("Declare every visible legend with its owners and side")
    # Matplotlib retains tick artists outside the view limits even when not drawn.
    hidden_ticks = set()
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            lo, hi = sorted(axis.get_view_interval())
            tol = (hi - lo) * 1e-10
            for tick in axis.get_major_ticks() + axis.get_minor_ticks():
                if (
                    not ax.axison
                    or not axis.get_visible()
                    or not lo - tol <= tick.get_loc() <= hi + tol
                ):
                    hidden_ticks.update((tick.label1, tick.label2))
    texts = {
        t: t.get_window_extent(renderer)
        for t in fig.findobj(Text)
        if t not in hidden_ticks
        and t.get_visible()
        and t.get_text().strip()
        and t.get_window_extent(renderer).overlaps(fig.bbox)
    }

    def font_ok(t):
        return (
            font_manager.FontProperties(
                fname=font_manager.findfont(t.get_fontproperties())
            ).get_name()
            == "Times New Roman"
        )

    # Review visible Cartesian marks only. Historical plates may retain outward ticks.
    for letter, ax in zip(ascii_lowercase, axes):
        if ax.name != "rectilinear" or not ax.axison:
            continue
        for axis in (ax.xaxis, ax.yaxis):
            if not axis.get_visible():
                continue
            lo, hi = sorted(axis.get_view_interval())
            if any(
                lo <= tick.get_loc() <= hi and tick.get_visible()
                and tick.get_tickdir() != "in"
                and any(line.get_visible() and line.get_markersize() > 0
                        for line in (tick.tick1line, tick.tick2line))
                for tick in axis.get_major_ticks()
            ):
                review.append(f"{letter}: check {axis.axis_name} major ticks against inward default")
    redesign = []
    curves = [k for k, ax in by_id.items() if any(
        line.get_visible() and line.get_linestyle() not in ("None", "", " ")
        and len(line.get_xdata()) >= 3 for line in ax.lines)]
    if len(curves) >= 3 and 2 * len(curves) >= len(axes):
        redesign.append(f"Repeated curves {','.join(curves)}: compare a different encoding")
    bar_panels = []
    for letter, ax in zip(ascii_lowercase, axes):
        bars = [patch for group in ax.containers if isinstance(group, BarContainer)
                for patch in group.patches if patch.get_visible()]
        if not bars:
            continue
        bar_panels.append(letter)
        if len(bars) <= 6:
            redesign.append(f"{letter}: {len(bars)} visible bars, compare a compact alternative")
    if len(bar_panels) >= 2 and 2 * len(bar_panels) >= len(panels):
        redesign.append(f"Figure: bar panels {', '.join(bar_panels)} require a whole-figure comparison")
    boxes = {}
    space = {}
    for letter, (ax, t) in zip(ascii_lowercase, panels):
        if (
            not isinstance(t, Text)
            or t not in texts
            or t.axes not in (None, ax)
            or (t.axes is None and t not in fig.texts)
        ):
            raise LayoutError(f"{letter}: missing, hidden or unrelated Text object")
        if not re.fullmatch(r"\(" + letter + r"\) \S[^\r\n]*", t.get_text()):
            issues.append(
                f"{letter}: require one Text object starting with ({letter}) and one space"
            )
        if (
            t.get_alpha() == 0
            or not font_ok(t)
            or t.get_fontsize() != title_pt
            or t.get_weight() not in ("bold", "heavy", 700, 800, 900)
        ):
            issues.append(f"{letter}: check title family, size and bold weight")
        # Compare the cost of labels with usable plot space at final print size.
        space[letter] = dict(width_pt=round(ax.bbox.width / pt, 2),
                             height_pt=round(ax.bbox.height / pt, 2))
        for side, labels, dim, extent in (
            ("y", ax.get_yticklabels(), "width", ax.bbox.width),
            ("x", ax.get_xticklabels(), "height", ax.bbox.height),
        ):
            bounds = [texts[label] for label in labels if label in texts]
            cost = max((getattr(box, dim) for box in bounds), default=0)
            space[letter][side + "_label_pt"] = round(cost / pt, 2)
            if cost > .20 * extent:
                redesign.append(f"{letter}: compare {side} label layout and reclaim {dim}")
            if any(a.overlaps(b) for a, b in combinations(bounds, 2)):
                issues.append(f"{letter}: overlapping {side} tick labels")
            if any(not fig.bbox.padded(.01).contains(*point)
                   for box in bounds for point in box.get_points()):
                issues.append(f"{letter}: clipped {side} tick labels")
        for label in ax.texts:
            if label is t or label not in texts:
                continue
            box = texts[label].padded(.5 * pt)
            if _data_hit(ax, box, renderer):
                issues.append(f"{letter}: annotation overlaps data")
            if any(box.overlaps(ob) for other, ob in texts.items() if other is not label):
                issues.append(f"{letter}: annotation overlaps text")
        tb = texts[t]
        if tb.x1 < ax.bbox.x0 or tb.x0 > ax.bbox.x1 or tb.y0 < ax.bbox.y1 - 0.2 * pt:
            issues.append(f"{letter}: header outside its panel or inside plot")
        for other, ob in texts.items():
            if other is not t and tb.overlaps(ob):
                issues.append(f"{letter}: title overlaps another label")
                break
        # Explicit extra artists keep external legends out of the panel envelope.
        extra = [
            a for a in ax.get_default_bbox_extra_artists() if not isinstance(a, Legend)
        ]
        boxes[ax] = Bbox.union(
            [ax.get_tightbbox(renderer, bbox_extra_artists=extra), tb]
        )
        review.append(
            f"{letter}: check summary count, internal occupancy and duplicate encodings"
        )
    for t, box in texts.items():
        if t not in headers and re.fullmatch(
            r"\([a-zA-Z]\)|[a-zA-Z]", t.get_text().strip()
        ):
            if any(
                abs(box.y0 - texts[u].y0) < 3 * pt
                and abs(box.x1 - texts[u].x0) < 54 * pt
                for u in headers
            ):
                issues.append("Detached panel marker near title")
        if not font_ok(t) or t.get_fontsize() not in (body_pt, title_pt):
            review.append("Check body font, size and any approved typography overrides")
    panel_gaps = []
    for x, y in combinations(axes, 2):
        if x.bbox.overlaps(y.bbox):
            issues.append("Main plotting regions overlap")
        elif boxes[x].overlaps(boxes[y]):
            review.append(
                "Panel envelopes intersect: inspect labels and any intentional nesting"
            )
        else:
            first, second = boxes[x], boxes[y]
            same_row = min(first.y1, second.y1) > max(first.y0, second.y0)
            if same_row or min(first.x1, second.x1) > max(first.x0, second.x0):
                direction = "horizontal" if same_row else "vertical"
                gap = max(
                    first.x0 - second.x1,
                    second.x0 - first.x1,
                    first.y0 - second.y1,
                    second.y0 - first.y1,
                )
                panel_gaps.append(
                    (
                        ascii_lowercase[axes.index(x)],
                        ascii_lowercase[axes.index(y)],
                        direction,
                        round(float(gap / pt), 2),
                    )
                )
    for i, lg in enumerate(visible, 1):
        owners, side = legends[lg]
        owners = list(owners)
        if (
            not owners
            or not set(owners).issubset(axes)
            or (lg.axes is not None and lg.axes not in owners)
        ):
            raise LayoutError(f"Legend {i}: invalid owner list")
        b = lg.get_window_extent(renderer)
        if lg.get_frame_on():
            issues.append(f"Legend {i}: frame must be off")
        own_text = set(lg.findobj(Text))
        if any(b.overlaps(box) for t, box in texts.items() if t not in own_text):
            issues.append(f"Legend {i}: overlaps non-legend text")
        if any(
            b.overlaps(prev.get_window_extent(renderer)) for prev in visible[: i - 1]
        ):
            issues.append(f"Legend {i}: overlaps another legend")
        if side == "inside":
            if len(owners) != 1 or not all(
                owners[0].bbox.contains(*p) for p in b.get_points()
            ):
                issues.append(f"Legend {i}: not inside its single owner")
            elif _data_hit(owners[0], b, renderer):
                issues.append(f"Legend {i}: intersects plotted marks")
            review.append(
                f"Legend {i}: visually verify clearance including images, fills and custom artists"
            )
            continue
        group = Bbox.union([boxes[a] for a in owners])
        distances = dict(
            bottom=group.y0 - b.y1,
            top=b.y0 - group.y1,
            left=group.x0 - b.x1,
            right=b.x0 - group.x1,
        )
        if side not in distances:
            raise LayoutError("Unknown legend side")
        gap = distances[side] / pt
        gaps.append(round(float(gap), 2))
        aligned = (
            group.x0 <= b.x0 + b.width / 2 <= group.x1
            if side in ("top", "bottom")
            else group.y0 <= b.y0 + b.height / 2 <= group.y1
        )
        if not aligned or not isfinite(gap) or not 4 - 1e-6 <= gap <= 8 + 1e-6:
            issues.append(
                f"Legend {i}: check owner alignment and gap {gap:.2f} pt (required 4–8 pt)"
            )
        if any(ax.bbox.overlaps(b) for ax in fig.axes if ax.get_visible()):
            issues.append(f"Legend {i}: overlaps plot")
    for ax in axes:
        for t in list(ax.texts) + [ax.title]:
            if (
                t.get_visible()
                and t not in headers
                and re.fullmatch(r"\(?[A-Za-z]\)?", t.get_text().strip())
                and t in texts
                and texts[t].y0 >= ax.bbox.y1 - 3 * pt
            ):
                issues.append("Detached panel marker above axes")
    for left, right in combinations(texts, 2):
        if texts[left].overlaps(texts[right]):
            review.append("Check intersecting text bounds at final output size")
            break
    for artist in headers + visible:
        if not all(
            fig.bbox.padded(0.01).contains(*p)
            for p in artist.get_window_extent(renderer).get_points()
        ):
            issues.append("Header or legend clipped by figure boundary")
    from figure_palette import check_palette
    try:
        check_palette(fig)
    except ValueError as exc:
        issues.append(str(exc))
    review.extend(redesign)
    if issues:
        raise LayoutError("\n".join(dict.fromkeys(issues)))
    return {
        "panel_space_pt": space,
        "redesign_required": redesign,
        "aligned_pair_gaps_pt": panel_gaps,
        "legend_gaps_pt": gaps,
        "review": list(dict.fromkeys(review)),
    }
