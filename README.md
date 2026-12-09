# Writing-voice live build (ADB Session 2)

Two writing-voice skills built live with Claude Code, plus the material behind them.

- `samples/`: four published AI Economist articles by Aniket, as plain markdown:
  Claude Code with Stata; the Scott Cunningham interview; "Can AI help you
  understand economics faster?"; "Does Codex /goal mode matter for economists?".
- `corpus/`: an index of Sílvia Garcia-Mandicó's public writing (`corpus/sources.csv`,
  `corpus/README.md`). The full texts are not in this repo because they are copyrighted;
  `corpus/build_corpus.py` rebuilds `corpus/text/` once the sources are downloaded into `corpus/raw/`.
- `.claude/skills/silvia-voice/`: a single skill that routes each request to one of five
  registers (linkedin, blog, academic, policy-report, email) and finishes with a
  `/humanizer` pass. It shows skill composition: split skills by job, not by register.
- `GLOSSARY.md`: the shared vocabulary for both voice skills (Subject, Sample, Register,
  Evidence level, Voice override, …).
- `prompts.md`: the skill-creator build prompts and the test prompts for both skills.

skill-creator writes Aniket's skill to `.claude/skills/writing-voice/` here.
