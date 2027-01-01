---
name: scientific-manuscript-writing
description: Develop, revise, audit, and format scientific manuscripts, Supplementary Information, responses to reviewers, captions, figures, and publication Word files. Use for evidence-led storytelling, contribution framing, defensive writing audits, cross-document consistency, or journal-ready visual design. Do not use for ordinary reports, essays, or administrative documents.
---

# Scientific Manuscript Writing

Turn the supplied evidence into a clear scientific claim, a figure-led evidence chain, a self-contained Supplementary Information document, and publication-ready files. Follow the target journal and supplied templates first. Never transfer project-specific terms, results, or assumptions into a new study.

## Route the task

- First figure step, before layout or code: run `python scripts/prepare_references.py REVIEW` from this skill (Pillow and curl). This caches the 17 indexed originals privately. Open each matching PNG individually in a vision tool, including at least two complementary originals per project. Use a detailed region at readable zoom. Never substitute local example sheets for indexed originals. Follow [source verification](visual-exemplars.md#source-verification).
- Before final delivery run `python scripts/check_panel_review.py --set REVIEW` and reconcile the plate folders with the requested inventory.
- Before plotting open the actual source images and run the [reference and portfolio review](figure-design.md#reference-and-portfolio-review). A text index, thumbnail sheet or successful layout script alone cannot clear this step. Require independent visual sign-off.

- For writing, establish the documented problem or unresolved scientific observation before choosing a method-led narrative. Apply the [contribution test](writing-and-contribution.md#contribution-before-prose) and use meaningful experiment names throughout. For spatial or comparative figures consult the [external visual guide](visual-exemplars.md#external-composition-references).

- For any writing, polishing, shortening or rewriting, read [writing and contribution](writing-and-contribution.md). Start with the scientific question and the evidenced advance. Cut irrelevant process history and anticipatory defenses. Preserve evidence that could change the reader's judgment.
- Before returning edited prose, run the [Final Scientific Writing Audit](writing-and-contribution.md#final-scientific-writing-audit). Cover the whole final package for submission and the supplied scope for a partial edit. Report incomplete coverage honestly.
- For a full manuscript or a substantial revision, read [references/master-prompt.md](master-prompt.md) and [references/writing-and-contribution.md](writing-and-contribution.md).
- For reviewer responses, defensive writing audits, and submission checks, follow the [Defensive Writing Audit](writing-and-contribution.md#defensive-writing-audit). Run it as a separate paragraph-by-paragraph pass on the final manuscript, SI, and any response letter before signing off. Recheck affected passages after edits.
- For experimental design, analysis planning, result verification, or reproducibility, also read [references/evidence-and-workflow.md](evidence-and-workflow.md).
- For SI, captions, tables, cross-references, or abbreviations, read [references/si-and-captions.md](si-and-captions.md).
- For a Methods framework, conceptual figure or redraw, follow the [illustration workflow](figure-design.md#illustration-workflow) before opening PowerPoint. Generate and verify a full reference, then generate separate transparent objects and recompose with editable labels. Never start with slide shapes. For quantitative evidence use verified notebook plots only. A layout pass alone cannot clear the [data figure review](figure-design.md#mandatory-redesign-gate).

- Mandatory release gate for every composite or framework, including SI. Follow [render and compare](figure-design.md#render-and-compare). A single layout or a clean geometry report is a draft. Run `scripts/check_panel_review.py --plate DIRECTORY` on the selected render before delivery. No review evidence means no final sign-off.

- For every new or revised figure, run the [adaptive layout decision](figure-design.md#adaptive-layout-decision) before sign-off. Compare actual renders when a constraint competes with space. Keep a private record of the label and hierarchy decisions even when the validator is silent.

- Default to aligned peer panels. Enlarge any one panel only for a clearly justified main finding. Repeat the whole-figure collision and alignment review after every edit and on final exports. Use black text by default.

- For figure planning, plotting, figure review, or visual restyling, read [references/figure-design.md](figure-design.md) and [references/visual-exemplars.md](visual-exemplars.md). For plotting code or notebooks, also read [references/plot-notebook.md](plot-notebook.md). Inspect the bundled synthetic exemplars and any user-supplied licensed references as visual grammar while preserving the new study's evidence structure.
- In Word, use native editable equations even for a single variable in prose. Follow the [equation and script rules](word-template.md#equations) throughout the manuscript and SI. Verify actual structure and rendered typography.
- For a DOCX deliverable, read [references/word-template.md](word-template.md), use [assets/Manuscript Template.docx](../assets/Manuscript%20Template.docx), run `scripts/validate_docx.py` on the finished files, and follow the Documents skill's render-and-inspect gate. Require the Final Native Word Editing Quality Audit after the last save. Check both Word views and run `scripts/validate_docx.py --native-only` on every DOCX. Zero left-margin squares and zero nonbreaking spaces are mandatory even when PDF output looks correct.
- For final validation, read [references/self-validation.md](self-validation.md). A full manuscript, SI, or journal-ready package must run every role listed there as independent agents or isolated contexts unless the user explicitly forbids orchestration; a narrower task runs the roles affected by that task.

For revisions, run the [structural defense check](writing-and-contribution.md#read-without-the-review-history) before polishing sentences. Review the current science without the response letter first. Then reconcile every reviewer request, changed denominator, quotation and locator. For figures, **open the relevant rendered PNG** via the [visual guide](visual-exemplars.md) before choosing a layout. Preserve the strongest approved design and compare new exports at matched widths.

For new quantitative figures, use short inward ticks on left and bottom axes by default. Open the [paired-site examples](figure-atlas.md#paired-site-examples) for panel-level uncertainty, unit charts and compact comparisons. Use the third example for current tick and mathematical typography conventions. Judge overall layout separately from detail.

For spatial figures, compare [C1](../assets/visual-exemplars/C1.png) with [C2](../assets/visual-exemplars/C2.png) at print size. Choose local detail or a measured cross-section based on the question. For matched observations inspect [D](../assets/visual-exemplars/D.png). The [example notebook](../assets/visual-exemplars/plot.ipynb) has one independent cell per figure. Adapt the layout to verified project data. Keep the approved panels unchanged when testing a local revision.

After filling a template, check actual replacement text, full-width figures and live fields using the [filled-copy check](word-template.md#filled-copy-check). Repeat after the final field update and pagination.

For every figure, [test whether each element earns its space](figure-design.md#backgrounds-and-colour). Default to white. Remove layers that add no evidence or reading aid, even when data exist for them. Choose harmonious, distinguishable colours and preserve their meaning across the paper.

For figure work, first follow the [local reference search and render check](figure-gallery.md) when configured. Keep every existing atlas, notebook and validation requirement. Then use the [12-page figure atlas](figure-atlas.md) to select and open the most relevant rendered example. Compare its information hierarchy against a simpler view. Plan the whole figure before assigning axes. Prioritize horizontal space between neighbouring panels. Before handoff run the [Figure Layout and Space Utilization Audit](figure-design.md#figure-layout-and-space-utilization-audit) for every main and SI figure.

For sparse panels, inspect the [compact examples](figure-atlas.md#compact-multi-panel-figures) and run the [intra-panel check](figure-design.md#intra-panel-information-density-audit). Size each panel by the comparison it supports. Apply the [mandatory redesign gate](figure-design.md#mandatory-redesign-gate) to every main and SI panel. Block sign-off on any trigger until a structurally different export, matched comparison and documented choice exist. A shorter or recoloured copy alone fails.

Before exporting any multi-panel Matplotlib figure, run the [live layout validator](figure-layout.md). Require one Text object per complete panel header and a measured 4–8 pt external legend gap to its declared panel group. A failure blocks approval. Inspect the rendered export as well.

## Core workflow

1. Read the journal rules, template, research materials, data, code outputs, current figures, and references. Record missing or unverified inputs without inventing them.
2. State one central scientific claim and map each supporting finding to its analysis, figure panels, innovation, and contribution. Resolve evidence problems before polishing prose.
3. Freeze the verified evidence base. Do not use a preferred direction, ranking, or significance result as the condition for accepting an analysis.
4. Organize Results around scientific findings and figures. Cite and interpret every panel in order. Use conceptual or framework panels only when a Methods overview genuinely needs them; Results panels must carry data or analysis.
5. Build Title, Abstract, Introduction, Discussion, SI, captions, and any cover letter around the same contribution. Keep claims, numbers, terminology, units, colors, and numbering synchronized.
6. For a full manuscript or journal-ready package, run the required cold-read roles as separate agents or isolated contexts when orchestration is available; do not blend them into one simulated multi-role review. Integrate only after independent reports are frozen, fix supported issues, and repeat affected technical, field-expert, reader, visual, and publication-file checks until they pass.

   For final writing review, require independent reports from the Scientific contribution editor and the Evidence and narrative balance reviewer under [self-validation](self-validation.md). Apply the [structural defensive writing audit](writing-and-contribution.md#structural-defensive-writing-evidence-weight-and-narrative-balance) across the main text, SI and any response. Resolve material omissions and misplaced emphasis before sign-off.

7. After integrating edits, complete the dedicated writing audit on the delivery version. Reopen affected checks after any correction. Keep review notes outside the manuscript.

8. Treat each reported defect as a prompt to check the entire comparable population across the in-scope manuscript, SI and submission files. Find the cause, repair every confirmed instance, preserve approved work, then repeat the scan on the delivery version. For Word deliverables complete the [Final Word Typography and Publication Audit](word-template.md#final-word-typography-and-publication-audit).

## Non-negotiable standards

- Do not fabricate data, methods, results, references, or certainty. Mark unresolved facts for verification.
- Write a discovery-led paper, not an academic project report. Remove code variable and column names, script/notebook/cell identifiers, debugging chronology, discarded-trial narration, internal audit labels, AI-review language, and hypothetical reviewer rebuttals from narrative prose and figure labels. Preserve final stopping/selection rules, negative controls, convergence or replication failures, robustness evidence, exclusions, and protocol deviations when they affect validity. Where exact identifiers are needed in an SI data dictionary or reproducibility mapping, pair each one with a human-readable scientific term.
- Do not scatter defensive sentences after findings or repeatedly state what the study does not prove. Keep real study-level limitations brief and integrated at the end of Discussion. Preserve conditions or uncertainty that materially change a claim.
- Treat non-positive or null results as evidence when they change the scientific interpretation. State the resulting insight; do not hide it or narrate it as a failed experiment.
- Use simple, idiomatic English. Lead with the innovation and finding, retain only decision-relevant numbers, and explain the contribution before technical detail overwhelms it.
- Define abbreviations independently in the main text, SI, and every figure caption that must stand alone.
- Make captions objective and self-contained; keep interpretation, mechanism, contribution, and extended analysis in the main or SI narrative.
- Do not create Extended Data as part of the default general deliverable. Use the main manuscript and SI unless the user separately requests a journal-specific structure.
- Preserve user edits and template conventions. Make surgical changes, then render and visually inspect every page and every figure at final size.
