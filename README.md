# Scientific Manuscript Writing Skill

[![Reusable Skill](https://img.shields.io/badge/Reusable-Skill-111827)](https://agentskills.io/specification)
[![GitHub stars](https://img.shields.io/github/stars/yizheng-hub/scientific-manuscript-writing-skill)](https://github.com/yizheng-hub/scientific-manuscript-writing-skill/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A reusable skill for scientific manuscript writing, academic editing, narrative Supplementary Information (SI), publication figures, captions, verified references, reproducible plotting, and journal-ready Word deliverables.

It is designed for researchers who want one evidence-led workflow spanning manuscript structure, innovation and contribution framing, AI-defensive-writing removal, figure design, SI organization, reference verification, reader-role validation, and final DOCX formatting.

The skill emphasizes:

- a single, explicit innovation and contribution across the title, abstract, introduction, results, discussion, and cover letter;
- simple English and funnel-shaped abstracts and introductions
- a [Final Scientific Writing Audit](skills/scientific-manuscript-writing/references/writing-and-contribution.md#final-scientific-writing-audit) that checks the central contribution, plain English, paragraph logic, unnecessary research history, Highlights and editorial letters against the final evidence
- a dedicated [Defensive Writing Audit](skills/scientific-manuscript-writing/references/writing-and-contribution.md#defensive-writing-audit) that reviews the manuscript, SI, and responses to reviewers paragraph by paragraph while protecting material disclosures and adverse findings
- discovery-led prose that excludes code variables, trial logs, tuning chronology, and project-report narration from the manuscript;
- figure-led results in which every results panel is data-backed, cited, and interpreted in order;
- independently readable SI sections with figures and tables interspersed in the narrative;
- self-contained captions, independent abbreviation definitions, and verified citation support;
- reproducible `plot.ipynb` figure generation, task-based whitespace and height checks, axis-integrity rules, compact panel engineering, and a strict unintended-occlusion gate;
- three-line Word tables, native editable equations, first-citation supplementary numbering, and a no-black-square DOCX preflight;
- independent-agent cold reads by an academic editor, broad reviewer, field expert, technical reviewer, cross-disciplinary reader, in-field novice, and high-school/news reader, followed by conflict-aware integration;
- a generic `Manuscript Template.docx` retaining the house Word styles for main text, SI, and a cover letter.

Extended Data is intentionally not part of the default structure because it is journal-specific. Add it only when the target journal requires it.

## Compatible agents

The core package follows the portable Agent Skills layout and does not depend on one model provider. It can be installed for Codex, Claude Code, Kimi CLI, and other agents supported by `gh skill install`.

| Agent | GitHub CLI installation |
|---|---|
| Codex | `gh skill install yizheng-hub/scientific-manuscript-writing-skill scientific-manuscript-writing --agent codex --scope user` |
| Claude Code | `gh skill install yizheng-hub/scientific-manuscript-writing-skill scientific-manuscript-writing --agent claude-code --scope user` |
| Kimi CLI | `gh skill install yizheng-hub/scientific-manuscript-writing-skill scientific-manuscript-writing --agent kimi-cli --scope user` |

The optional `agents/openai.yaml` file supplies UI metadata for OpenAI hosts. Other agents ignore it and use the same `SKILL.md`, references, and assets.

## Install

### Option 1 — GitHub CLI

Choose the agent identifier from the table above and install at user scope. For example:

```bash
gh skill install yizheng-hub/scientific-manuscript-writing-skill scientific-manuscript-writing --agent claude-code --scope user
```

To check for later updates:

```bash
gh skill update scientific-manuscript-writing
```

### Option 2 — ask an agent to install it

If the agent can run shell commands or has a skill installer, send:

```text
Install the public Agent Skill from
https://github.com/yizheng-hub/scientific-manuscript-writing-skill.
The skill path is skills/scientific-manuscript-writing.
Install it for this agent at user scope, review the files before enabling it,
and tell me when a new session can use it.
```

In Codex, the equivalent explicit prompt is: `Use $skill-installer to install the skill at skills/scientific-manuscript-writing from this repository.` Installer names and explicit-invocation syntax can differ in other agents.

This repository follows the standard `skills/<skill-name>/SKILL.md` discovery layout.

## Use it

Start a new agent session and ask it to use the `scientific-manuscript-writing` skill. In Codex, the explicit form is:

```text
Use $scientific-manuscript-writing to revise this paper.

Target journal: [journal]
Task: [full manuscript / abstract / introduction / discussion / SI / figures / captions / Word formatting]
Main contribution: [your current best statement, if available]
Files: [draft, SI, figures, data, code, references, and journal template]

Preserve scientific accuracy, use simple English, remove defensive AI-style writing,
and return a journal-ready DOCX using the included manuscript template.
```

Agents that support automatic skill discovery may load it when a request clearly concerns high-level manuscript revision, SI, scientific figures, captions, evidence consistency, or publication Word formatting. Explicitly naming the skill is the most reliable cross-agent entry point.

## What to provide

For the best result, provide the target journal and article type; current manuscript and SI; figures and captions; source data or verified result tables; analysis/plotting code; reference library; and any required Word or journal template. Missing evidence is marked for verification rather than invented.

## Paired-site figure examples

[Spatial comparison](skills/scientific-manuscript-writing/assets/paired-sites/fig1.png) · [Weekly trajectories](skills/scientific-manuscript-writing/assets/paired-sites/fig2.png) · [Paired differences](skills/scientific-manuscript-writing/assets/paired-sites/fig3.png) · [Reproduce the figures](skills/scientific-manuscript-writing/references/figure-atlas.md#paired-site-examples)

![Paired treatment differences at simulated sites](skills/scientific-manuscript-writing/assets/paired-sites/fig3.png)

The [optional AgentFigureGallery integration](skills/scientific-manuscript-writing/references/figure-gallery.md) searches a local reference library, learns from explicit choices on public candidates and checks rendered figures. The notebook and built-in atlas work independently. Third-party previews and personal preferences stay outside the repository.

## Advanced scientific figure atlas

[Browse the 12-page PDF](skills/scientific-manuscript-writing/assets/figure-atlas/Atlas.pdf) · [Choose a chart by question](skills/scientific-manuscript-writing/references/figure-atlas.md) · [Run the notebook](skills/scientific-manuscript-writing/assets/figure-atlas/plot.ipynb)

Each page uses simulated data. Explore [maps and sections](skills/scientific-manuscript-writing/assets/figure-atlas/09.png), [correlation networks](skills/scientific-manuscript-writing/assets/figure-atlas/10.png) and [response surfaces](skills/scientific-manuscript-writing/assets/figure-atlas/12.png). Each independent cell regenerates a complete page as PNG, SVG and PDF. The [final layout audit](skills/scientific-manuscript-writing/references/figure-design.md#figure-layout-and-space-utilization-audit) checks spacing between panels at publication size.

### Compact multi-panel examples

[Compare paired estimates](skills/scientific-manuscript-writing/assets/compact-figures/Focus1.png) · [Trace counts across groups](skills/scientific-manuscript-writing/assets/compact-figures/Focus2.png) · [Align distributions with estimates](skills/scientific-manuscript-writing/assets/compact-figures/Focus3.png)

The [design notes](skills/scientific-manuscript-writing/references/figure-atlas.md#compact-multi-panel-figures) explain how to reclaim space inside sparse panels. The [three-cell notebook](skills/scientific-manuscript-writing/assets/compact-figures/plot.ipynb) generates all data and graphics locally.

### Coastal dune examples

[Spatial profiles](skills/scientific-manuscript-writing/assets/dune-figures/Fig1.png) · [Storm phases](skills/scientific-manuscript-writing/assets/dune-figures/Fig2.png) · [Paired effects](skills/scientific-manuscript-writing/assets/dune-figures/Fig3.png) · [Reproducible notebook](skills/scientific-manuscript-writing/assets/dune-figures/plot.ipynb)

The [redesign workflow](skills/scientific-manuscript-writing/references/figure-design.md#mandatory-redesign-gate) requires a structurally different candidate when a panel wastes space. The [local review checker](skills/scientific-manuscript-writing/scripts/check_panel_review.py) assembles a side-by-side view and checks the review record. All three figures use synthetic data.

### Check panel titles and legends

The [Matplotlib layout validator](skills/scientific-manuscript-writing/scripts/validate_figure_layout.py) checks live panel title objects, legend ownership and external clearance in points. See the [three-panel example](skills/scientific-manuscript-writing/references/figure-layout.md) for a legend shared by two panels.

## Visual examples

These three figures use synthetic data. [Read the design notes and example captions](skills/scientific-manuscript-writing/references/visual-exemplars.md) or [run the notebook](skills/scientific-manuscript-writing/assets/visual-exemplars/plot.ipynb). Each cell independently exports one figure as PNG, PDF and SVG.

### C1 · Where are the individual stations?

A locator and enlargement show local detail alongside the measured profiles.

![Synthetic relief map with station detail and profiles](skills/scientific-manuscript-writing/assets/visual-exemplars/C1.png)

### C2 · How does depth change across transects?

The same stations are shown with depth bands and a transverse section. Compare the two layouts at equal width.

![Depth bands linked to a transverse section and longitudinal profiles](skills/scientific-manuscript-writing/assets/visual-exemplars/C2.png)

### D · How consistent is the paired change?

The distributions, paired estimates and counts show spread, uncertainty and direction.

![Paired changes, split distributions, estimates and direction counts](skills/scientific-manuscript-writing/assets/visual-exemplars/D.png)

## Main files

- `skills/scientific-manuscript-writing/SKILL.md`: routing and non-negotiable standards.
- `skills/scientific-manuscript-writing/references/master-prompt.md`: comprehensive Chinese reusable prompt.
- `skills/scientific-manuscript-writing/references/`: writing, evidence, SI, caption, figure, Word, and validation contracts.
- `skills/scientific-manuscript-writing/references/plot-notebook.md`: self-contained notebook and layout-engineering contract for reproducible figures.
- `skills/scientific-manuscript-writing/assets/Manuscript Template.docx`: de-identified master Word template.
- `skills/scientific-manuscript-writing/assets/visual-exemplars/`: original synthetic figure exemplars showing map-led hierarchy and mixed evidence grammar without copying any study.
- `skills/scientific-manuscript-writing/scripts/build_visual_exemplars.py`: reproducible generator for the original synthetic figure exemplars.
- `skills/scientific-manuscript-writing/scripts/validate_docx.py`: structural preflight for fonts, three-line tables, rasterized equations, native equation layout and numbering, supplementary naming/order, cross-reference grammar and bold runs, and black-square paragraph properties.

## 中文快速使用

这是一个通用 Agent Skill，不限于 Codex。可以将仓库地址发给 Codex、Claude Code、Kimi CLI 或其他支持 Agent Skills 的智能体，并附上：

```text
请安装这个公开仓库中的 Agent Skill：
https://github.com/yizheng-hub/scientific-manuscript-writing-skill
Skill 路径是 skills/scientific-manuscript-writing。
请按当前智能体的用户级 Skill 目录安装，并在启用前检查文件。
```

安装完成后，新建一轮对话并写：

```text
请使用 scientific-manuscript-writing Skill，按照目标期刊要求完善这篇论文的正文、SI、图片、caption、参考文献和 Word 排版。
```

## Privacy and reference images

This public package contains only generic, de-identified instructions and placeholders. It contains no manuscript-specific title, authors, study topic, data, results, figures, review comments, file paths, or submission details.

Published reference images are not redistributed here because their licenses may not permit republication. The repository instead includes original synthetic exemplars that demonstrate transferable composition, hierarchy, typography, palette, and evidence encoding without reusing published data or artwork. Users may also supply reference figures they are entitled to use; the skill will extract visual principles without copying scientific content.

## License

MIT. Third-party documents, figures, journal styles, and trademarks remain subject to their respective rights and terms.
