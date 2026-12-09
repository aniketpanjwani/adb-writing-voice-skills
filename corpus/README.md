# Sílvia Garcia-Mandicó: public writing corpus

Source material for a writing-voice skill. Collected 2026-12-08 from public sources only.

**Who:** Economist, Economic Research and Development Impact Department, Asian Development Bank
(since Dec 2023). Previously at the OECD's Directorate for Employment, Labour and Social Affairs
(2019–2024) and the World Bank's DIME group. PhD in Economics, Erasmus University Rotterdam and
Tinbergen Institute (2019). BSc from Universitat Pompeu Fabra. She works on labour markets,
social protection, ageing, disability and digital skills. Native Catalan/Spanish speaker who
writes in English.

## Layout

```
corpus/
  README.md          this file
  sources.csv        one row per item: metadata, register, authorship, voice weight
  build_corpus.py    rebuilds text/ from raw/ (python3 -I build_corpus.py .)
  raw/<id>/          originals as fetched: source.pdf, page.md (scraped), tweets.json
  text/<register>/   cleaned text, one file per item, with YAML frontmatter
```

## What's here, by register

| Register | Items | Words | Authorship | What it's good for |
|---|---|---|---|---|
| `social` | 2 LinkedIn posts, X timeline (1 original tweet) | ~500 | **solo** | Her own first-person informal voice. This is the cleanest evidence we have, but there's very little of it |
| `bio` | personal-site bio | ~100 | **solo** | How she describes herself (first person, plain, factual) |
| `blog` | 3 ADB blogs, 2 VoxEU columns, 1 East Asia Forum op-ed, 1 Nada es Gratis post (Spanish) | ~10k | co-authored (first author on the ADB digital-skills blog) | Public-facing policy writing for a general or policy audience. Probably the best register evidence overall |
| `institutional-report` | 3 OECD executive summaries, 1 OECD methods report | ~36k | institutional (first-named drafter on *Mainstreaming* 2022) | The OECD house style she wrote inside. Treat it as a register to match, not as her personal voice |
| `academic` | 9 working papers and preprints | ~115k | first author on 3 (Ghana, DI stringency, couples), co-author on 6 | Academic economics prose: intros, framing of contributions, hedging |

Every item's `weight` (high, medium or low) in `sources.csv` is a first guess at how much it
should shape the voice: solo > first-author > co-author > institutional. **Most of the corpus is
co-authored.** Gabriele Ciminelli is on 8 items, so anything that shows up only in the
Ciminelli pieces may be his habit, not hers.

## Held-out Sample

`text/blog/eaf-digital-skills-2026.md` (East Asia Forum, Nov 2026) is withheld from skill-building
and used only to judge drafts (see `prompts.md`, step 4).

## Gaps (registers we have no evidence for)

- **Email**, internal memos, ADB back-to-office reports, peer-review comments: nothing public.
- **Slides, talk scripts**: she has presented at ADB events (e.g., Mongolia school-to-work, Bhutan youth
  entrepreneurship), but no decks were found.
- **PhD thesis** *Social Insurance, Labor Supply and Intra-Household Spillovers* (EUR, 2019;
  hdl.handle.net/1765/120025). Its introduction, summary and acknowledgements would be solo-written,
  but no public PDF was found. It's worth asking her for it.
- **More LinkedIn posts.** Only 2 were reachable without logging in, and there are probably more.
- **Catalan**: none. Spanish: 1 co-authored blog post.
- Paywalled journal versions (J. Public Economics, Labour Economics, Health Economics, J. Public
  Health) are represented by their open working-paper or preprint versions instead.
- Left out: NBER w25367 (download blocked), OECD *Public employment services in the frontline*
  (page removed), OECD Slovenia report, ADPR 2024 *Aging Well in Asia* (large multi-team report).

## Usage note

These are copyrighted texts gathered for private analysis of writing style. Don't redistribute
`raw/` or `text/`. A skill built from this corpus should quote only short, labelled excerpts
(see `GLOSSARY.md`: *Labeled excerpt*) and should never reproduce passages.
