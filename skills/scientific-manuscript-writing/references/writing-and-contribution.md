# Writing, contribution, and defensive-language review

## Contribution before prose

Start with evidence that the problem exists. For applied work, name the documented mismatch, affected groups, the choice they face and the consequence of current practice. Separate plausible causes from tested mechanisms. Verify the gap against what prior studies already resolve. If the pattern emerged during exploration, describe it honestly. Never retrofit social stakes or present an exploratory question as prespecified.

Ask who could decide differently, between which options, and what evidence changes that choice. Distinguish a potential use from a measured benefit. For discovery research, specify what was overlooked, what prior explanation or expectation changes, and which observation warrants that change. A consequential phenomenon or mechanism can stand on its own.

Read just the title, abstract and opening sentence of each Results section. They should convey the question, finding and advance in ordinary English. Lead with the inference, then its decisive comparison and uncertainty. Keep essential design conditions beside the claim. Move implementation detail to Methods or SI. Give experiments short descriptive names such as “the delayed recall test”. When numbering matters, write “Experiment 1” in full. Avoid E1, E2 and similar internal shorthand throughout prose, figures, legends, tables, SI and responses. Check context before editing established scientific symbols.

Before drafting, write five short statements supported by the actual evidence:

1. **Problem:** What consequential scientific or practical problem does the study address?
2. **Gap:** What decision, relationship, or mechanism could prior work not resolve?
3. **Finding:** What changed, differed, or became identifiable in this study?
4. **Advance:** What new understanding follows beyond the reported numbers?
5. **Use:** Who can act differently because of this advance, and under what conditions?

Do not call scale, technical complexity, simulation volume, or a new metric a contribution by itself. The contribution is the new scientific understanding enabled by those elements.

Create a contribution matrix before substantial rewriting:

| Contribution claim | Direct evidence | Figure panels | Boundary | Where emphasized |
|---|---|---|---|---|
| [One sentence] | [Analysis/result] | [Fig. X(a-c)] | [Condition that changes meaning] | Title / Abstract / Introduction / Results / Discussion / Cover letter |

Also create a novelty-delta table for the closest precedent in every relevant field: what that work already established; what relationship, decision, or mechanism remained unresolved; what this study newly reveals; and which evidence supports that delta. A combination of known methods, larger scale, or first use in a domain is not automatically a conceptual advance.

If a claim lacks direct evidence, narrow the claim or perform the necessary analysis. Do not repair an evidence gap with more confident wording.

### Keep the scientific contribution stable

Record a short private account of the stakes, precise gap, original contribution, approach, principal result, change in understanding and possible use. Locate the direct evidence for each substantive claim. Distinguish what the authors created from how they created it, what they measured and what they infer. A method paper can lead with a new capability. A proposed mechanism needs evidence beyond predictive success.

Ask what an informed reader could have said before seeing these results. If the headline survives without this study, identify the new estimate, discriminating comparison, boundary, resolved disagreement or demonstrated capability. A rigorous replication can change confidence. State what it establishes. Classify additional support, robustness checks, corrections and implementation improvements accurately. Do not manufacture novelty.

Test the strongest alternative explanation and the most relevant baseline. If another approach wins on an important outcome, report the trade-off and justify the choice against the intended use. Compare the revised account with the original after substantive edits. Change the central claim only for a documented reason grounded in evidence, corrected interpretation or scope. Reassess criticism independently. Preserve sound passages during local edits.

## Test the argument in both directions

Use the existing evidence ledger privately. For excerpts, apply only the relevant checks and mark missing context as unknown. Do not add a checklist to the manuscript.

- **Before drafting.** For each central question, identify the strongest relevant prior result, the condition under which it leaves a consequential uncertainty, the comparison that can resolve it, the observed answer and the change in understanding. Trace back from the headline to its exact support. Narrow an unanswered promise or flag missing evidence. If the design estimates an association, remove promises to explain its cause.
- **Literature and Methods.** Group studies by what their designs can distinguish. Attach references to the exact proposition each supports. For each decisive method choice, ask what information an alternative would lose. Walk one observation from its inclusion rule through transformations to a reported value. Flag any step another researcher would have to guess. Keep assumptions and equations needed to interpret the result in the main text. Route lengthy derivations to a cited appendix or SI when permitted.
- **Results and Discussion.** Draft the findings without figure numbers, then restore each supporting callout. In Discussion select comparisons that could alter the inference. Align populations, baselines, denominators, units and time windows before explaining disagreement. Describe a possible explanation as a hypothesis unless it was tested. With combined sections, keep observation and interpretation distinguishable.
- **After drafting.** Finalize the title against the strongest supported answer. Read it as a search result and check that a reader can identify the subject and scope. Read the abstract alone for the question, decisive design, result and implication. Give the conclusion one central inference with the boundary that matters most. Never introduce new evidence there. Apply journal-specific title and highlight limits only after verification.
- **Revision.** Separate the editor’s overall concern from individual requests. For each substantive reply, connect the concern to a concrete change, evidence and a verified location in the final file. For a declined request, explain the scientific reason and any clarification made. Check whether the same issue recurs elsewhere.

**Diagnostic example.** A shorter average transit time cannot establish more reliable arrival. If only means are available, report the change in mean time and narrow the title and question. If repeated trips are available, define a lateness threshold or a distributional measure and compare like trips before claiming a reliability improvement.

## Keep one story across the manuscript

- **Title:** Name the research object and the most transferable finding. Lead with the method only when the method is the principal scientific advance.
- **Abstract:** Use a funnel: broad importance -> established knowledge -> specific gap -> study question and design -> principal finding -> supporting findings -> integrated contribution. Each sentence should narrow or advance the preceding one. Do not compress every result into a list.
- **Introduction:** Use a paragraph-level funnel: practical motivation and the decision at stake; the scientific challenge; established knowledge and the precise gap; study design, contribution, and principal questions; then a brief preview of what the findings change. Explain early why the assessment problem matters to relevant researchers, practitioners, or decision-makers. Support the gap with the closest verified literature and synthesize rather than catalogue prior work. The sequence is functional, not a mandatory paragraph count.
- **Results:** Use finding-led subheadings. Start each section with the question or result, then show panel-level evidence and its meaning.
- **Discussion:** Keep it distinct from Results. For each major insight, move through synthesis -> relation or tension with cited literature -> evidence-supported explanation -> plausible alternative tested by available evidence -> transfer boundary -> implication. Omit a step when it is not scientifically relevant; never fill it with speculation. Do not repeat Results as a list.
- **Cover letter:** Explain the problem, contradiction or decision consequence, the principal findings, why the target journal's broad readers should care, and what is distinct from prior work.

The manuscript is not an academic project report, progress report, software test report, or lab notebook. Organize it as problem -> discovery -> evidence -> scientific meaning -> societal or practical value when the evidence justifies that value; fundamental work may end with scientific significance. Do not narrate the chronological work process, debugging, discarded-trial history, or parameter-search diary. Preserve the final stopping and model-selection rules, negative controls, convergence or replication failures, robustness checks, exclusions, and protocol deviations when they affect bias, validity, interpretation, or reproducibility. Keep raw code variables, database column names, file paths, script/notebook/cell identifiers, internal scenario codes, and pipeline status out of narrative prose, figures, and captions. When an SI data dictionary, reproducibility table, code-availability mapping, or internal claim ledger needs an exact identifier, pair it with a human-readable scientific term and keep it out of the scientific storyline.

## Simple English and selective numbers

Prefer concrete subjects and verbs. Introduce a technical term only after the reader understands the scientific problem it helps solve. Replace internal labels, code names, and compressed compounds with established scientific terms. In the line-edit pass, keep one main idea per sentence, unpack noun stacks, define before abbreviating, maintain given-to-new information flow, and make the opening sentence of each paragraph recoverable by a non-specialist.

Use numbers when they establish the magnitude or direction of a principal result, show uncertainty or robustness, define the population or comparison, or distinguish scientifically different cases. Move exhaustive counts, parameter grids, and secondary values to Methods, SI, or tables. A paragraph should not become a sequence of numerals with no hierarchy.

Make every quantitative comparison interpretable. Pair a change with its meaningful baseline; add a percentage or standardized effect when an absolute value alone is scale-dependent. For a mean, proportion, or pooled result, state the population, denominator, weighting, treatment of zeros, exclusions, and missing values. Do not call an all-case mean a typical positive-case value. Match significant digits to measurement or model precision, and reserve words such as “identical”, “unchanged”, and “no difference” for cases supported at the stated precision or by an appropriate test.

Define a central construct at first use and distinguish it from nearby concepts. If the construct is estimated, inferred, proxied, or model-derived, say so consistently instead of presenting it as directly observed.

Classify every central claim as descriptive, associational, predictive, attributive, mechanistic, or causal. Audit verbs against the study design and evidence level. Do not turn temporal order, model attribution, prediction, or association into causation through wording.

### Edit for reasoning and plain English

Read adjacent sentences aloud in sequence. Identify the question left open by each paragraph and how the next answers it. Introduce a method once the reader knows which unresolved problem requires its particular capability. Name the referent of an ambiguous “this”, “it” or “these”. A transition word cannot supply a missing premise. Supply the verified link, reorder the passage or narrow the claim.

Prefer familiar words, concrete subjects and finite verbs. Keep precise technical terms. Check stacked nouns, invented labels, mechanical lists, repeated openings, decorative punctuation and strings of qualifiers. Replace generic claims of importance with the specific relationship, consequence or decision. Treat these as editorial cues, never automatic substitutions. When shortening, cut repetition and secondary detail first. Retain the subject, comparator, direction, uncertainty and conditions needed to understand the finding.

| Illustrative draft | Editorial decision |
|---|---|
| “The implementation of the procedure enables the identification of seasonal differences.” | “The procedure identifies seasonal differences.” |
| “We then compared the two groups.” | In Results, give the observed difference or null result with its uncertainty. If the evidence is unavailable, request verification before asserting a direction. |
| “We did not test every possible condition.” | Cut an irrelevant disclaimer. If coverage matters, specify the tested range and the inference it permits. |
| “The analysis excluded incomplete observations.” | Retain the exclusion, its rationale, affected denominator and implications. |
| “These findings have important implications.” | Name the supported implication or delete the sentence. |

### Write for each reading context

- **Highlights** each convey one advance in accessible language. Temporarily hide numbers and ask what the reader learns. Restore decisive estimates, thresholds and uncertainty. If the estimate itself is new, identify the quantity, population and why its magnitude matters. Avoid bullets devoted only to sample size, workflow or model counts.
- **Abstract** must stand alone after shortening. Recover the stakes, gap, comparison, answer and consequence from the abstract alone. Explain what changed before adding secondary metrics.
- **Results and Conclusion** answer the scientific question. Replace a sequence of tasks with findings supported by comparisons. Retain a null result when it changes the answer. Move operational detail to Methods or SI.
- **Cover letter** gives an editor the stakes, unresolved issue, specific advance, decisive evidence and relevance to readers in the current submission. Avoid claims based on effort or earlier drafts. For a revision, distinguish actual reviewer requests from internal deliberation and verify the reply against the submitted version.

## Defensive Writing Audit

Run a dedicated pass after substantive edits and routine checks of science, data consistency, references, language, and formatting. Read every paragraph of the manuscript, SI, and author responses in context, including captions and notes. Leave quoted reviewer comments intact. For a partial assignment, identify the material reviewed and limit any sign-off to that scope.

### Read without the review history

1. Hide the reviews, earlier drafts and response letter. Read only the title, abstract, headings, figure sequence and first and last sentence of each section. Write down the question each result answers and how it advances the original problem. The abstract and introduction should narrow toward the same unknown. Lead Discussion with what the evidence changes. If the outline reads like a list of objections, rebuild the transitions around scientific questions. Remove obsolete parallel storylines. A one- or two-sentence fragment belongs with the adjacent argument unless it has an independent purpose.
2. Look for implicit defenses even in affirmative prose. A list of eligibility checks before the main finding, a separate reassurance paragraph for every control, or a sensitivity section that only says the method is reliable can reproduce the review history. Ask whether a first submission with the same evidence would use this order and emphasis. Integrate needed rationale at the decision it explains. Put detailed checks in a specifically cited SI location. A validation that changes the answer stays prominent.
3. Replace global claims of robustness or fragility with a discriminating result. Name what varied, what persisted, which outcome changed and the resulting interpretation. For example, given supporting data, “The same material ranked first at both speeds. Its lead narrowed at the higher speed.” Keep different endpoints separate. Never hide reversals or imply independent validation from a sensitivity check.
4. Reconstruct every headline number in plain language. Identify what was counted, the eligible set, matched subset, denominator and how comparisons were pooled or averaged. Replace ambiguous labels such as “average agreement” with the comparison a reader can picture. Trace changed counts back to source versions, filters and exclusions. Verify criteria, thresholds and data releases against primary sources. Distinguish a cited convention from an author choice and disclose unresolved discrepancies.

### Reconcile the response after the cold read

- In the manuscript and SI describe the final data, criteria, rationale and substantive consequences directly. Preserve version identifiers, protocol deviations and changes affecting inference. Reserve revision chronology and old-to-new wording for the reply. For a changed sample, reconcile old and new counts on a common basis, including the effect on results. If the reviewer asks about a discrepancy, answer it directly.
- Split every comment into individual questions. Acknowledge the specific concern, give the scientific answer, decisive comparison or rationale, and identify the resulting change. Avoid boilerplate agreement, a catalogue of edits or an unsupported promise. When disagreeing, explain the evidence courteously. Quote only the necessary current passage, including SI where relevant. Preserve requested quotation styles. Check exact text, section, page and line after final pagination. Update the revision cover letter to reflect the present contribution and material revisions.
- Example: replace “We performed extensive checks to ensure that the findings were reliable” with the actual check and outcome. Explain the criterion in Methods, report the consequence where it changes a claim and link the detailed evidence. Do not invent a supporting test.

### Test the purpose of each paragraph

1. Identify the scientific question or actual reviewer concern the paragraph answers. Read its opening and closing sentences alongside the surrounding paragraphs. Check whether each sentence advances a claim, evidence, interpretation, transition, necessary method, disclosure, or answer.
2. Flag `rather than`, `instead of`, `We did not`, `This study does not`, `It should be noted that`, `These results should not be interpreted as`, `Although the model cannot`, and close variants. Judge each occurrence in context. Keep precise contrasts, negative findings, and disclosures when they change meaning. Never run a blanket replacement.
3. Check for implicit defensiveness even where no phrase matches. Look for a caveat after every finding, repeated scope reminders, catalogues of unperformed work, accounts of discarded alternatives, or assurances aimed at an imagined objection. Replace unsupported reassurance with the relevant design, control, or evidence. If evidence is missing, narrow the claim or flag the gap. Remove stacked hedges while preserving justified uncertainty.
4. Before cutting, ask whether omission would change a reader's judgment of validity, reproducibility, interpretation, or a reviewer's decision. Report formal controls and sensitivity analyses, including adverse, null, and contradictory outcomes. Disclose consequential assumptions, protocol changes, exclusions, selection rules, and failed validations. Explain their effect where it matters. Keep routine debugging and inconsequential trials in the research record.

### Put each statement where it helps the reader

- **Introduction** establishes significance, the unresolved question, the gap, and the contribution.
- **Methods** explains the final design, rationale, assumptions, scope, validation, and consequential deviations. Define the model domain here. Repeat only conditions needed to interpret a specific claim.
- **Results** states findings, patterns, comparisons, magnitude, and uncertainty. Keep a qualifying condition beside the finding if removing it would mislead.
- **Discussion** relates the findings to prior work, plausible mechanisms, scientific contribution, and supported engineering or adaptation implications. Distinguish tested mechanisms from hypotheses. Usually reserve two or three sentences in the final paragraph for study-wide limitations and their consequences.
- **Conclusion**, when separate, answers the original question and identifies the advance and its value. Otherwise give that answer in the Discussion.
- **SI** supplies reproducible detail, validation, and robustness evidence. Keep findings that change the central conclusion visible in the main text.
- **Response to reviewers** answers each actual concern directly and courteously. Give evidence, the change made, and its verified location. If no change or requested analysis was made, say so, explain the scientific reason briefly, and state any effect on the claim. Avoid arguing about motives. Keep the reply consistent with the revised manuscript and SI.

For example, consider a study with data from one site and a separate test period. In Results, “Prediction error fell during the held-out period at the study site” states the finding if the data show a decline. If a reviewer asks whether the model was validated elsewhere, “We did not test the model at another site. The held-out period tests performance over time at the same site” answers the question directly. Both statements preserve the same boundary.

When an adverse finding reveals a trade-off or boundary, explain how it changes the interpretation. If it invalidates a claim, correct the analysis or narrow or withdraw the claim.

Record coverage and exceptions privately. For each flagged passage, note location, purpose, decision (keep, revise, move, or delete), and the evidence or disclosure preserved. Reread revised paragraphs in sequence and verify that comparisons, uncertainty, causal strength, adverse findings, and response locations still agree across files. A justified phrase may remain. An omitted disclosure or an unanswered reviewer concern blocks sign-off.

## Structural defensive writing, evidence weight and narrative balance

Run this audit even when every sentence sounds neutral. Read the main text alone, then compare the full package.

1. Map each headline claim to its decisive comparison. Mark paragraph functions internally as discovery or method advance, direct support, validation or sensitivity, reproducibility detail, or scope. Compare prominence in headings, paragraph openings and endings, figure area and repeated mentions with the consequence for the claim. A validation study may itself be the contribution. No fixed word quotas.
2. Ask what a reader would infer if the evidence disappeared. Keep findings that change direction, magnitude, uncertainty, applicability or the decision beside the affected claim. Give complete supporting checks in SI with a precise pointer. Keep a matched comparator, denominator and material contrary outcomes together. Apply the same rule to favorable and unfavorable results.
3. Trace discrepancies through outcome, population, scale, time window and downstream use. Identify the test showing whether the conclusion changes. Agreement on one outcome cannot establish another. If the link remains unknown, narrow the claim or request the smallest decisive check. Never infer global failure or robustness from an isolated discrepancy.
4. Check for paragraphs ordered by reviewer anxiety, repeated scope reminders, caveat endings and defensive detours. Give each fact a primary home. Repeat only for a distinct reader need. State defining assumptions in Methods and observations in Results. Usually reserve two or three sentences at the end of Discussion for shared limitations. Preserve essential qualifications locally. Exclude troubleshooting history while disclosing consequential changes.
5. For each reviewer question, answer directly, give the relevant comparison and its implication, then point to a verified revision or explain why no change was made. A list of extra work or a bare SI pointer cannot answer a substantive question. Check that the reply and manuscript support the same inference.
6. In the internal report distinguish threats to validity, changes to interpretation, missing documentation and presentation issues. Separate optional suggestions and hypothetical concerns from observed defects. Explain what remains supported and what is unresolved. Recommend extra analysis only for a named decision it could change.

Freeze both independent reports before integration. Resolve differences against the evidence. Block sign-off for a misleading main-only reading, displaced central contribution or unanswered material objection. Recheck the edited passages in all files and repeat both reads after changes to claims or emphasis.

## Final Scientific Writing Audit

Complete the [four editing passes](revision-audit.md) including revision comparison for changed text before closing this audit.

Run a separate editorial pass on the actual delivery text after integrating reviews and completing the Defensive Writing Audit. Cover the title, abstract, headings, body, captions, notes, SI, Highlights, cover letter and author replies wherever supplied. Protect reviewer quotations. For review-only work, propose changes without altering files. A partial edit covers the requested text and accessible context only.

1. **Read without the project history.** Reconstruct the problem, unknown, innovation, finding, evidence and impact. Compare with the verified contribution account. Flag shifts from an observation to a mechanism, a projection to an outcome or an aspiration to a demonstrated benefit.
2. **Decide sentence by sentence.** Ask “What would a reader lose if this disappeared?” and “Would I include it without an imagined reviewer objection?” Keep, rewrite, relocate or delete. Remove unsupported praise, repetition, irrelevant omissions, debugging, file names, internal labels, trial chronology and version commentary. Preserve formal comparisons, reporting obligations, material decisions and adverse evidence. Keep needed identifiers in reproducibility material with readable definitions.
3. **Read across boundaries.** Trace the argument across paragraphs and sections. Repair missing premises, abrupt technical shifts, vague pronouns, translation-like phrasing and repetitive templates. Check every number's purpose, every comparison's baseline and every verb's evidential strength. Read shortened passages again in isolation.
4. **Verify the edited version.** Reconcile claims across the abstract, main text, SI and editorial materials. Check key values, units, qualifiers, source references and response locations against evidence. Compare with the last approved text for lost disclosures or unintended changes. Recheck affected technical, reader and layout reviews after corrections.
5. **Record scope and outcome privately.** Note the version, sections read, location and reason for significant changes, disclosures retained, recheck results and open questions. Report coverage and unresolved issues briefly to the author. Never certify unread material, unperformed reviews or unresolved meaning-changing problems. Keep audit language out of publication files.

## Reference discipline

Use no more than three references at one citation position and per atomic claim. Split compound claims when different sources support different parts. Each source must directly support the adjacent factual, methodological, theoretical, or comparative claim. Maintain an internal claim-level audit with the supporting passage, table, or figure; primary/secondary status; DOI or stable identifier; full-text verification date; and correction, retraction, or version check.

For a full-length high-level research article, aim for at least 45 verified references as a house-style coverage target, unless the target journal, article type, or field convention clearly calls for fewer. The number is never a pass criterion: never add an irrelevant source to reach it, and do not stop when relevant literature remains uncovered. Synthesize literature into an argument; do not turn the Introduction or Discussion into a catalogue of papers.

## Cold-read questions

- Can a broad scientific reader state the background, precise gap, main finding, innovation, contribution, and significance after the Abstract and main figures?
- Does each Results paragraph advance one idea rather than accumulate terms and numbers?
- Does every major claim point to evidence?
- Are contribution statements stronger than method descriptions but no stronger than the evidence?
- Are limitations concentrated and proportionate rather than scattered?
- Would removing this sentence cost the reader evidence, a necessary qualification, a disclosure, a logical transition, or a direct answer? Cut only what serves no purpose.

