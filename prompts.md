# Live build: a skill that writes in your voice

Open a new Code session in this folder (`~/adb-live/session2/writing-voice`).

## 1. Build prompt (paste after typing /skill-creator)

Make a skill called writing-voice that writes in my voice. Learn the voice from
the four articles in samples/. Capture how I open and close a piece, how long my
sentences and paragraphs are, words and phrases I use and avoid, and how I explain
technical ideas to economists. Put a few short excerpts in a references file
instead of copying whole articles. Save it in this project, under
.claude/skills/writing-voice, not in my global skills. Keep it short.

## 2. Test prompt (run twice, same wording)

Write a 150-word newsletter intro arguing that economists should turn tasks they
repeat into skills.

- Plain: a new chat in the Claude app (not a Code session in this folder).
- With the skill: a new Code session in this folder. Type /writing-voice, then the prompt.

Paste both drafts into Pangram and compare the scores.

If the plain draft already sounds like you, check whether your global
aniket-writing-voice skill triggered; the plain run should be outside Code.

---

# Live build 2: a skill that writes in Sílvia Garcia-Mandicó's voice

Source material: `corpus/` (see `corpus/README.md`, `corpus/sources.csv`). Vocabulary: `GLOSSARY.md`.

## 3. Build prompt (paste after typing /skill-creator)

Make a project skill called silvia-voice that writes in the voice of Sílvia
Garcia-Mandicó, an economist at the Asian Development Bank. Save it under
.claude/skills/silvia-voice, not in my global skills. Learn the voice from
corpus/text/ (metadata in corpus/sources.csv), and use the terms in GLOSSARY.md.

Structure: one skill with a register router, not one skill per register.
- SKILL.md holds the Voice rules that hold in every Register, a short routing
  table, and the Humanizer pass. Keep it short.
- One reference file per Register: linkedin, blog, academic, policy-report, email.
  Each file opens with its Evidence level, then its Register conventions, its
  Voice overrides, and 2-4 Labeled excerpts.
  - linkedin, blog, academic, policy-report: observed (linkedin is thin, 2 posts).
  - email: inferred from her LinkedIn and bio prose plus the professional norms of
    a multilateral development bank. Drafts in it open with a one-line note that
    the Register is inferred; the file asks for 3-5 real emails to make it observed.

Evidence rules:
- A habit becomes a Voice rule only if it appears in her solo text (LinkedIn posts,
  bio, original tweet) or recurs across at least two Co-author sets. Gabriele
  Ciminelli co-wrote 8 Samples; habits seen only there don't count.
- OECD report text shapes the policy-report Register conventions, never Voice rules.
- Do not read corpus/text/blog/eaf-digital-skills-2026.md. It is the Held-out Sample.
- Quote only short Labeled excerpts; never copy passages.

Routing: pick the Register from the request ("post"/"announce" -> linkedin;
"op-ed"/"blog"/"column" -> blog; "abstract"/"intro"/"paper" -> academic;
"brief"/"policy summary" -> policy-report; "email"/"reply" -> email). State the
chosen Register in one line above the draft. Ask one question only when two
Registers are equally plausible.

Language: English only. If asked for Spanish or Catalan, say v1 writes English.

Humanizer pass: after drafting, invoke the humanizer skill on the draft. Give it
one Labeled excerpt from the same Register as its voice calibration sample, and
that Register's Voice overrides as patterns it must keep (for example: emojis and
question lists on LinkedIn; italic lead-ins in policy recommendations; hedging and
passive voice in academic prose). Where humanizer and the voice conflict, the voice
wins. If humanizer is not installed, return the draft and say the pass was skipped.

Never invent first-person experience, numbers, dates, quotes or attributions:
leave a [TK: ...] Placeholder instead.

## 4. Holdout test (run three times, same wording)

Write an 800-word East Asia Forum op-ed on the findings of the ADB working paper
"Skills That Pay: Digital Skills Demand and Wage Premia in Asia and the Pacific".

- Plain: a new chat in the Claude app.
- Voice only: /silvia-voice, but tell it to skip the Humanizer pass.
- Voice + humanizer: /silvia-voice as built.

Compare all three against corpus/text/blog/eaf-digital-skills-2026.md (what she
actually published), and run each through Pangram.
