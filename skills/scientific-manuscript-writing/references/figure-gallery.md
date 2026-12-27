# Local visual reference search and final render check

Use a trusted external [AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery) checkout with Python 3.10+ and Pillow 10+. Tested revision `4267ab23982ca618c8fb95a47ae21e691cbbeb7e`. Its included preview pack is sufficient. The default location is `~/.local/share/scientific-manuscript-writing/AgentFigureGallery`. To override it set AGENTFIGUREGALLERY_ROOT to that checkout or pass --root before the command. No network, server or global install is needed at runtime. Without a trusted checkout use the bundled atlas and record the fallback. Never run code from a candidate.

To enable the optional bridge, obtain a trusted copy outside your project. With Git and Pillow installed, run the following from the skill folder. Replace the example folder names with your own external paths.

```sh
git clone https://github.com/Dsadd4/AgentFigureGallery.git /path/to/gallery
git -C /path/to/gallery checkout 4267ab23982ca618c8fb95a47ae21e691cbbeb7e
python -B scripts/gallery.py --root /path/to/gallery find multi_panel_figure spatial_map line_chart --out /path/to/local-review
```

Use the same `--root` for inspect and feedback if you do not set the environment variable. The bridge imports Python modules from this checkout. Do not point it at an untrusted project. The [upstream project](https://github.com/Dsadd4/AgentFigureGallery) retains its own license. No upstream code or previews are bundled here.

Keep the approved figure structure as the baseline. Evaluate whole-figure preferences separately from panel details. Follow the [composition and evidence check](figure-design.md#preserve-the-composition-and-improve-the-evidence-inside-it). Treat gallery rankings as suggestions only. Do not import outside layout defaults.

1. Before sketching, derive the comparison, unit, pairing and uncertainty from the data. Query at least two relevant families plus multi_panel_figure. Pass only generic chart terms. Example from the skill directory:

```
python -B scripts/gallery.py find multi_panel_figure spatial_map line_chart box_violin_distribution scatter_plot --out <local-review-folder>
```

2. Open references.png. Check the original previews using sources.json when useful. The shortlist removes byte-identical previews across families. Some tags are inaccurate. For a complex plate also open `examples/self_evolution_showcase/figures/showcase_iter3_nature_plate.png` under the checkout if available. Compare at least three distinct layouts with our atlas. Reject irrelevant matches regardless of score. Record the candidate IDs, what to borrow and what to reject per figure. Translate useful details such as shared ordering, linked zooms, aligned margins and uncertainty into original notebook code. Avoid extra encodings without evidence. Draw two genuinely different arrangements when the existing density gate triggers.
3. Our plot.ipynb, typeface, single-object panel headers, colour, live validator, legend distances, spacing and redesign rules always govern. No gallery dependency in plotting cells. After export run `python -B scripts/gallery.py inspect <figure.png> ...`. Check flagged edges and crowded or empty areas visually. Repeat for individual panel crops when a dense neighbour could hide a sparse panel. Resolve confirmed defects and rerun. Global occupancy is a warning signal only. Never fill blank areas with decoration.
4. Only on explicit user feedback about a public candidate, run `python -B scripts/gallery.py feedback like CANDIDATE_ID` (or reject/select). Reuse the local ranking profile and relevant non-sensitive style preferences. Never infer approval. Use AFG_PROFILE_DIR outside the project to isolate users or trials. Keep contact sheets, preferences and private figures outside commits. Do not archive manuscripts, data or project code in gallery memory. Respect [upstream attribution](https://github.com/Dsadd4/AgentFigureGallery/blob/main/THIRD_PARTY_ATTRIBUTION.md). Use the gallery as design reference only.
