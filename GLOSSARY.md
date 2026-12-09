# Project glossary

## Relationships

- **Subject -> Sample:** a Subject has many Samples; each Sample belongs to exactly one Subject.
- **Subject -> Held-out Sample:** a voice skill may hold out Samples from its Subject; a Held-out Sample never supplies Voice evidence or Labeled excerpts.
- **Sample -> Register:** each Sample is written in exactly one Register.
- **Sample -> Voice evidence:** each Sample contains Voice evidence and may also contain Excluded text.
- **Voice evidence -> Voice rule:** Voice rules are distilled from Voice evidence across Samples, never from Excluded text.
- **Voice evidence -> Labeled excerpt:** every Labeled excerpt is a short quotation of Voice evidence.
- **Register -> Evidence level:** each Register a voice skill supports has exactly one Evidence level for its Subject.
- **Register -> Register convention:** a Register may carry Register conventions; they shape how a draft in that Register is laid out and phrased, while Voice rules shape how it sounds like the Subject.
- **Register -> Voice override:** a Register may carry zero or more Voice overrides, which bind the Humanizer pass for drafts in that Register.

## Subject

The person whose writing voice a voice skill captures; each voice skill has exactly one Subject.

*Avoid:* author (ambiguous with co-authors of a Sample), persona

## Sample

A published text by the Subject that a voice skill learns from; it is source material, not something the skill reproduces.

*Avoid:* example (when meaning a whole text), corpus item

## Held-out Sample

A Sample deliberately withheld from the material a voice skill learns from, so that a draft on the same brief can be judged against what the Subject actually wrote.

*Avoid:* test set, validation sample

## Register

A kind of writing occasion with its own conventions (for example a LinkedIn post, a policy blog, an academic paper, an email) that the Subject's voice adapts to while staying recognisably theirs.

*Avoid:* genre, format, mode, channel

## Evidence level

Whether a Register's guidance is *observed* (distilled from the Subject's Voice evidence in that Register) or *inferred* (extrapolated from other Registers because no Samples exist in it).

*Avoid:* confidence (when meaning this two-way distinction)

## Voice evidence

Prose in a Sample attributable to the Subject, and the only text that may shape Voice rules: text the Subject wrote alone, or habits that recur across Samples from at least two different Co-author sets.

*Avoid:* writing sample (ambiguous with Sample)

A habit seen only in Samples shared with a single Co-author set is not Voice evidence, because it may belong to the co-author.

## Co-author set

The group of people who jointly wrote a Sample with the Subject; Samples written alone form their own set.

*Avoid:* team, collaborators

## Register convention

A norm of a Register that holds whoever writes in it, such as an institution's house style, learned from institutional Samples and used to shape Register guidance but never Voice rules.

*Avoid:* house voice (when meaning the Subject's voice)

## Excluded text

Text inside a Sample that does not count as Voice evidence: image captions and alt text, quoted posts and documentation, Fixed copy, and passages suspected of being AI-written.

## Fixed copy

Standing text, such as a sponsor block or a standard disclaimer, that the skill inserts verbatim only on request and never imitates or rewrites.

*Avoid:* sponsor section (when meaning the reusable text)

## Voice rule

A stated habit of the Subject's writing (how they open and close, rhythm, word choice, how they explain technical ideas to their audience) that the skill follows when drafting or rewriting.

## Placeholder

A bracketed `[TK: …]` marker the skill leaves wherever a draft needs a first-person experience, number, date, quote, or attributed claim it was not given, instead of inventing one.

*Avoid:* stub, filler

## Labeled excerpt

A short quotation of Voice evidence tagged with the Voice rule it demonstrates, used to show a habit rather than to supply reusable sentences.

*Avoid:* few-shot example, snippet

## Humanizer pass

The final editing step in which a separate de-slop skill strips AI-writing patterns from a voice skill's draft, calibrated with a Labeled excerpt and bound by the Register's Voice overrides.

*Avoid:* polish, cleanup pass

## Voice override

A pattern the humanizer would normally remove that the Subject's voice deliberately keeps in a given Register; where the two conflict, the voice wins.

*Avoid:* exception, whitelist
