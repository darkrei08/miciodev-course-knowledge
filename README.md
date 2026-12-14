# miciodev-distill

Knowledge base distilled from the MicioDev YouTube channel. Only
MicioDev content lives here (Laravel 13 + Vue 3 course); Fisco Semplice
content lives in `darkrei08/fiscosemplice-distill`, and the processing
code lives in `darkrei08/media-distillation-toolkit`.

## Verified coverage

- 24/24 Laravel course videos re-transcribed from audio (whisper.cpp
  Vulkan) and revalidated 2026-12-14: 100% speech coverage with
  repo-format estimated segment ends (next-start, capped at 180 s).
  Caveat: estimated ends inflate coverage; low-density windows found
  are slow tutorial speech (0.22-0.80 words/s), not gaps. No repair run.
- Fisco Semplice material was migrated to the dedicated repository
  (branch `feat/remove-fisco-to-dedicated-repo`); Git history preserved.

## Navigation

- `transcripts/INDEX.md` — Laravel transcripts by topic.
- `courses/laravel-13-vue-3/` — course map, lessons, knowledge notes.
- `catalog/sources.json` — canonical source manifest.

## Evidence boundaries

- Transcripts are ASR output, human verification pending.
- Coverage methodology: `media_distill/speech_coverage.py` in the toolkit.
- See `NOTICE.md` for the publication policy for full transcripts.
