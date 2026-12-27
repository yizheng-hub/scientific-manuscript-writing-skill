# Word template and formatting contract

Use `../assets/Manuscript Template.docx` as the house-style source for main manuscripts, Supplementary Information, and cover letters. Target-journal requirements and an explicitly supplied journal template override this asset.

## Template structure

The DOCX contains three reusable parts:

1. main manuscript skeleton;
2. narrative SI skeleton with figures and tables interspersed;
3. one-page cover-letter skeleton.

When authoring a deliverable, copy the template and retain only the relevant part. Do not submit the master file with unused template sections. “Match the template” means reuse its section geometry, Word style definitions, paragraph rules, caption/table treatment, line-number settings, page-number fields, and cross-reference treatment; manually recreating a visually similar document is not sufficient.

## Filled-copy check

1. Test template changes on a disposable copy. Replace an abstract and a body paragraph and insert full-width inline figures in both the main text and SI. Confirm ordinary text remains black, upright Times New Roman. Check for direct formatting on replacement runs, inherited title rules, picture borders and padding paragraphs. Replace only the intended text. Preserve native math, superscripts, bookmarks and field boundaries.
2. Introduce each SI item where it first supports the main claim. In the SI, introduce Table S1 in context before its title. Use one ordinary space between a label and its number. Keep conjunctions in regular weight. Recheck callouts after renumbering.
3. Retain intentional section boundaries. Remove hard page breaks used to position sample content. Repaginate the filled copy and inspect every page for isolated headings, detached captions, split rows, blank pages, clipping and continuous review line numbers. Adjust layout without changing the scientific meaning. Repeat on the final document.
4. Test a live bookmark reference in a copy. Check the target, displayed value and formatting after refreshing fields in Word. If a citation manager is used, refresh citations and bibliography with that manager in a working copy. Compare the citation order, field integrity and bibliography with the source. A successful REF update verifies only that field. Report any unavailable manager or untested refresh explicitly.

## House formatting

- A4 portrait; 1.25 in left/right and 1.0 in top/bottom margins unless the journal template specifies otherwise.
- Times New Roman throughout.
- Main text and equations: 12 pt; justified; 1.5 line spacing; first-line indent of two characters (24 pt, implemented as approximately 0.33 in for 12 pt text); 6 pt before/after in the current house style.
- Main section headings: 14 pt bold; subsection headings: 12 pt bold.
- Figure captions, table cells, and references: 11 pt.
- Place each figure in a centered figure paragraph with 12 pt space before and 0 pt after. Preserve its aspect ratio and final publication width.
- Set each figure caption to 0 pt before and 12 pt after. Do not insert blank paragraphs to simulate figure or caption spacing.
- Every Figure, Table, Section, and panel cross-reference in the main manuscript and SI uses the bold treatment demonstrated by the template, including references from the main text into SI and references within SI. Parentheses, commas, semicolons, and conjunctions remain regular weight.
- Continuous line numbering and centered page numbers are enabled for review copies.
- Captions use `(a)`, `(b)`, ... and include independent abbreviation definitions.

## Data tables

- Format every ordinary data or text table as a three-line table. Use only a 1.5 pt top rule, a 0.5 pt rule below the header row, and a 1.5 pt bottom rule. Remove left, right, vertical, and all other internal rules. Do not approximate this with gray gridlines or a generic table style.
- Use Times New Roman 11 pt for all table headings and body cells unless an explicit journal template overrides it. Preserve the template's cell margins, paragraph spacing, line spacing, alignment, and table-caption style; do not shrink text to make an overwide table fit.
- Keep a table within the text width by revising labels, column widths, orientation, or table structure. Never solve overflow with unreadably small type.
- The borderless two-cell display-equation container is a layout table, not a data table, and is exempt from the three-line rule.

## Paragraph pagination markers

### Final Native Word Editing Quality Audit

1. Open the final DOCX in desktop Word. Inspect with Show All on and off. Require zero left-margin squares and zero nonbreaking spaces. A clean PDF or hidden marks cannot waive either failure.
2. Use ordinary U+0020 spaces in prose, names, references, labels and units. Reject U+00A0, U+202F, U+2007, zero-width layout tricks and padding with repeated spaces. Preserve real degree signs, math, superscripts, fields and bookmarks. Keep authors in one naturally wrapping paragraph separated by commas and ordinary spaces. Avoid forced wrapping. Check intentional address and signature lines individually.
3. Clear enabled keepNext, keepLines, pageBreakBefore and suppressAutoHyphens in direct formatting, defaults and both style files. Check inheritance and all stories including tables, text boxes, notes, headers and footers. Explicit off overrides are safe. Fix stranded headings and split captions with template spacing, reflow or purposeful section breaks. Never reinstate a prohibited mark.
4. After any edit or citation refresh, save, close, reopen and repeat across all files. Run scripts/validate_docx.py --native-only on every final Word file and the full validator on template-based manuscripts and SI. Repair at the source and rerun both checks. The focused check cannot certify publication formatting or actual Word appearance. Record the two Word views and each check separately. Report unavailable checks as unverified.

## Check placement, revision marks and notation

- In an interleaved manuscript or SI, insert the figure or complete table group immediately after the paragraph that first discusses it, on the next page if needed. Follow a required end-placement format when applicable. Keep findings in Results. At sentence start use **Fig. 1** too. Cite the exact SI section, table or panel for each supported claim.
- Leave one house-style line (12 pt) before the table title. Identify what follows the table by function. Decoding details take a bold **Note:** prefix plus a regular space, Times New Roman 10.5 pt (Chinese size five), 12 pt after. Keep design rationale and interpretation in normal prose. Bold only the caption label and identifier unless the supplied template requires more.
- Use upright digits and physical units. Distinguish a unit from a variable by meaning. Apply the house italic operator treatment to ±, <, >, ≤, ≥ and ≠ as well as arithmetic signs in equations, unless the journal prescribes otherwise. Check actual math glyphs after Word rendering.
- When highlighting is requested, mark complete changed words including hyphenation changes. Remove accidental standalone highlighted blanks, punctuation and partial words. Preserve intentional marks and requested colors. Keep accepted layout and live citation fields. Refresh on a working copy and compare field counts, visible citations and all response locators against the final paginated text. Never flatten the editable master.

## Equations

- Insert even a lone mathematical variable as an inline Word Equation in prose, definitions, captions, notes and table cells throughout the main text and SI. Keep ordinary numbers, units and prose in text. Cross-check each defined symbol against its later occurrences. Convert any linear input to editable Professional form. Reject visible code, raw TeX, underscores, carets and font tricks.
- Use Word's Superscript or Subscript character property for nonmath scripts (affiliation markers, chemical indices and unit powers). Use structured equation scripts inside math (OMML sSub, sSup or sSubSup). Never substitute raised or lowered Unicode lookalikes, small fonts or baseline shifts.
- House style uses italics for variables, symbolic quantities and operators including equals, plus and minus. Keep digits upright even in indices, powers and coefficients. Split mixed runs by style. Use no typed spaces around operators, including nonbreaking or thin spaces. Preserve Word's automatic math spacing. Check both properties and final appearance because math fonts may render operators without visible slant.
- During final review, open representative inline and display expressions in Word's equation editor where available. Verify scripts are independently editable. The structural preflight cannot identify every variable in prose or guarantee rendered slant.

- Use native editable Word equations (OMML/Word Equation), not plain-text approximations, screenshots, SVG/EMF pictures, or raster images. An equation stored as any image object is a structural failure, even when it looks sharp in the rendered page.
- Place each display equation in a borderless, unshaded one-row, two-column table. Use a wide left cell for the centered equation and a narrow right cell for the number in the form `Eq. (1)`.
- Vertically center both cells. Keep the number aligned consistently and update it sequentially according to the target journal. Do not simulate the layout with spaces or tab stops.
- Keep inline equations as native Word equation objects within the sentence.
- Every display equation receives a sequential number unless the target journal explicitly exempts a specific equation class. A native equation placed as a stand-alone paragraph outside the two-cell container fails the house style.

## Cross-reference grammar and bold runs

- One panel: bold `Fig. 2a`.
- Two panels: bold `Figs. 2a`, regular ` and `, and bold `b`. Implement these as separate Word runs. Do not write `Fig. 2a,b`, `Fig. 2a and b`, or bold the conjunction.
- A continuous panel range may be written as bold `Figs. 2a–c`. For non-contiguous panels, bold each reference token while keeping commas and `and` regular.
- Apply the same run-level rule to multiple Figures, Tables, and Sections. The object label and identifier are bold; connecting prose and punctuation are not.
- Compound examples: regular `(` + bold `Fig. S1a` + regular `)`; bold `Figs. 2a` + regular `, ` + bold `c` + regular ` and ` + bold `e`; bold `Figs. 2` + regular ` and ` + bold `3`.
- Use `Fig. S1` and `Table S1` for supplementary objects. Number top-level SI headings `S1. [Topic]`, `S2. [Topic]`, ... and cite them as `Section S1`, `Section S2`, .... Do not use `Supplementary Fig. 1`, `Supplementary Figure 1`, `Supplementary Section 1`, or a supplementary number without the `S` prefix.
- Cross-reference formatting must be applied to the actual Word runs or fields, not simulated with Markdown asterisks. Recheck it after fields are updated or materialized.
- Give every inserted figure explicit figure-role alt text such as `Figure 2`. Generic `Picture 1` metadata is not sufficient for the structural preflight because it cannot distinguish a real figure from a rasterized equation.

The template was distilled from supplied manuscript-format references and then rewritten with generic placeholders. It deliberately omits project-specific text and Extended Data.

## DOCX workflow

1. Read the target-journal instructions and compare them with the template.
2. Copy the template; do not edit the retained asset.
3. Apply the template's real Word styles and section properties. Do not rebuild the document from a blank DOCX or approximate the styles with direct formatting unless a journal override requires it.
4. Preserve figure aspect ratios. Check that every figure and caption fits the page without overlap or clipping.
5. Use one journal-appropriate caption placement, never a duplicated caption list plus repeated full captions unless the journal explicitly requires both. Use dynamic numbering/cross-references where the workflow supports them; otherwise run an explicit numbering audit.
6. Update fields, page numbers, line numbers, bookmarks, cross-references, and numbering.
7. Run a programmatic DOCX preflight for unresolved placeholders; tracked changes, comments, hidden text, and metadata; broken fields, bookmarks, cross-references, hyperlinks, or numbering; style/template deviations; rasterized or unnumbered equations; native-equation integrity; borderless two-cell display-equation layout and sequential `Eq. (n)` numbering; exact supplementary naming; cross-reference grammar and run-level bold boundaries; exact three-line data-table borders and 11 pt Times New Roman table text; paragraph pagination properties that create left-margin black squares; table overflow; image aspect ratio and effective resolution; and missing fonts.
8. Compare style names and key properties against the retained template, then render the final DOCX to page images, inspect every page at 100%, fix defects, and rerender until clean. Manually inspect compound cross-reference run boundaries because automated checks cannot prove every later bare panel token is bold. A file does not pass merely because the font family and point size look similar.

Run `python scripts/validate_docx.py <deliverable.docx>` from the skill directory as part of step 7. The script enforces this retained house template. If an explicit journal template overrides a reported house rule, record that override and audit the substituted journal rule rather than silently ignoring the failure. Fix every remaining structural failure, then complete the render-and-inspect gate; the script does not replace visual page review.

## Final Word Typography and Publication Audit

After the writing audit, update fields and references, save and reopen the actual deliverables. Repeat after later changes. A clean script result covers only structural checks.

1. **Expand every defect.** Identify its cause in the template, source or local edit. Inventory all comparable objects in every supplied document, including unreported pages. For one affected paragraph after a figure, examine both sides of every figure, table and equation. For one symbol, check every occurrence against its definition. Fix the source and all confirmed instances within scope. Keep correct material intact. Report out-of-scope findings. Repeat the same search and compare with the approved baseline.
2. **Typography.** Resolve theme, inherited style, character style and direct formatting. Use Times New Roman for all prose, heading levels, automatic fields, numbers, quotes, captions, notes, references, headers and footers. Clear conflicting theme bindings. Allow a necessary math font only inside native equations. Compare paragraph role, size, weight, spacing, alignment and indentation with the approved template. Check punctuation, paired English quotes, accidental full-width characters and mixed-font runs in context.
3. **Review copies.** Set Word's Line Number character style explicitly to Times New Roman. Check all review sections, suppression flags and actual margins after breaks. Number continuously by one from 1 (OOXML start 0). Check centered page numbers. Use the validator's --no-line-numbers option only for a separate letter or explicitly unnumbered deliverable. Do not disable checking for the main text because another file is exempt.
4. **References and captions.** Follow every citation to its target after refresh. Include mixed labels, existing Supplementary Note references and subsection numbers. Bold labels and identifiers only, keeping surrounding punctuation and conjunctions regular. Inspect all main and SI captions using the independent reading test. Explain findings in the paragraph citing the relevant panel.
5. **Equations.** Inventory symbols, roles, definitions, units and occurrences. Distinguish variables from acronyms. Inspect professional editable Word structure, scope of roots and fractions, limits, scripts, operators and digits against the underlying calculation. Check appearance in Word and PDF.
6. **Release check.** Run scripts/validate_docx.py on each file, then inspect every rendered page at full size, including page transitions, clipping, overlaps, glyph fallback, line sequences and links. Log file version, counts inspected, fixes, exceptions, fresh scan and outstanding checks privately. Reopen affected checks after fixes. Never certify uninspected material.
