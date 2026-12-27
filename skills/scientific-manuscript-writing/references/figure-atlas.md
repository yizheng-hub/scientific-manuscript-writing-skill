# Advanced scientific figure atlas

[Browse all 12 pages](../assets/figure-atlas/Atlas.pdf) · [Open the notebook](../assets/figure-atlas/plot.ipynb)

## Paired-site examples

[Spatial comparison](../assets/paired-sites/fig1.png) · [Time series](../assets/paired-sites/fig2.png) · [Paired effects](../assets/paired-sites/fig3.png) · [Notebook](../assets/paired-sites/plot.ipynb) · [Simulated observations](../assets/paired-sites/trial.csv)

Run from `assets/paired-sites` with Times New Roman, Matplotlib, NumPy, pandas and SciPy. Each code cell reads the same fictional 96-site dataset and produces one complete PNG and PDF. Each site contains two plots of 80 seedlings followed for 13 weeks including baseline.

1. Align northing bands with the map and distinguish site values from means. The small symbols retain variation within each band.
2. Pair time series with differences calculated within sites. Ribbons show the middle half of sites. The lower whiskers span the 10th to 90th percentiles.
3. Use this example for inward ticks and math spacing. Compare observed ranges with equal spans and a group-centred label. Place correlations inside the axes. Align a distribution with one symbol per site and show how many improved. Each diamond represents a mean paired difference with a 95% t interval assuming independent sites.

The first two examples retain their original outward ticks for comparison. Apply the third example’s short inward ticks to new Cartesian panels.

## Original atlas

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

## Compact multi-panel figures

These three additional examples use simulated image contrast in three channels with 60 matched observations per channel. Run one cell of the [compact notebook](../assets/compact-figures/plot.ipynb) in a scratch directory for each figure. It writes Focus1, Focus2 or Focus3 as PNG, PDF and SVG. The 65% criterion is illustrative.

- [1 · Paired estimates and differences](../assets/compact-figures/Focus1.png). The top strip gives initial means and the adaptive minus fixed gap in percentage points. The central curves connect zero to final mean differences from a reference. Only endpoints encode values. The lower spans connect the two final means. Yellow marks the range of estimated crossover times.
- [2 · Flows, counts and time](../assets/compact-figures/Focus2.png). Ribbon widths count matched observations by contrast class (%). Colour follows the reference class. Ribbons with at least 15 observations carry counts. Each strip contains 60 units sorted by status, with coloured units meeting the criterion. Shading below spans the difference in counts.
- [3 · Distributions and aligned estimates](../assets/compact-figures/Focus3.png). Peak-normalized densities and individual ticks align with paired mean changes and 95% percentile intervals from 3,000 bootstrap resamples. The cumulative count and percentile columns show projected crossing times in minutes, including extrapolation past 60 minutes. Bottom traces show medians and 10th–90th percentiles. Purple denotes fixed focus and green adaptive focus.

## Coastal dune examples

[Plotting notebook](../assets/dune-figures/plot.ipynb) · [Captions and simulation limits](../assets/dune-figures/captions.md)

Each independent cell simulates the same 400 pairs locally with seed 831. Use NumPy 2, SciPy, Matplotlib 3.10 or newer and Times New Roman. Run in a scratch folder to generate Fig1, Fig2 or Fig3 in PNG, PDF and SVG. The wave-height dependence of vegetation effects is built into the model.

- [1 · Spatial context](../assets/dune-figures/Fig1.png). Match section letters to map locations. Preserve spatial aspect and mark the largest loss in each profile.
- [2 · Storm phases](../assets/dune-figures/Fig2.png). Pair time series with short phase summaries. The middle phase has its own linear range. Use the aligned medians to compare phases, not pixel distances.
- [3 · Sparse estimates](../assets/dune-figures/Fig3.png). Five estimates once occupied their own axis. Overlay the means and intervals on the matching density rows, show exact limits beside them and use the remaining width for relative changes. This is a structural alternative for the [mandatory redesign gate](figure-design.md#mandatory-redesign-gate).

## Reproduce a page

Copy the notebook to an empty working directory. Install NumPy, SciPy and Matplotlib in a Jupyter environment with Times New Roman available. Run the cell numbered by N. Each cell simulates its own data from a fixed seed, draws the complete page and writes numbered PNG, PDF and SVG files. Repeated runs overwrite those names. PNG previews are 250 dpi. Use vector output or set the required resolution for publication. Example data, thresholds and palettes have no evidentiary role in a new study.

For real data, replace the simulation, check units and grouping, recompute all annotations and remove unsupported layers. Keep each figure editable in its own cell. Finish with the [layout and space audit](figure-design.md#figure-layout-and-space-utilization-audit).
