---
name: scientific-manuscript-writing
description: Develop, revise, audit, and format scientific manuscripts, Supplementary Information, responses to reviewers, captions, figures, and publication Word files. Use for evidence-led storytelling, contribution framing, defensive writing audits, cross-document consistency, journal-ready visual design, graphical abstracts, publication integrity, submission readiness or editorial correspondence. Do not use for ordinary reports, essays, or administrative documents.
metadata:
  version: "2.7.0"
---

# Scientific Manuscript Writing 2.7.0

## Mandatory first action for any framework, methodology or conceptual diagram

Read references/framework.md and references/figure-design.md (Illustration workflow) immediately. Map dependencies. Use Image Generation for a whole reference, inspect and freeze it BEFORE separate Image Generation calls for each text-free transparent object. Only then reconstruct in PowerPoint with movable PNGs, native editable Times New Roman labels and connectors. No shape-drawn subjects, stock substitutes, flattened reference or fake generation logs. Keep original files, run scripts/check_framework.py and the full delivery gate. If a stage is unavailable report incomplete. Never silently substitute another workflow.

Before designing any figure read references/composite.md. Complete its colour trials on the chosen structure before delivery. Use scripts/figure_palette.py for every plot. Select from G01–G20 using groups(), 44 exact colours. Use opaque fills. Check both live artists and rendered PNGs. Its SVG swatches are binding wherever older examples suggest alternatives. Read the complete writing instructions for text, including references/operating-rules.md, references/writing-and-contribution.md and the full write work order.

## Mandatory scientific editing review

Apply [four editing passes](references/revision-audit.md) for writing and review. For revisions freeze the original and run scripts/check_revision.py before sign-off. Include revisions in the delivery plan and resolve every changed passage against evidence. Preserve all prior scientific and formatting checks.

## Task-specific editorial review

Use the [review matrix](references/manuscript-matrix.md) through scripts/work_order.py. It supplements all inherited writing, figure, revision and Word requirements. For a complete submission use plan write si figure word submit review plus any applicable special tasks. For excerpts select the relevant rows. For planning or drafting use these privately, never as a mandatory visible article structure. For full readiness sign-off verify a private record using scripts/manuscript_review.py with the same tasks and --record FILE. Each ID maps to status (verified or inapplicable) and basis (evidence location or reason). Leave unsupported checks open and report gaps. Never transmit, submit, withdraw or contact anyone without explicit user authorization.

## First analysis step

Read [evidence to manuscript](references/story-design.md) first for quantitative writing and plots. For matched repeated measures run the paired evidence module, prototype the linked comparison and write from its findings. Treat the full inherited standards as binding. Start with the short work order. Use --full to expand the complete relevant prompt for the audit.

## Start with the deliverable

Respect user scope, privacy, target journal and supplied templates. Work locally. Keep project data and review records out of the skill. Route each requested artifact below. Run `python -X utf8 scripts/work_order.py write figure word` from the skill directory, substituting the applicable tasks. Read the resulting sections and the linked specialist instructions before their stage. For long output read in chunks. Without Python use the same numbered sections in [the full prompt](references/master-prompt.md). The [original operating rules](references/operating-rules.md) remain binding for all routes. Review is automatic. Apply only in-scope checks to excerpts.

| Task | Sections and handoff |
|---|---|
| plan | 1–2. Study design, verification, evidence and provenance |
| write | 1–7,12. Apply [two-way argument review](references/writing-and-contribution.md#test-the-argument-in-both-directions). Claims, English prose, citations and scientific editing |
| si | 5,7,10–12. Continuous SI, captions and synchronized cross-references |
| response | 2–5. Reviewer questions, evidence, changes and locators |
| figure | 7–10,13. Data plots, legends, portfolio and notebook |
| framework | 7–10. Methods illustration and editable reconstruction |
| word | 5,10,14. Template styles, editable mathematics and native inspection |
| integrity | Check evidence provenance, permissions and related submissions |
| graphical | Graphical abstract plus framework or figure as appropriate |
| submit | Submission preparation including integrity and final proofs |
| editor | Correspondence and appeals, draft only |
| review | 15–16. Independent review and release |

## Execution contract

Before drafting, list requested files in a private plan.json at the project root. Example:

```json
{"texts":["paper.txt"],"documents":["paper.docx"],"review":"REVIEW","plates":{"1":"Fig1.png"}}
```

Use only requested deliverables. Plate keys name review subfolders. For clean copies set line_numbers to false only when requested. Run `python scripts/check_delivery.py /path/to/plan.json` after assembly for file tasks. Resolve missing or stale outputs and report remaining failures. This checks artifacts and never certifies scientific or aesthetic quality. The [original entry](references/legacy-entry.txt) is archived verbatim.

## Execute in dependency order

1. **Evidence.** Before drafting, derive a private ledger from source files. One row per claim with its question, unit of analysis, denominator, contrast direction, statistic, source and material counterevidence. Check the aggregate against relevant subgroups and costs. For paired samples compute within-pair changes before summarizing. Never infer individual benefit from an average. Mark unverified claims and missing sources.
2. **Story.** Write a one-sentence answer in plain language and state what decision or understanding changes. Test it against the ledger. Narrow unsupported claims now. Give each section a distinct job. Retain adverse evidence where it affects inference. Audit implicit defenses, lab-log language and technical shorthand across all artifacts.
3. **Visual evidence.** First run `python scripts/prepare_references.py REVIEW` in a private workspace using an absolute REVIEW path. Open matching full originals individually and inspect dense details. See [source verification](references/visual-exemplars.md#source-verification). Record a transferable relationship and a rejected feature per plate. Choose layout from the central comparison. Render at least two structures and compare with references and sibling figures. Run live layout checks and [portfolio review](references/figure-design.md#reference-and-portfolio-review). Keep all versions private. If sources or reviewers are unavailable deliver a clearly marked draft.
4. **Assembly.** Reconcile all numbers and ordered panel callouts with the ledger. Read captions independently. Open the [Word template](assets/Manuscript%20Template.docx) for Word work. Run `python scripts/validate_docx.py FILE.docx` and repeat with `--native-only`. Inspect native Word and every rendered page separately. Report each unavailable check.
5. **Release.** Follow [role assignments](references/self-validation.md). Compare the file inventory to requested outputs. Run `python scripts/check_panel_review.py --set REVIEW` for figures after independent review. Confirm every requested plate has its own decision. Fix a defect across the entire affected population, rerender and repeat review. Never conflate executable checks with evidence accuracy, visual judgment or editorial approval.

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
