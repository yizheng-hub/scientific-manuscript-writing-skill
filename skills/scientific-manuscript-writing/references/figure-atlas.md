# Advanced scientific figure atlas

[Browse all 12 pages](../assets/figure-atlas/Atlas.pdf) · [Open the notebook](../assets/figure-atlas/plot.ipynb)

Choose a page by the question below and open its PNG at the intended width. Pages 09, 10 and 12 show integrated figures. Other pages compare simpler views on the left with alternatives on the right. Carry forward the treatment that helps readers make the comparison. Do not reproduce the gallery headings or paired layout in a paper by default.

| Page | Question and design choice | Evidence needed |
|---|---|---|
| [01 Balances](../assets/figure-atlas/01.png) | What drives the total? Connect signed steps, split contributions or nest sources under sites. | Additive quantities with a common unit and denominator. |
| [02 Treatments](../assets/figure-atlas/02.png) | Does a mean hide different shapes? Compare rainclouds, split violins and raw points with intervals. | Individual observations. Resample independent units. |
| [03 Time signals](../assets/figure-atlas/03.png) | When do profiles separate? Compare a confidence band, linked enlargement, signed gap and threshold shading. | Repeated runs for intervals, aligned times for gaps, defined threshold for shading. |
| [04 Trajectories](../assets/figure-atlas/04.png) | How does spread evolve? Use ridges, central ranges or paths with endpoint counts. | Comparable paths. Peak-normalized ridges show shape only. |
| [05 Paired measures](../assets/figure-atlas/05.png) | Where do observations concentrate? Add marginal counts, density contours or hexagonal bins. | Paired rows and adequate support for smoothing. |
| [06 Batches](../assets/figure-atlas/06.png) | Which readings drive spread? Compare rainclouds and violins with separated points. | Observations at their true vertical values. Lateral spacing is visual only. |
| [07 Matrices](../assets/figure-atlas/07.png) | What changes under clustering? Preserve row IDs, encode magnitude by area or align a row summary. | Defined linkage, distance, scale and missing-value treatment. |
| [08 Composition](../assets/figure-atlas/08.png) | Which parts belong together? Use nested rectangles or rings with a project summary. | Mutually exclusive parts that reconcile with their parent. |
| [09 Spatial evidence](../assets/figure-atlas/09.png) | Where is the local feature? Coordinate overview, window, directed trips and section. | Verified coordinates, common spatial scale and actual flows. The example uses fictional kilometre coordinates. |
| [10 Networks](../assets/figure-atlas/10.png) | Which groups persist after reordering? Align matrices with signed networks, circular links and node totals. | Same node identities and an explicit edge rule. Panel e sums positive and negative retained weights separately. |
| [11 Scenarios](../assets/figure-atlas/11.png) | Which scenarios trade off, transfer or add up? Compare parallel axes, ribbons and decomposed change. | Comparable scores, conserved counts or additive components respectively. |
| [12 Response surfaces](../assets/figure-atlas/12.png) | Where does a response peak? Link the surface, projected contours and three labelled slices. | A supported two-dimensional grid. Circles mark sampled maxima along each slice. |

## Reproduce a page

Copy the notebook to an empty working directory. Install NumPy, SciPy and Matplotlib in a Jupyter environment with Times New Roman available. Run the cell numbered by N. Each cell simulates its own data from a fixed seed, draws the complete page and writes numbered PNG, PDF and SVG files. Repeated runs overwrite those names. PNG previews are 250 dpi. Use vector output or set the required resolution for publication. Example data, thresholds and palettes have no evidentiary role in a new study.

For real data, replace the simulation, check units and grouping, recompute all annotations and remove unsupported layers. Keep each figure editable in its own cell. Finish with the [layout and space audit](figure-design.md#figure-layout-and-space-utilization-audit).
