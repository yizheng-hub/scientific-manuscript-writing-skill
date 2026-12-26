# Synthetic visual exemplars

Open the rendered PNG matching the task. Inspect it beside the best approved project figure at equal width. State which comparison, hierarchy and encoding the current data support and which should be dropped. If previews cannot be viewed, record this and do not claim a visual match. Use the SVG for editable geometry. All values and locations are invented. Never copy exemplar data into a study.

Start with the [advanced figure atlas](figure-atlas.md) for 12 design families. Open its integrated [map](../assets/figure-atlas/09.png), [network](../assets/figure-atlas/10.png) or [response surface](../assets/figure-atlas/12.png) for examples of compact layouts. Inspect the notebook for six light palette families. The worked examples below offer additional choices for spatial and paired data.

For a sparse comparison, open the [compact figure series](figure-atlas.md#compact-multi-panel-figures). Check whether direct values, grouped intervals or unit strips can recover space while preserving the comparison.

For compressed ranges or isolated interval marks inspect the [coastal dune series](figure-atlas.md#coastal-dune-examples) before designing a structural comparison.

## Three worked data figures

Open [C1](../assets/visual-exemplars/C1.png) and [C2](../assets/visual-exemplars/C2.png) together for a spatial study. They use the same synthetic surface and 48 stations. The lower plots show linear fits with pointwise 95% intervals from 1,000 bootstrap resamples within each transect. The example illustrates layout. Choose a resampling design appropriate to the actual independent units and spatial dependence.

- **C1, local detail.** The relief, locator box and enlargement orient the reader to a channel and expose individual station depths. Illumination changes apparent color. Read precise values from labels or profiles. Use relief only when the surface is supported by data and helps answer the specific question. Omit it if it suggests an untested association. Never invent terrain to fill a locator map.
- **C2, quantitative comparison.** Uniform depth bands use one scale. The marked A–A′ section crosses all three transects at the same northing. Its profile answers a different question from the longitudinal profiles. Prefer this treatment for magnitude comparisons. Verify the direction and intersection values against the input grid.
- **[D, paired observations](../assets/visual-exemplars/D.png).** Use this for matched units with sufficient observations. Keep the same group order and colors across distributions, treatment marginals, estimates and direction counts. Heights are normalized separately. Compare spread on the horizontal axis. In the count panel each mark represents one pair, ordered by sign. Retain ties explicitly if present. Show raw observations instead of estimating smooth densities from sparse values.

Example caption for D: **Fig. 1** | Tensile strength in 48 pairs per fabric. (a) Peak-normalized densities of treated minus untreated strength with medians, interquartile ranges and individual observations. (b) Untreated (left) and treated (right) distributions. (c) Mean paired changes and 95% percentile intervals from 4,000 paired bootstrap samples. (d) Gains and losses by fabric. MPa, megapascals.

[Open the plotting notebook](../assets/visual-exemplars/plot.ipynb). Run any one of the three self-contained cells in a scratch directory with NumPy, SciPy, Matplotlib and Times New Roman. It writes PNG, PDF and SVG files under the corresponding example name. Use fresh output paths for research. All measurements, geography and labels in these examples are synthetic.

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
