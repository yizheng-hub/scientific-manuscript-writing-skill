# Live figure layout check

For a new or revised multi-panel Matplotlib figure, run [validate_figure_layout.py](../scripts/validate_figure_layout.py) after layout and before export. Use the source Figure with an Agg-compatible renderer. The validator draws the canvas. Keep the plotting logic in the notebook. Put the skill's scripts directory on the Python import path for preflight, or include the validation code in the notebook. This is a check on live objects. A PNG cannot prove object identity.

The validator flags visible outward or bidirectional major ticks on Cartesian axes for review. Use short inward ticks on new plots. Resolve warnings at the final printed width or record an evidence-based exception. Earlier approved exemplars may retain outward ticks.

## Redesign before approval

A nonempty `report["redesign_required"]` blocks final sign-off. Draft rendering remains available to produce the [matched alternatives](figure-design.md#mandatory-redesign-gate). Review the actual exports and run `check_panel_review.py` for each flagged comparison, including the full plate when flagged. The live check counts visible Matplotlib bar patches, including stacked components. It cannot infer independent estimates, semantic colour conflicts or visual quality. Inspect these even when the list is empty.

## Measured label pressure

Read `panel_space_pt` for the plotting width, height, widest y tick and tallest x tick in points. A tick dimension above one fifth of its corresponding plot dimension triggers a required comparison. This is a screening heuristic. Never wrap automatically or treat a smaller ratio as approval. Visible major tick labels that intersect on the same axis or extend beyond the canvas block export. Inspect the entire aligned group, including secondary axes, manually. Follow the [adaptive decision](figure-design.md#adaptive-layout-decision) even below the threshold.

## Peer geometry

Declare rows with `peer_grid=["ab","cd"]` for four equal peers. For an exceptional enlarged D above or below three peers use `primary="d", peer_grid=["abc"]`. For a leading A beside a column use `primary="a", peer_grid=["b","c","d"]`. Use actual reading order. Every peer must occur once. A missing declaration requires manual review and a documented reason for irregular geometry. Compare both edges in each column and row within 0.5 pt on the drawn canvas. Also inspect equal cell sizes across the regular grid. The script checks axes annotations against text and common marks including error bars. Inspect image pixels, fills, custom artists, displaced spines and final vector exports separately.

## Required declarations

- Pass every main panel as an ordered (Axes, Text) pair. Preserve the Text returned by set_title or a single equivalent call. Each must contain the full header, including one lowercase letter in parentheses and exactly one ordinary space. Never concatenate split artists for validation. Titles must be bold Times New Roman, normally 12 pt. For the compact house profile pass title_pt=10 and body_pt=9. Supply auxiliary axes such as colour bars through auxiliary. Never hide a data panel there.
- Pass every visible Matplotlib Legend with the axes it describes and one side (bottom, top, left, right or inside). For a shared key include exactly its owners. A legend below panels b and c belongs to those two axes. Use a real Legend for keys. Keep frameon=False. For text-only manual keys measure and record clearance separately.
- External gap is the perpendicular distance between the group's rendered bounding box (ticks, labels, header and in-layout annotations included, legend excluded) and the legend box. Required range is **4–8 pt inclusive** on the final canvas. Target 6 pt. Set borderpad and borderaxespad to zero to avoid hidden padding. Check that each legend is visually aligned with its own group. Inside keys must fit one owner and clear plotted evidence.
- A LayoutError blocks export. Fix and redraw. Review all flags, check the final file for collisions and repeat at document placement size. The aligned_pair_gaps_pt report lists all aligned pairs, including non-neighbours. Compare adjacent pairs for layout review. Inspect custom transforms, images, filled regions, clipping, text glyphs and complex layouts visually. Line and scatter collision checks approximate rendered marks. Internal sparsity and scientific grouping require the [redesign gate](figure-design.md#mandatory-redesign-gate).
- For a different renderer, use its source object tree and physical bounding boxes. Record an unverified check if unavailable. Never infer a pass from raster appearance. Record any explicit journal override separately.

## Shared legend example

Run the example in a scratch directory with Matplotlib, NumPy and Times New Roman. Use the same DPI for validation and export. Recheck after any layout, font, scale or legend change.

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from validate_figure_layout import validate_figure_layout

plt.rcdefaults()
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 11})
fig, axes = plt.subplots(1, 3, figsize=(9, 3.1), dpi=300)
fig.subplots_adjust(left=.06, right=.98, wspace=.18, bottom=.34, top=.84)
panels = []
for i, ax in enumerate(axes):
    title = ax.set_title(f"({'abc'[i]}) Series {i+1}", loc="left", weight="bold", fontsize=12)
    panels.append((ax, title))
    ax.plot([0, 1, 2], [1, 3, 2], label="Observed")
    if i:
        ax.plot([0, 1, 2], [2, 1, 3], "--", label="Estimated")
    ax.set_xlabel("Time (h)")

# Measure the finished axes, including their tick labels and axis titles.
fig.canvas.draw()
owners = list(axes[1:])
boxes = [ax.get_tightbbox(fig.canvas.get_renderer()) for ax in owners]
x = (min(b.x0 for b in boxes) + max(b.x1 for b in boxes)) / 2
y = min(b.y0 for b in boxes) - 6 * fig.dpi / 72
anchor = fig.transFigure.inverted().transform((x, y))
key = fig.legend(owners[0].lines, ["Observed", "Estimated"], loc="upper center",
                 bbox_to_anchor=anchor, borderaxespad=0, borderpad=0, frameon=False, ncol=2)
report = validate_figure_layout(fig, panels, {key: (owners, "bottom")}, peer_grid=["abc"])
print(report)
fig.savefig("layout-example.png", dpi=fig.dpi)
```

Run the regression suite from the skill directory with `python scripts/test_figure_layout.py -v`. Missing Times New Roman skips the typography-dependent suite. Skips do not constitute a pass.
