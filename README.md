# review-defense-deck

A Codex skill for evidence-backed review of thesis and dissertation oral-defense decks in PDF or PowerPoint format.

The skill renders and maps the main deck, excludes supplementary material, performs five isolated presentation-focused lens reviews, and produces English plus Traditional-Chinese master reports. It uses verified parallel reviewers when available and sequential isolated passes when they are not. It enforces an Introduction → Methods → Results → optional Discussion → Conclusion/closing structure while allowing Methods to be a process, argument, analytic framework, or plan. It covers narrative flow, visual clarity, transitions, language, professional readiness, cross-section concept lineage, and empirical-evidence traceability when the deck presents organized empirical material. For PPTX, a PowerPoint-exported PDF is the preferred visual source; the skill never silently falls back to text-only review or an unmarked non-native conversion. It generates native-pixel title evidence before delegation, so scaled-preview artifacts cannot become title-rendering findings.

## Install

Copy or clone this repository into a Codex skill location, for example:

```bash
cp -R review-defense-deck /path/to/skills/review-defense-deck
```

Then ask Codex to use `review-defense-deck` with a thesis-defense PDF or PPTX file.

## Contents

- `SKILL.md` — workflow and evidence requirements
- `references/review-rubric.md` — presentation-review rubric
- `references/lens-briefs.md` — five independent review lenses
- `references/output-contract.md` — required bilingual report artifacts
- `scripts/prepare_text_evidence.py` — native-pixel title-band and manifest generator
