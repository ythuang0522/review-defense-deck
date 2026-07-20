---
name: review-defense-deck
description: Use when asked to critique, audit, proofread, or assess the presentation quality, structure, narrative flow, slide-to-slide logic, visuals, examples, consistency, readability, or language of a thesis or dissertation oral-defense deck in PPTX or PDF form.
---

# Review an Oral-Defense Deck

Produce an evidence-backed review of the main presentation. Treat rendered slides as the source of truth for what the audience sees. Do not review supplementary or backup slides. Deliver the master review in English and Traditional Chinese.

## Required supporting skills

- For PPTX input, **REQUIRED SUB-SKILL:** use `pptx` to extract the deck and obtain rendered slide images; XML/text extraction alone is never a substitute for a visual render.
- For PDF input, **REQUIRED SUB-SKILL:** use `pdf` to extract and render the deck.

## 1. Prepare one shared evidence set

Create `review_outputs/<deck-stem>/` beside the input deck. If that directory already exists, create `review_outputs/<deck-stem>-<input-extension>/`; never overwrite or reuse another run. Render every slide to a numbered source image and extract its visible text.

For PPTX input, use this visual-evidence precedence:

1. Prefer a PDF supplied by the user and exported from desktop Microsoft PowerPoint; render that PDF to the numbered source images.
2. If a PowerPoint-native export is available locally, use it and record it as the render source.
3. If only LibreOffice or another non-native converter is available, stop and request a PowerPoint-exported PDF. Use that converter only when the user explicitly authorizes a marked fallback; record the converter and version, and do not treat a suspected conversion artifact as a deck finding.
4. If no visual render can be obtained, fail loudly and request a PDF. Never continue with a text-only review.

Rendered images are authoritative for all visible content, including text embedded in figures, SmartArt, embedded charts, and other graphical objects. Use extracted PPTX text only as a supplementary index; verify quoted wording and every visual finding against the rendered image. Inspect figure labels at a resolution sufficient to judge their readability.

Treat a scaled gallery or chat preview as navigation only, never as evidence that text is absent, clipped, garbled, or misplaced. Those previews can omit detail that is present in the native render. Classify text observations before reporting them:

| Observation | Required evidence |
|---|---|
| Wording, spelling, or terminology | Exact visible wording, a proposed correction, and an original-resolution render. |
| Missing, clipped, garbled, overlapping, or misplaced title text | The native-pixel title band for that slide, inspected at original detail; compare it with the deck-map title and `main_text.txt` when available. |
| Other text-rendering or readability defect | The original full-slide render, inspected at original detail; make a native crop before reporting it if the text remains hard to resolve. |

If the original-resolution evidence is ambiguous or disagrees with a scaled preview, omit the claim. Never convert an unverified visual impression into an export, alignment, or title-repair recommendation.

Read the complete rendered deck once and write `00_deck_map.md` with one row per slide:

`slide | title | inferred section | purpose/main message | main/supplementary`

At the top of `00_deck_map.md`, record `Visual-evidence provenance:` with the input format, source PDF or renderer, and any fallback caveat.

Identify the first explicit supplementary boundary (`Supplementary`, `Appendix`, `Backup`, `Additional material`, or an equivalent divider). Exclude that divider and all following slides from every review finding. If no divider exists, treat slides through the main conclusion or acknowledgments as main; record any boundary uncertainty in the deck map.

Map the main deck into Introduction, Methods, Results, optional Discussion, Conclusion, and closing slides. Read [references/review-rubric.md](references/review-rubric.md) before mapping.

Before dispatch, append the following visible-evidence ledgers to `00_deck_map.md`:

- **Concept lineage:** each central named concept, procedure, component, acronym, and shorthand that recurs from Methods through Results and Conclusion; record first slide, later labels, and whether their relationship is explicitly stated. Do not assume that terms at different levels of abstraction refer to the same thing; flag only a missing bridge where the deck makes that reference plausible.
- **Empirical-evidence traceability:** only when the deck visibly presents an evidence collection, material set, participant/sample group, corpus, case set, source collection, or partition, record the origin/context, unit of analysis, identities, counts, and allocation that the deck states or that its visible comparisons require. Otherwise record `Not applicable — no organized empirical material or partition presented`; do not turn the absence of a split or a particular metadata type into a finding.

After fixing the boundary, create `main_slides/` containing only the main-deck images and `main_text.txt` containing only main-deck visible text. Generate a fresh native-pixel header evidence set before dispatch:

```bash
python <skill-root>/scripts/prepare_text_evidence.py \
  review_outputs/<deck-stem>/main_slides \
  review_outputs/<deck-stem>/main_title_bands
```

The command creates one top-of-slide PNG per main slide plus `main_title_bands/manifest.json`, which records dimensions and source hashes. Confirm that the manifest slide count equals the main-deck image count, then record `Text-claim evidence:` with this manifest path and count in `00_deck_map.md`. If the command fails, stop and repair the local image tooling; do not dispatch reviewers or substitute a scaled preview. `main_slides/`, `main_text.txt`, and `main_title_bands/` are the review evidence set. Keep full-deck renders and text private to the coordinator.

## 2. Run five isolated lens reviews

Read [references/lens-briefs.md](references/lens-briefs.md). Do not split the deck into slide ranges: every lens needs the whole main deck to judge continuity. Give each lens only:

- the deck name and input format, but not the source-deck path;
- `00_deck_map.md`;
- `main_slides/`, `main_text.txt`, and `main_title_bands/` only;
- the rubric and output-contract paths;
- its assigned lens and output filename.

When the environment supports verifiable parallel dispatch, spawn all five reviewers before waiting for any result. Otherwise, run the five lenses as five sequential isolated passes. For each sequential pass, use only the shared evidence set above, write only its assigned file, and do not read any completed lens report until all five files exist. Use `parallel-agent` only for observed parallel dispatch; use `sequential-isolated` otherwise. Never claim that sequential passes were parallel or separate agents.

Assign exclusive ownership of these files:

1. `01_structure_narrative.md`
2. `02_slide_clarity_visuals.md`
3. `03_transitions_consistency.md`
4. `04_language_proofreading.md`
5. `05_professional_quality.md`

Require exact slide numbers and visible evidence. A reviewer must label a text concern as either a wording correction or a rendering/readability defect and use the corresponding evidence form above. For title-rendering claims, require the specific `main_title_bands/slide-NN.png` at original detail; a scaled full-slide preview is not acceptable evidence. Reviewers or sequential passes must not inspect supplementary slides, perform web research, audit scientific validity, edit the deck, or read another lens report. Empirical-evidence traceability is in scope only when the deck visibly presents such material; assess what the slides communicate, not the scientific validity of an unstated source.

After all five reports exist, append a `Review execution record` to `00_deck_map.md`, with one row per lens: `lens | owned output | execution mode | agent/task identifier when verifiable | status`. Require five distinct lens-specific reports with their required coverage lines; this is the completion evidence. Treat the execution record as transparent provenance, not proof of concurrency or reviewer independence.

## 3. Synthesize and verify

After all five files exist, read them and the source slides yourself. Write `06_MASTER_review.md` and its complete Traditional-Chinese counterpart `07_MASTER_review_zh-TW.md` using [references/output-contract.md](references/output-contract.md). Translate the verified English master report; preserve its slide numbers, severity, finding IDs, evidence, and recommendations. Do not introduce new findings in only one language.

- Verify every cited slide and quoted wording against the rendered slide or extracted text. Remove a text-rendering claim unless its recorded native evidence meets the text-evidence table above; do not repair its wording or retain its audience-impact/recommendation template.
- Merge duplicates while preserving the clearest evidence and recommendation.
- Reconcile disagreements explicitly; do not decide by vote.
- Keep presentation contradictions in scope when a visible number, label, example, or figure conflicts with the stated message.
- Keep deeper claims about methodology, novelty, statistics, or literature out of scope unless the user separately requests a scientific audit.
- Confirm that no finding cites the supplementary divider or any later slide.

Finish only when all eight Markdown artifacts exist and both master reports contain the supplementary boundary, prioritized fixes, slide-level findings, transition findings, proofreading corrections, and the readiness checklist.
