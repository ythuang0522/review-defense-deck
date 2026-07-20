# Review-pack output contract

All reports are Markdown. Use exact slide numbers. Keep recommendations concrete enough that the presenter can revise the deck without guessing. `00_deck_map.md` must include visual-evidence provenance (input format, source PDF or renderer, and any fallback caveat), `Text-claim evidence:` (the `main_title_bands/manifest.json` path and verified main-slide count), the slide map, boundary decision, concept-lineage ledger, empirical-evidence-traceability ledger when applicable, and a five-entry Review execution record required by `SKILL.md`. Each record row must identify the lens, owned output, execution mode, verifiable agent/task identifier when available, and status; the five lens reports and their coverage lines, not the record, are the completion evidence.

## Lens reports

Begin with the lens name, main-slide range, and supplementary boundary. Group findings by severity, then use this table:

| Severity | Slide(s) | Evidence | Audience impact | Recommended revision |
|---|---:|---|---|---|

End with the required coverage lines from `lens-briefs.md`. A lens may report “No finding” only after checking its full assigned scope.

For a wording finding, the Evidence cell must quote the observed phrase and the report must supply a correction. For a title-rendering finding, the Evidence cell must cite the exact native evidence file (`main_title_bands/slide-NN.png`). For any other text-rendering finding, cite the original-resolution slide render or its native crop. A text-rendering finding without that evidence is not reportable and must not enter either master report.

`02_slide_clarity_visuals.md` must begin its findings with a complete table containing exactly one row for every main slide:

`Slide | Inferred main message | Inferred purpose`

This inventory is required even when a slide has no actionable finding.

## Master reports

Write the English master report as `06_MASTER_review.md` in this order:

1. **Executive verdict** — readiness in 3–5 sentences, grounded in the most consequential presentation issues.
2. **Deck boundaries** — main range, supplementary range, inferred section ranges, and any boundary uncertainty.
3. **Must-fix before defense** — a deduplicated, ordered list of Critical and Major changes.
4. **Structural coverage** — a table for Introduction (terminology, background, relevant prior work or literature, motivation, objective), Methods (orienting overview and appropriate detail), cross-section concept lineage, empirical-evidence traceability when applicable, Results (interpretive setup and findings), optional Discussion, Conclusion, and closing; mark each `Present`, `Weak`, `Missing`, `Misordered`, or `Not applicable` with slide evidence. Use `Not applicable` only when optional Discussion or empirical-evidence traceability does not apply.
5. **Slide-by-slide findings** — one row per affected main slide using the common finding fields.
6. **Transition findings** — affected consecutive pairs and any deck-wide concept-lineage gap, with the broken handoff or inconsistency and the proposed bridge.
7. **Proofreading corrections** — `Slide | Original | Correction | Reason`.
8. **Professional-readiness checklist** — `Ready`, `Needs revision`, or `Not applicable` for IMRaD narrative, objectives, Methods orientation, cross-section concept lineage, empirical-evidence traceability when applicable, Results interpretive setup, visual clarity, continuity, language, readability/accessibility, conclusion, and closing slide.

Do not repeat the same issue in multiple sections; cross-reference its canonical entry. Do not include findings from the supplementary divider or later slides. Do not assign an overall numerical score. Before writing either master report, remove every text-rendering claim that lacks its required native evidence rather than turning it into a generic export or alignment recommendation.

Write `07_MASTER_review_zh-TW.md` as a complete Traditional-Chinese counterpart to `06_MASTER_review.md`. It must retain the same eight sections, finding IDs, slide references, severity, evidence, and recommendations. Translate quoted source-slide text only when a translation is helpful; retain the original wording alongside it when the correction depends on the exact English text. Do not add, remove, or re-prioritize findings in one language only.
