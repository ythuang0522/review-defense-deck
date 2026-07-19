# Oral-defense presentation rubric

Apply this rubric only to the main deck. Judge what the slides communicate to an oral-defense audience; do not substitute a scientific peer review.

## Structure and narrative

The expected sequence is Introduction → Methods → Results → optional Discussion → Conclusion/closing.

### Introduction

Check that the deck introduces, before relying on them:

- essential terminology and acronyms;
- enough background to understand the problem;
- related work or existing approaches;
- the unresolved gap and motivation;
- a clearly identifiable research objective, question, or problem statement on its own slide.

Flag a missing element, an element introduced after it is needed, or a transition that does not explain why the next topic follows.

### Methods

Methods must begin with an overview slide that shows the complete method or workflow before component-level detail. Subsequent slides should follow that overview's order and reuse its names and visual grammar. Check that each component's role, input, output, and connection to adjacent components are understandable at presentation level.

Trace every model, classifier, filter, and method name from Methods through Results and Conclusion. If later shorthand or a broader term (for example, `ML`, `DL`, `+ML`, or “the model”) could refer to the named method (for example, `CNN`) but the deck does not visibly connect them, flag the missing relationship. Do not flag a hierarchy merely because the labels differ; flag the lack of an explicit bridge that lets the audience identify which trained component is applied later.

### Results

Datasets and experimental setup must appear before the first substantive result. The audience should know what was evaluated, the comparison context, and the displayed metric before interpreting the result. The deck must visibly state the source/origin and identities of the datasets or cohorts, define what one stated dataset represents, and reconcile each stated train/validation/test count with the named samples, cell lines, cohorts, or conditions. Flag an absent source, unexplained count, or unexplained allocation as missing experimental-setting context; do not infer or audit its scientific validity. Discussion is optional. The conclusion should return to the stated objective and summarize the supported takeaways.

## Slide message and visuals

For every main slide, infer one intended message and one purpose. Flag slides where either is unclear, where multiple messages compete, or where the title does not express the takeaway.

Check whether examples, diagrams, images, charts, tables, annotations, and emphasis directly support that message. Flag decorative or disconnected visuals, unlabeled encodings, unreadable detail, misleading emphasis, missing comparison context, excessive text, and examples that introduce new complexity instead of clarifying the point.

## Adjacent-slide continuity

Review every consecutive pair. When two slides explain the same concept, method component, example, or result family, check:

- logical handoff and explicit relationship;
- consistent terminology, symbols, colors, layout grammar, and level of detail;
- stable orientation and visual encoding;
- no unexplained jump, duplication, contradiction, or reversal.

Also inspect section boundaries: the last slide of one section should create the question answered by the first slide of the next.

## Language and typography

Check visible titles, labels, legends, axes, captions, citations, and body text for spelling, grammar, punctuation, capitalization, number/unit formatting, inconsistent terminology, unexplained abbreviation, and typographical artifacts. Quote the exact text and give a corrected form. Do not proofread excluded supplementary slides.

## Professional oral-defense quality

Check title-slide identification, navigation or roadmap where helpful, readable type and contrast, consistent alignment and spacing, defensible visual hierarchy, pacing and density, visible source attribution, redundant slides, conclusion quality, and a suitable closing/Q&A slide. Accessibility includes legible labels and not relying on color alone.

## Severity

- **Critical:** prevents the audience from understanding the central objective, method, evidence, or conclusion; or visibly contradicts the deck's main message.
- **Major:** materially disrupts comprehension, sequence, or credibility and should be fixed before the defense.
- **Minor:** local wording, typography, alignment, or polish issue that does not break the argument.

Do not inflate severity based on hypothetical scientific consequences outside the visible presentation.
