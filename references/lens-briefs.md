# Parallel lens briefs

Use one brief per fresh reviewer or isolated sequential pass. Each pass must inspect every main-deck slide and relevant adjacent pair while remaining within its lens, and write only its assigned file. Do not read another lens report until all five reports exist.

Every finding must use:

`Severity | Slide(s) | Evidence | Audience impact | Recommended revision`

If a required element is absent, cite the section boundary or neighboring slides that expose the omission. Do not invent a slide number.

## Text-evidence contract

Make every text-related observation fit one of these evidence shapes before placing it in a report:

| Claim type | Evidence shape |
|---|---|
| Wording or proofreading | Quote the exact visible phrase, state the correction, and inspect the rendered slide at original detail. |
| Title rendering or title visibility | Cite `main_title_bands/slide-NN.png`, inspect that native-pixel band at original detail, and state the visible defect. |
| Label, legend, axis, or body-text rendering | Inspect `main_slides/slide-NN.*` at original detail and preserve a native crop if the full slide is not enough to resolve the text. |

Use a title band, not a scaled whole-slide preview, to decide whether a title is missing, clipped, garbled, or mispositioned. When the native evidence is unclear, do not report a defect. Keep wording criticism separate from rendering criticism: a phrase can be stylistically weak while being visibly rendered correctly.

## 1. Structure and narrative

Audit the required IMRaD sequence and content. Explicitly test: terminology/background/relevant prior work or literature/motivation/objective in the Introduction; an orienting Methods overview before details (a process flow, argument structure, analytic framework, or plan as appropriate); and, when the deck visibly presents empirical material, the origin/context, unit of analysis, identities, counts, and allocation it states—or that its visible comparisons require—for each collection, group, or partition before Results. Require comparison context, metrics, or quantitative setup only when a displayed result uses them. Mark empirical-evidence traceability `Not applicable` when no such material or partition is presented; do not expect a particular split, metadata field, quantitative metric, comparison, or research design. Also test optional Discussion and a Conclusion that answers the objective. Identify logic gaps and missing bridges. Write `01_structure_narrative.md`.

## 2. Slide clarity and visuals

For each slide, state its inferred main message and purpose, then report only actionable failures. Test whether each example and visual matches that message and is interpretable without narration. Include misleading emphasis, unclear figures, poor hierarchy, density, legibility, and disconnected decoration. Write `02_slide_clarity_visuals.md`.

## 3. Transitions and consistency

Audit all consecutive main-slide pairs. Focus on pairs that continue the same concept or method component and on section boundaries. Also audit deck-wide concept lineage from a named item through later labels and conclusion. Test logical handoff plus terminology, symbol, color, layout, orientation, and detail-level consistency. When a later broader term or generic shorthand may name an earlier item but no visible relation is stated, report it. Write `03_transitions_consistency.md`.

## 4. Language and proofreading

Proofread only visible main-deck text. Quote each error, provide a corrected form, and distinguish definite errors from optional style improvements. Use the Text-evidence contract before describing title or label visibility. Check titles, labels, legends, axes, citations, terminology consistency, and cross-section concept lineage. When a specific term and later generic shorthand may name the same item, require a visible bridge rather than assuming equivalence. Write `04_language_proofreading.md`.

## 5. Professional quality

Assess oral-delivery suitability: opening identification, navigation, pacing, redundancy, readable typography and contrast, alignment/spacing, source visibility, accessibility, conclusion strength, and closing/Q&A readiness. Do not expand into methodological or literature critique. Write `05_professional_quality.md`.

End each report with `Coverage checked:` followed by the main slide range and `Supplementary excluded:` followed by the excluded range or `none detected`.
