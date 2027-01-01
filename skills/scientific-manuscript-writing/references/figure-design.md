# Scientific figure design and review

## Figure-led narrative

Plan the paper as a sequence of visual evidence. Before plotting, create a portfolio storyboard with one row per figure: scientific question, take-home finding, data relation, candidate chart families, geographic opportunity, chosen panel roles, and why the chosen visual form is superior to simpler alternatives. Assign each figure one scientific question and each panel one non-duplicative role, such as context, central result, distribution, mechanism, validation, comparison, uncertainty, or boundary. Results panels must display real data, model output, or a verifiable analysis. Use a conceptual framework or flow diagram only in Methods or a study-design overview when it materially helps the reader.

Panel count is evidence-driven. Build substantial multi-panel figures when complementary views are needed, but never add a panel merely to reach a count or split one weak chart into several cosmetic variants.

## Preserve the visual argument during revision

Inventory existing main and SI panels before editing. Record which approved layout, color meanings, chart or physical illustration to retain. A changed estimate alone does not require a redesign. Account for moved or retired evidence. Compare the previous export and candidate at identical print width. Use one contact sheet to spot unintended drift, then inspect individual assets at full size. Replace an ineffective repeated lollipop grid with a compact aligned comparison or shorten its height. Never infer a distribution from summary points.

Open the relevant PNG in the visual guide, then identify which evidence relationship transfers. For Methods, sketch the actual object, transformation and measurable output with minimal labels. Trace every arrow, branch and join. Prefer small technical illustrations and visual alignment to numbered cards or paragraphs in boxes. Keep illustrated examples distinct from measured Results. Supply an editable vector source. For results verify axis limits against all displayed observations and intervals, consistent scales for direct comparison, matching insets and adequate space for keys.

Use the [atlas index](figure-atlas.md) before choosing a chart. Its six optional colour families pair sky blue with peach, mint with apricot, lilac with green, coral with blue, cyan with rose, and periwinkle with gold. Use the same colour for the same quantity across related figures. Derive stronger strokes for small marks. Reserve sequential lightness for ordered values and a diverging scale for a meaningful midpoint. Check the legend against the plotted values.

## Test the visual choice

Ask what the reader must distinguish at the intended print width. Open the [worked examples](visual-exemplars.md#three-worked-data-figures). Compare two layouts using identical data, extents, units and unaffected panels. In C1 a locator and enlargement reveal nearby stations. In C2 a section line and aligned profile reveal a gradient. Select one when both would repeat the same finding. Label the section ends, direction and units. Trace each intersection back to the map. Keep the quantitative color scale free of illumination effects when comparing magnitudes.

For paired data, start with the within-pair contrast. D adds marginal distributions, interval estimates and counts because each answers a separate question. Reconcile totals, direction, ties and missing pairs against the source. Omit panels that add no evidence. Give the main comparison most of the space. Align supporting strips and reduce the height of sparse panels before reducing label size.

Use a muted hue per scientific role, a restrained accent for the focal comparison and thin neutral reference lines. Reserve strong contrast for data. Remove card frames, decorative gradients, simulated shadows and repeated icons. Inspect the export beside its reference at equal width, then inspect labels, symbols, axes, margins and legend clearance at full resolution and in the final document.

## Render and compare

### Reference and portfolio review

Before choosing geometry, open user references and select relevant originals from the 17 external links in visual-exemplars.md. Prefer supplied copies when identical. Inspect each chosen image individually at readable scale and zoom dense areas. Across a set use at least two complementary references. If external sources fail, document the attempts and open equivalent local originals. Disclose substitution. Without visual access report draft only.

For each plate record source and panel, visible detail, transferable comparison, colour roles, allocation of space and what the data rule out. Compare actual pixels side by side. Inventory the whole set by dominant chart, panel positions and ending. If a layout or concluding chart recurs, render a structurally different alternative or justify the common scale with a specific comparison. Inspect fills for muddy overlaps.

Have an independent reviewer open references, originals and final renders together. Require a concrete criticism or justification per plate, inspect labels and transfer fidelity, resolve defects and repeat review after changes. If unavailable mark independent review pending. In decision.json include reference_source, observed_detail, transfer, portfolio_check and independent_review as substantive strings. Record viewed=true and independent_pass=true only after actual review. These declarations cannot prove perception.

1. Inspect the raw data and the full figure set. Identify the comparison that is hard to see. Choose distinct colour roles, muted but separable fills and redundant shapes. Test the palette across the set at print size. Where repeated line panels conceal variation, compare intervals, paired changes or conditional distributions estimated from actual observations. Preserve shared scales for comparisons. Never invent a distribution or force variety when matched traces win.
2. Render at least two whole plates at matched width and type. A current approved or supplied baseline counts. Change the evidence encoding or reading structure materially. Recolouring and changing margins alone fail. Compare equal peers with a different arrangement when hierarchy is uncertain. For frameworks compare the process with a state transition. Generate flat orthographic technical assets. Reject stock characters, fake depth, shadows, gradients and inconsistent geometry. Trace the same object before and after each change.
3. Open both renders side by side and inspect the entire set. Identify a concrete gain and cost for each choice. Measure plotting area, unused margins and internal gaps. Inspect extremes, uncertainty, clipping, keys and colour meaning. Repair weaknesses, render again and repeat until clear. Keep the stronger version, even when simpler.
4. In a private folder per plate save original.png, candidate.png, final.png (exact selected copy) and decision.json. Include the fields required by check_panel_review.py, plus hierarchy, labels, visual_difference, final_recheck and original_sha256 and candidate_sha256 from the reviewed PNG bytes. Use choice original or candidate. Run the --plate check after the last export. Reopen the final PDF independently. The script detects missing files, pixel duplicates and stale decisions. The reviewer must verify meaningful structural change and genuine visual inspection. Preserve per-panel review requirements.

## Adaptive layout decision

The agent owns two separate decisions for each figure. Read the intended finding, caption and underlying observations, ranges, intervals and group sizes first. If no claim is supplied, infer only what the data support. Keep a short local record of the evidence, competing layouts, measured effect, chosen version and reason. Never put this record in the paper.

1. **Which panel, if any, needs priority?** Identify the panel a reader would need to verify the main claim. Remove it mentally. If the claim still stands equally well, several panels jointly establish it, or larger marks would just enlarge empty space, use peers. If a unique panel shows a consequential feature that is hard to resolve (such as separated intervals, a spatial boundary or dense trajectories), render both a peer grid and a larger version of that panel. Keep enlargement only when it resolves that feature without making supporting evidence harder to compare. Letter, number of marks and the longest title do not establish priority.
2. **Which labels consume shared space?** Measure the widest visible labels and the limiting margin across each aligned group. Check both axes, headings, keys and annotations. Compare a single line with a meaningful break when it can release space. Keep units, sign and value together. A group name and its sample count can occupy separate lines if row pitch allows. If crowded, try a common axis label, a shared key or a defined shorter term. Preserve every necessary distinction and count. Reallocate freed space to the aligned grid and measure actual plot gain. Keep one line if another label still sets the margin, line breaks slow reading or no space is recovered.
3. **Choose the whole figure.** Compare at fixed print width, data, scales and font sizes. Reject clipping, collisions, misleading emphasis, lost data or any violation of existing figure rules. Among admissible layouts prioritize accurate comparison, legibility and then useful space in both directions. Revisit hierarchy after text reflow and labels after resizing. Stop when both decisions survive a complete fresh inspection. If no version works, restructure or split the evidence and repeat.

## Establish hierarchy before allocating space

Start with equal peers. Align actual plotting rectangles, independent of label length. Match left axes, vertical centre lines and widths within columns, and top, bottom, horizontal centre lines and heights within rows. In a regular grid use equal cells. If one panel carries the principal inference and needs more space, compare the equal version with an enlarged version at identical print width. Record what becomes clearer. Any letter may lead. Keep supporting peers aligned and retain the equal version if the benefit is unclear.

Use restrained flat scientific line art, no ornamental depth or photorealism. Set all text including keys, ticks and numerical labels in black. Reserve colour in text for essential emphasis only. Move sample or design notes into the caption if they compete with marks.

## Methods framework and conceptual figures

A Methods framework is allowed only when it explains a scientific or computational relation that prose cannot show as clearly. It must be designed as a publication figure, not as a generic slide diagram.

- Do not use a row of rounded colored cards, repeated text boxes, decorative gradients, or template-style arrows as a substitute for scientific structure.
- Show the minimum necessary entities, transformations, inputs, outputs, and dependencies. Prefer short labels, mathematical symbols, data-shaped glyphs, or compact schematics over sentences copied from Methods.
- Show the study-specific logic needed to judge validity: independent units, controls or comparators, train/validation/test or other data splits, leakage barriers, estimand, calibration/validation, uncertainty propagation, and which outputs are observed, estimated, inferred, or predicted, as applicable. A visually clean framework that hides these relations fails.
- Stage letters inside boxes are not panel labels. A single schematic may use unlettered stages; a genuinely multi-panel framework must place the exact `(a) Title`, `(b) Title`, ... headers outside the panel content.
- Use restrained semantic color, consistent line weight, direct connectors, and a clear reading path. Arrows may not cross text, boxes, or each other without a routing reason.
- Apply the same Times New Roman typography, final-size legibility, compactness, caption, and zero-overlap gates as data figures. Reject a framework that looks like presentation software even when its content is technically correct.

### Illustration workflow

Apply this sequence to new and redrawn Methods schematics. For a small correction to approved artwork, preserve unaffected objects.

1. Write the inputs, transformations, outputs and directed links privately. Mark parallel paths, joins, feedback and independent validation. Identify what each illustration must explain. Remove any object that merely decorates a stage.
2. Before PowerPoint, use image generation to compose a complete academic reference on white. Show recognizable scientific objects, a clear focal transformation and consistent scale, viewpoint and lighting. Reserve quiet space for labels. Use abstract descriptions that exclude private text and data. Never generate quantitative traces, measured imagery or results as illustrations.
3. Inspect the render at column width against the link list. Trace each path in both directions. Check that a reader can locate the starting point, tell parallel inputs from sequential steps and identify the output without reading paragraphs. Redesign and regenerate until correct. Freeze this reference before producing assets.
4. Use the frozen image as the visual reference for each separate image-generation call. Request one isolated object per transparent PNG with true alpha, consistent perspective and no text, numbers, arrows, matte or border. Inspect edges on light and dark grounds. Regenerate clipped objects, baked checkerboards and inconsistent scales.
5. Only now assemble the scene in PowerPoint. Place each object independently. Re-enter every label as editable Times New Roman text and equations as editable math. Native connectors may show verified dependencies. Never draw the subject with native shapes, paste the entire reference as a slide, hide generated labels with overlays or substitute repeated cards. Any measured inset must come from the plotting notebook.
6. Reopen the PPTX, move and restore a sample object and edit a label. Compare the exported figure to the frozen reference and verify all links, endpoints, text, crops and spacing at publication size. Keep the reference, alpha assets, editable source and final export locally. If generation or assembly is unavailable, identify the missing stage and provide a labelled partial deliverable. Never silently fall back to a slide flowchart.

## Choose the graphic from the scientific relation

Prefer displays that reveal the structure the reader must evaluate:

- distributions, dot-and-interval or raincloud plots for variation;
- effect sizes and confidence intervals for comparisons;
- paired slopes or connected points for within-unit changes;
- frontiers, contours, or joint distributions for trade-offs;
- maps with physically meaningful encodings for spatial coverage or patterns;
- small-multiple or bivariate maps for comparable geographic scenarios, provided they share extent, normalization, and legend semantics;
- trajectories and event windows for temporal dynamics;
- ranked or decomposed displays for contributions;
- flow, transition, or alluvial displays when movement between states is the scientific result;
- ridgeline, half-violin, beeswarm, hexbin, contour, or density displays when they reveal distributional or joint structure that summary marks hide;
- local enlargement only when it resolves genuine crowding or detail.

Do not default an entire figure set to simple line, point-line, lollipop, heatmap, bar, or column plots because they are easy to code. Use them when they are the clearest representation, not as the repeated grammar of the paper. A heatmap is appropriate for a genuinely dense matrix whose two-dimensional pattern matters; it is not the default container for a small table of values. A dot-line plot is appropriate for ordered, paired, or interval information; it is not a generic replacement for every result. Visual sophistication comes from an appropriate evidence structure, layered but interpretable encodings, and disciplined hierarchy—not ornament.

For a central result, reject an isolated default line, point, bar, or column chart when complementary uncertainty, distribution, composition, spatial heterogeneity, scenario structure, mechanism, or validation evidence is necessary to judge the claim or materially changes its interpretation. The elementary mark may remain simple; the finished figure should coordinate only the layers needed to support the claim. A single simple chart is acceptable when it is genuinely sufficient for one decisive comparison.

When local reference figures are available, use them as a visual grammar rather than as content to copy: emulate their dense but readable multi-panel composition, restrained palette, layered encodings, map or distribution emphasis where scientifically appropriate, and compact use of horizontal space. Preserve the new study's actual data relationships and never force an unsuitable chart merely to resemble a reference.

## Composition grammar from high-level published figures

Translate reference quality into structure, not decoration.

- When the evidence is asymmetric, establish one visual anchor: a dominant map, response surface, trajectory, distribution, or mechanism panel carries the main claim while supporting panels explain scale, uncertainty, comparison, or local detail. Matched experiments, scenario panels, or coequal maps may instead use equal visual weight when direct comparison is the reading task.
- Build a cross-scale reading path: overview to regional detail, global pattern to mechanism, temporal trend to spatial consequence, or distribution to effect estimate. Use insets, connectors, aligned axes, and shared legends only when they make that path explicit.
- Mix complementary chart families inside a figure instead of cloning one panel type. Heterogeneous panels should answer one question, share typography and color semantics, and remain visually comparable.
- Encode data through position first, then restrained color, size, shape, line, texture, or transparency. Every encoding must be defined and interpretable; decorative layers fail.
- Use asymmetric layouts when evidence importance is asymmetric. Equal-sized 2-by-2 panels are not a default. A principal panel may occupy half or more of the figure while compact diagnostic panels use the remaining space.
- Maintain high information density without crowding: reserve whitespace for reading and legends, not as a consequence of undersized plots. Integrate legends, scale bars, color bars, and regional summaries into genuine negative space.
- Make maps analytical rather than illustrative. Boundaries provide context; fills, symbols, flows, contours, uncertainty, or linked regional summaries carry the result.

Before coding, sketch at least two substantially different layouts and reject the weaker one against the scientific reading path. Do not accept a figure merely because each panel is individually correct.

## Dense composition and edge utilization

High information density means that most of the canvas carries readable evidence, not that every space is filled with marks.

- Build figures in evidence bands: for example, aligned small multiples across the top; a dense comparison matrix below; and one or two map, mechanism, or local-detail panels at the side. Each band must advance the same claim at a different scale.
- Use shared axes, shared legends, shared color bars, aligned category orders, and repeated geographic extents to reduce duplicated furniture. A shared legend belongs beside the panels it governs, not in a remote empty corner.
- Use nested insets only for a real change of scale, a threshold, or a locally crowded pattern. Give the inset a clear source region, connector, or visual reason; a miniature duplicate with no added inference fails.
- Design the final physical composition with `GridSpec`, `subplot_mosaic`, inset axes, or deliberate axes positions. Automatic `tight_layout` alone is not a design method.
- Treat edge use as a preflight. After labels and legends are included, unnecessary outer margins should normally be only a few percent of the canvas, panel gaps should be visually consistent, and no large quadrant should remain blank because plots were undersized. These are diagnostic targets, not permission to clip labels.
- Export with a tight bounding box only after checking that panel headers, map insets, color bars, scale bars, north arrows, and legend glyphs remain complete. A cropped character or symbol is a failure even when whitespace is reduced.
- Preserve a clear hierarchy at thumbnail size and readable labels at final size. If density is achieved only by shrinking text, the layout has failed.

## Preserve the composition and improve the evidence inside it

Freeze an approved panel arrangement, ordering, comparison population and measurement window before borrowing a visual detail. Test any structural alternative against that baseline. Use external examples for local encodings only. The manuscript rules control typography, numbering, spacing, legends and final validation.

- For an association, consider raw observations, an estimate over observed support, an uncertainty band and a concise statistic. State its definition and assumptions. Preserve common scales. Do not extrapolate a line into empty space.
- For matched comparisons, show individual differences behind a distinct mean and interval. Align rows with counts or precise estimates where this saves reading effort. Keep the unit of replication explicit. Distinguish site spread from uncertainty in a mean.
- Allocate height by occupied rows and label clearance. Test a tighter version for short categorical panels. Inspect the gap from the title ink to the axes and first marks as well as the space between panels. Start at 3–5 pt title padding and adjust for top ticks. Check at final width. Preserve breathing room for error bars and annotations.
- Reject a layer if it duplicates another without improving interpretation, hides marks or requires shrinking the type. Record preferences separately for the whole composition and individual panels. Do not turn a local preference into a global style change.

Keep data tables out of figure panels. Convert counts into a unit chart or proportions into a scaled graphic. Align shared categories and allow clear space from the title to the first mark. Retain necessary exact values as direct annotations or in a separate editable table.

Inspect unused axis tails and preserve all points and uncertainty. For aligned panels consider equal-width ranges with clearly labelled shifted limits when absolute positions need not match. Center a shared label across its full group. Place statistics inside verified clear space. Use italic variables and operators (=, ≈, −) with upright digits per house style. Check actual rendered fonts. Match the left and bottom spines on comparable Cartesian panels and label the quantity each axis measures.

### Tick and math typography check

Use short inward major ticks on both axes of new Cartesian panels. Start at 2.2 pt long, 0.6 pt wide with 3 pt label padding. Check boundary observations, bands, zero lines and annotations at print size. Shorten ticks or adjust limits first. If inward ticks still cover evidence, document the exception and keep comparable panels consistent. Avoid pushing data away from meaningful bounds.

Use mathematical relation spacing for equals and approximately equal. In Matplotlib MathText use `\approx` where a literal ≈ looks cramped. Do not type padding spaces. Verify actual rendered glyphs for variables, operators and upright digits. Inspect signs separately. Use Pearson r only when appropriate. Avoid displaying rounded negative zero.

## Mandatory redesign gate

Screen every panel of every main and SI figure before sign-off. Inventory its ID, comparison, number of independent summaries, shared groups and the reason any large gap matters. Flag any of the following, even if there are no collisions.

- A standalone estimate plot has only a handful of estimates (always trigger at six or fewer, including points with intervals). Count estimates, not underlying replicates or plotted strokes. Also flag aligned rows already shown by a neighbouring distribution.
- Values hug the limits or a plateau leaves most of the plotting region unused. A scale chosen for another group can cause this. Flag a wide empty interior even if the outermost points span the whole axis.
- Two panels duplicate a comparison, share categories that could be aligned, or use a full axis for numbers that fit in an adjacent strip.

- Two or more bar panels dominate at least half the figure, small bar groups occupy full-size panels, or several equally weighted panels repeat the same comparison. Inspect the whole figure even if each axis passes separately.
- One colour changes meaning across panels without a clear local key, heavy strokes or fills overwhelm small differences, or a detached legend creates a wide empty band. Compare a lighter, consistent role-based palette at print size. Use shape or line style as a second cue. Fix colours in both structural candidates.

**Worked failure pattern.** A trend plus three equally sized bar charts can hide the main contrast. Test a wide trajectory with an aligned signed-difference strip, a paired comparison of totals with component changes, and compact aligned rows for category contrasts. For a share compared with a benchmark, show each estimate and its baseline on one scale with a short connector. Keep the benchmark visible. Do not invent distributions, intervals or smooth values from a few summaries. Preserve a stacked view if composition is central and the alternative obscures totals. Review the complete plate alongside the closest approved exemplar at matched width.

For **each trigger**, require all of the following before marking the figure ready.

1. Export the baseline and a **structural** alternative using identical observations, estimands, uncertainty, final width and type size. Change how the evidence is organized. Overlay the interval on the source distribution and align exact values by row, combine paired endpoints, or split a compressed phase into labelled ranges. See [dune examples 2 and 3](figure-atlas.md#coastal-dune-examples). Resizing, recolouring or adjusting whitespace alone cannot clear a trigger.
2. Inspect both complete renders side by side. Check values, order, direction, scales, zero, extreme values, denominators and interval endpoints. Test whether the reader can distinguish the key difference at print size. Preserve shared scales for direct distance comparisons. If scales change, label each range and supply aligned numbers for cross-panel comparisons.
3. Choose the more compact legible view that preserves the inference. Retain the original only with a specific loss demonstrated in the alternative, such as hiding interval overlap. Record both paths, panel ID, trigger, structural change, tradeoff and choice privately. Repeat for every comparable panel after a revision. A missing comparison, unresolved collision or dropped evidence blocks final sign-off. Return a labelled draft when blocked.

### Check comparison evidence

With Python and Pillow, run the following from the skill directory using private scratch paths. First run without the review option to generate a side-by-side PNG. The pending-review exit code is 2. Inspect the board, complete the JSON and rerun with the option. Use one record per flagged panel. Keep these files out of the paper and public repository.

```sh
python scripts/check_panel_review.py original.png candidate.png board.png --review review.json
```

```json
{"panel":"3b","trigger":"Five intervals repeat adjacent groups","structural_change":"Move intervals to the densities and align numerical limits","choice":"candidate","tradeoff":"The aligned values preserve exact limits and the overlaid intervals retain the visual comparison","matched_data":true,"matched_type_size":true,"evidence_preserved":true,"legible":true}
```

The checker rejects absent or identical renders and incomplete records. It cannot infer scientific validity, detect all sparse panels or decide whether a different image is structurally different. Verify these visually. Where Python is unavailable, retain the same two exports, comparison and review record manually.

## Intra-panel information density audit

At the final layout audit, inspect each panel separately after tightening the gaps between neighbours. Identify the comparison, locate the actual observations and ask whether the assigned width and height help distinguish them. Look for isolated points on opposite margins, near-flat traces pinned to limits, long empty ranges and duplicated summaries.

- Apply the mandatory redesign gate above. Refine row height and summary width after structural comparison. Keep the smaller legible version if the same values, uncertainty and comparisons remain recoverable. Remove duplicate views before shrinking text.
- Few endpoints can share a labelled strip or an aligned estimate and interval column beside a distribution. Use floating intervals for differences only when the endpoints share a scale and the span has meaning.
- For counts, a small unit strip can replace a sparse axis when the denominator is clear. Label flow totals, reconcile every node and keep low counts distinct. For trajectories with long plateaus, shorten the row, align time axes and retain the full observation window.
- Preserve meaningful gaps, including actual absence, a common zero, missing intervals, spatial distances and shared scales. Never crop valid extremes, break axes silently, invent observations or fill space with decoration. Recheck overlap, reading order and label clearance in the placed export.

Record which panels were compressed, combined or retained and why. See the [three worked examples](figure-atlas.md#compact-multi-panel-figures).

## Panel occupancy, figure height, and spacing

Audit the data envelope and the allocated panel rectangle separately. Sparse evidence must not be stretched across a large panel merely because the default subplot grid assigned that space.

- After transformations, uncertainty, thresholds, and annotations are included, compare the finite data envelope with the allocated panel rectangle. Treat visually dominant unused space as a redesign trigger when it does not serve a reading task. Do not use an occupancy percentage as a quota and never tighten an axis merely to make marks fill the panel.
- Tighten limits, change orientation, use a compact strip or inset, combine aligned summaries, or reduce the panel/figure height before accepting large internal blank regions. Never crop meaningful uncertainty, hide an outlier, or change a common scale merely to improve occupancy.
- Panels with only a few points or categories should normally receive less area when their evidentiary role is also secondary. A sparse decisive estimate may remain the visual anchor. For a secondary sparse row, use deliberate `height_ratios`, shorter axes, or a shorter total figure height rather than leaving most of each panel empty.
- Measure horizontal and vertical gaps after tick labels, axis labels, and legends are present. A large blank band is a failure when it results from automatic padding or undersized plots; it is valid when fixed aspect, deliberate group separation, a shared comparison scale, or another reading task requires it.
- Do not place the first column far from the second merely because an automatic layout reserved excessive label space. Adjust axes rectangles and label padding explicitly while preserving alignment.

Scientific comparison, honest baselines, uncertainty, and shared scales take priority over compactness. When a deliberately sparse range is retained, state its reading purpose in the panel manifest.

## Axis and grid scaffold

Choose one figure-level scaffold before styling individual panels.

- Comparable Cartesian panels must use the same spine policy, tick direction, tick length, grid direction, grid color, line width, and alpha. Default to visible left and bottom axes for quantitative Cartesian panels unless another convention is justified.
- Do not show pale dashed or solid gridlines in some comparable panels while leaving others blank by accident. Use either no grid or one restrained major-grid treatment consistently; reference thresholds are not gridlines and must remain visually distinct.
- Axis omission is acceptable for maps, matrices, pictograms, diagrams, or intentionally axis-free distributions. It must be consistent within the same chart family and must not remove a quantitative scale the reader needs.
- When panels use different chart families, consistency means a coherent visual grammar rather than identical furniture. Record intentional exceptions in the panel manifest and verify that they do not look like missing axes.
- Preserve axis integrity before styling. Use zero when magnitude-from-zero is part of the task; otherwise show the scientifically relevant range without implying a false baseline. Label log, reciprocal, normalized, indexed, or other transformed axes explicitly. Avoid broken axes; if unavoidable, mark the break unambiguously and never use it to exaggerate a difference. Avoid dual axes unless the relation cannot be read more honestly as aligned panels, and map each series to its axis unmistakably.
- Comparable panels should share limits, transformations, tick locations, and color normalization when readers must compare absolute values. If different limits are scientifically necessary, make the difference conspicuous. Diverging scales require a meaningful stated midpoint; clipped color scales and saturated values must be disclosed in the legend or caption.

## Conditional advanced encodings

Use complex forms when their geometry matches the question.

- Small multiples are preferred when readers must compare the same relation across regions, scenarios, materials, times, or outcomes. Keep axes, scales, annotation rules, and category order consistent; consolidate legends.
- A matrix may be paired with marginal bubbles, distributions, maps, or ranked summaries when both the dense two-dimensional pattern and its totals matter.
- Radial bars may summarize many categories when the task is to compare overall profiles or spatial/category cycles. They are poor for precise rank comparisons; provide reference rings, readable labels, a fixed category order, and a conventional supporting panel when exact differences matter.
- Radar or polar profiles are acceptable for normalized multivariate shape comparisons with common directionality and scale. Do not use them for raw variables with incompatible units or as the only evidence for a quantitative claim.
- Stacked bars or decomposition bands are appropriate when parts sum to a meaningful whole. Label only decision-relevant shares and provide a direct total or baseline so composition is not mistaken for magnitude.
- Network maps must encode node and edge quantities with interpretable size, color, width, direction, or uncertainty. Pair them with a non-map summary when the reader must compare totals or time trends precisely.
- Map insets, north arrows, scale bars, administrative boundaries, and locator boxes are functional only when they help interpret extent, scale, or local detail. Do not add cartographic decoration without a reading task.

## Portfolio diversity gate

Review all main and supplementary figures together before accepting any one figure.

- Do not let one chart family dominate the manuscript unless the repeated form is required for direct comparison.
- Adjacent main figures should not repeat the same panel grammar, layout, and palette with only different variables.
- A heatmap-dominant figure should normally be followed by a different evidence form, such as a map, distribution, effect-size display, joint relationship, decomposition, trajectory, or flow.
- Combine complementary evidence within a figure: for example, a dominant map with distribution and uncertainty panels, or a joint-density panel with effect estimates and a decomposition.
- Judge complexity at the level of the evidence composition, not the individual mark. Lines, points, bars, cells, contours, and polygons become publication-level when their coordinated roles reveal trajectory, distribution, scale, mechanism, or uncertainty without redundancy.
- Reject a portfolio made mainly of diagnostic matrices, sparse scatters, simple bars, or point-line panels when the data support richer distributional, spatial, relational, or multiscale views.
- Use visual complexity only when every encoding answers a scientific question. “Advanced” never means decorative complexity or more colors.
- Review main-figure variety separately from SI. Repetition is justified for direct comparison, especially across SI sensitivity analyses or matched cohorts; change chart families only when the data relation or reading task changes. Reject monotony that comes from default plotting, not a repeated grammar that improves valid comparison.
- Do not make every figure equally dense. Use the richest multi-panel compositions for central evidence and simpler figures for single decisive comparisons, while maintaining the same typography, palette semantics, and finish.

## Geographic evidence

When valid coordinates, boundaries, networks, regions, or spatial exposure variables exist, actively test whether geographic displays clarify heterogeneity, transferability, coverage, clustering, scale, or decision relevance. Prefer using multiple spatial views across the paper when different geographic questions are genuinely present. Do not add a map merely because a place name exists.

- A map that carries a principal result should be visually dominant, not a tiny silhouette surrounded by unused canvas.
- Show meaningful geographic context with restrained boundaries, appropriate projection, consistent extent, and data-driven fill, symbol, flow, contour, or uncertainty layers.
- Use insets, source boxes, connectors, small multiples, or linked statistical panels when they explain scale or local detail.
- Avoid pale basemaps with only a few highlighted polygons when the same information would be clearer as a focused extent or a data-rich spatial layer.
- Comparable maps must share normalization and legend semantics. State when values are counts, rates, modeled surfaces, uncertainty, or residuals.

## Backgrounds and colour

At print size, hide each layer in turn, including contours, guides, annotations and insets. Remove it if readers can still locate the evidence, compare groups and judge uncertainty equally well. Leave breathing room. A measured background can imply an untested relationship. Exclude it when irrelevant to the question.

Start on white. Use pale outlines for orientation where needed. Reserve background gradients for essential continuous measurements with a labelled scale and units where applicable. Review data strokes separately. Colour along a line may encode an ordered variable with a key. Transparent paths can reveal clustering. Overlap darkness alone cannot quantify density.

Choose harmonious colours that remain distinguishable at print size. Keep approved mappings. For new categories, try either of the first two families below or use the third as an alternative. Use only as many hues as needed. Check thin strokes and overlaps in grayscale and under colour vision simulations.

- Soft: `#86ADBF` `#8ABF77` `#65666B` `#BA9BD1`
- Bright: `#78C0E9` `#54B359` `#F6AA4F` `#8374B4`
- Alternative: `#426FA3` `#4BAC9B` `#DB696D` `#8766A4`

## House style

These are hard defaults for this retained house style. An explicit target-journal rule or user-supplied figure template may override typography or panel-header syntax; record the override and apply it consistently across the complete figure set.

- Times New Roman throughout every visible text element, including panel labels, titles, axes, ticks, annotations, legends, color bars, map labels, and inset labels. Default body labels: 11 pt; panel titles: 12 pt bold. If final-size constraints require 9/10 pt, change the entire figure set consistently rather than shrinking isolated figures.
- Panel labels and titles must appear as one header in the exact form `(a) Title`, with lowercase sequential letters, parentheses, and one space. A bare `a`, a separated panel letter, or a title without its marker fails preflight. Align headers within rows/columns when their roles are parallel.
- Use black text. Use only [approved swatches](visual-exemplars.md#colour-roles) for designed marks. Preserve semantic roles using the current swatches. Compare at print size. Make each colour distinguishable and give it a defined role. Pair red/green distinctions with shape, line, or texture cues.
- Legends have no border. Prefer a transparent legend in genuine empty space or a reserved legend region; on a dense map, contour, or field, a compact neutral opaque or haloed background is allowed when it improves contrast without hiding evidence. Never cover data, labels, error bars, axes, or another panel.
- A bubble-size legend must use the same area scaling as the plotted bubbles. Separate size and color legends when they encode different quantities.
- Maps should be large enough to carry the spatial argument. A dominant map may occupy at least twice the area of one supporting panel. Use shared extent, normalization, and legend semantics for comparable maps. Inset maps need source boxes and connectors.
- Keep axis lines, units, tick conventions, and comparable panel sizes consistent. Align same-row x labels and same-column y labels.
- Reduce empty outer margins and panel gaps after preserving internal room for data and text. Tight layout means compact panel-to-panel spacing, not cramped content. Reject large unused regions caused by undersized panels, remote legends, or poorly chosen aspect ratios.
- Derive related colors from a small set of semantic base hues: one hue family per metric, material, mechanism, or direction; use lightness, saturation, alpha, texture, or outline for scenarios and uncertainty. Do not assign a new unrelated color to every series.

## Figure layout and space utilization audit

Run this separate final pass for every main and supplementary figure after the last export and again at placement size. A compact panel can still sit in a wasteful layout.

1. **Evidence and hierarchy.** Read the figure with its caption. Identify the decisive comparison and what each supporting panel contributes. Compare a candidate against the simplest valid view at the same width. Preserve a simple view if it communicates as much. Add a distribution, matched slice, decomposition, interval or inset only when the underlying observations support it. Keep the full range of material evidence.
2. **Inter-panel spacing first.** Render at final width. For every horizontal and vertical neighbour, inspect the gap between the visible edges including titles, ticks, labels, annotations, legends and colour bars. Measure the widest unexplained horizontal and vertical gaps on the export. Compare the axes boxes with the occupied artwork. Fixed-aspect maps, round plots and 3D projections often leave empty space inside their boxes. Grid spacing alone cannot verify fit.
Run the [intra-panel information density audit](#intra-panel-information-density-audit) on every panel before repacking.

3. **Repack.** Recover horizontal space first. Let the main comparison span columns, fit a profile or marginal summary into a narrow strip, align related edges and share scales only for comparable quantities. Shorten sparse rows. Move repeated explanations to the caption. Adjust camera, aspect-preserving placement or neighbours before shrinking type. Preserve map distances, legible labels and whitespace needed to distinguish groups. Remove outer padding and internal voids separately.
4. **Layer and colour check.** On white, try luminous, moderately muted fills with darker related strokes and neutral text. Test thin paths and broad areas separately. Use a hairline at ambiguous boundaries, a hollow marker for an actual crossing, or a linked section line for a plotted profile. Hide each extra layer and drop it if the reading is unchanged. Confirm identity across panels, readable grayscale and redundant cues for colour-dependent comparisons.
5. **Reject and retest.** Inspect the entire figure at print size and magnify joins. Reject clipping, obscured evidence, unintentional collisions, ambiguous keys and avoidable gaps that force smaller data regions. Check every similar panel across the set. Re-export and compare at equal width, including the placed version when supplied. Record figure ID, measured gaps and locations, retained space rationale, corrections, retest and any unverified placement in the working report. Never print audit notes on the figure.

## Live artist gate

Run the [layout check](figure-layout.md) on each multi-panel figure. Use one actual Text artist for each complete header, with no separate panel marker. Declare the precise owners of each shared legend. Measure from the outermost rendered panel decorations to the facing legend edge. Require 4–8 pt for outside keys. Check inside keys for containment and clearance. Fix any failure and rerun before export.

## Zero-overlap gate

At final publication size, inspect every panel for legend/data, legend/text, label/error-bar, title/panel, and adjacent-panel overlap; clipped labels, symbols, color bars, or annotations; inconsistent axes; excessive blank space; unreadable fonts after Word placement; distorted aspect ratio; inconsistent color meaning or duplicate legends; missing parentheses in panel headers; non-Times New Roman text; and internal audit terms, code names, failure labels, or process status.

Fix layout, text length, axis range, legend placement, or panel allocation before reducing font size. Treat any unintended text–text, text–graphic, legend–data, or cross-panel occlusion that hides evidence or changes interpretation as a failed figure. Intentional graphic layering—such as markers on lines, confidence bands, error bars, contours, networks, or map overlays—is valid when every layer remains interpretable.

Annotation text may not touch or cross tick labels, tick marks, axis spines, threshold lines, markers, error bars, or another annotation. It may sit over a background grid only when an opaque or haloed text treatment keeps both the label and data unambiguous. After `fig.canvas.draw()`, inspect rendered bounding boxes for every title, tick label, axis label, annotation, legend, and color-bar label; use explicit offsets or reserved space to eliminate unintended intersections. Automated geometry is a preflight, not a substitute for final visual inspection.

Inspect the exported asset at its final physical size. Verify raster DPI or vector output, font embedding, stroke widths, clipping, transparency and color mode, contrast and color-blind legibility, grayscale readability, preserved aspect ratio, and agreement between plotted values and verified source tables. The export—not only the notebook canvas—must pass.

## Figure-to-text gate

- Cite every panel in the main manuscript or corresponding SI section. Analyze distinct evidentiary roles individually; a systematic small-multiple, matched cohort, or repeated sensitivity series may be addressed as an explicit panel range or logically defined group when the caption enumerates its members and the prose explains the group-level pattern rather than reciting panels mechanically.
- Explain the relationship among panels, not only what each panel contains.
- Confirm that the caption independently defines the visual encoding and abbreviations.
- Confirm that the plotted numbers match the verified result tables and that the plotting notebook recreates the delivered asset.
- Run a portfolio-level review after individual figures pass: confirm chart-family diversity, map opportunities, palette consistency, panel-header syntax, balanced information density, and the absence of repeated visual grammar without scientific justification.

