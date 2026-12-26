# Synthetic visual exemplars

Open the rendered PNG matching the task. Inspect it beside the best approved project figure at equal width. State which comparison, hierarchy and encoding the current data support and which should be dropped. If previews cannot be viewed, record this and do not claim a visual match. Use the SVG for editable geometry. All values and locations are invented. Never copy exemplar data into a study.

## Paired experiment, from method to result

[Design](../assets/visual-exemplars/paired-design.png) uses a woven sample, two treatment paths and tensile grips to show the matched unit, random allocation, measurement and pairing. Read along the arrows. One input splits and rejoins at the comparison. Use actual subject-specific drawings for a new method.

[Result](../assets/visual-exemplars/mixed-evidence.png) keeps the treatment colors. Upper and lower densities share a row with paired differences and numerical intervals. Group by material across panels. The sign colors refer to group means, not individual points. Use paired differences only when pairing exists.

Example caption: **Fig. 1** | Tensile strength by fabric. (a) Upper and lower densities show untreated and treated strips. Dots and bars mark medians and interquartile ranges (IQR). (b) Points show treated minus untreated strength for 48 pairs per fabric. Diamonds and horizontal lines mark means and 95% confidence intervals (CI) from 4,000 paired bootstrap resamples. (c) Estimates and intervals in megapascals (MPa).

## Linked spatial evidence

[Survey](../assets/visual-exemplars/map-led-evidence.png) links three transects to depth profiles and grain sizes from the same stations. The bathymetric surface and station colors have distinct keys. Match station ordering, profile direction and physical scale. A real map requires verified geometry, a suitable projection and supported measurements.

Build these examples with `python scripts/build_teaching_plates.py` (NumPy, Matplotlib 3.10+ and Times New Roman). The remaining two layout studies use `python scripts/build_visual_exemplars.py`. Their panels illustrate arrangement only. For a paper, derive every linked view from the same verified records.

## Dense spatiotemporal evidence

Open `../assets/visual-exemplars/dense-spatiotemporal-evidence.png` when one result needs coordinated scenario trends, a dense region-by-scenario comparison, and spatial interpretation.

Transferable features:

- aligned temporal small multiples use common axes and one shared legend;
- insets show a genuine local scale change rather than repeating the parent panel;
- a structured matrix carries the dense two-dimensional pattern while marginal annotations remain selective;
- two analytical maps use the same fictional extent but different, explicitly labeled encodings;
- panel bands fill the canvas edge-to-edge without clipping or collisions;
- the figure moves from trajectories to cross-sectional structure to geographic consequence.

## Comparative network and matrix evidence

Open `../assets/visual-exemplars/comparative-network-evidence.png` when comparable spatial networks must be connected to temporal or matrix summaries.

Transferable features:

- four maps share extent, node/edge semantics, background normalization, north arrow, and scale treatment;
- the lower band combines a marginal bubble trend with compact bivariate matrices instead of repeating more maps;
- read the matrix cell fill and circle area separately from the upper network key;
- the layout uses repeated panels only because direct comparison is the scientific task;
- labels and legends occupy reserved regions rather than covering network evidence.

These dense exemplars are not minimum panel counts. Use them only when the current evidence contains the corresponding multiscale relationships.

## Required comparison before accepting a figure

Ask six questions:

1. What is the visual anchor, and can a reader identify the main finding within five seconds?
2. Do supporting panels explain a different scientific relation, or are they cosmetic variants of the same chart?
3. If spatial data exist, does the map carry real evidence at a useful scale rather than acting as a pale locator icon?
4. Does the exported figure match the exemplars' hierarchy, density, typography, and compactness while remaining faithful to the current data?
5. Are shared axes, legends, color bars, category orders, and map extents consolidated consistently?
6. Does the evidence occupy the canvas efficiently without relying on tiny text, clipping, or decorative detail?

Fail the figure when the answers expose repeated default charts, an equal grid with no hierarchy, excessive unused canvas, a tiny map, undefined visual encodings, bare panel letters, non-Times New Roman text, or any overlap.
