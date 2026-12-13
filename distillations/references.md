# References and prior art

External work that informed this repository's pipeline, and what was adopted
or deliberately deferred. Research date: 2026-12-13.

| Reference | What it does | Adopted here | Status |
| --- | --- | --- | --- |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp/blob/master/README.md) | Downloads creator subtitles and auto-generated captions, writes info JSON | `course_sync` fetches creator subs first, then auto-subs (`--write-subs --write-auto-subs`), Italian then English | Adopted in CI |
| [OpenAI Whisper](https://github.com/openai/whisper) | ASR with segment timestamps and optional word timestamps | Upgrade path for videos without subtitles, via the toolkit `transcribe` adapter command | Documented, not yet wired in CI |
| [WhisperX](https://arxiv.org/abs/2303.00747) | VAD plus forced phoneme alignment for accurate word-level timestamps | Quality reference for the ASR upgrade path; word-level alignment over raw segment boundaries | Documented, not yet wired in CI |
| [W3C PROV](https://www.w3.org/TR/prov-overview/) | Provenance model: entities, activities, agents | Our objects map to it: playlist entry = source entity, subtitle file + hash = transcript revision, chapter excerpt = evidence span, note file = note revision, CI run = activity | Adopted as vocabulary |
| [MediaWiki revisions](https://www.mediawiki.org/wiki/API:Revisions/en) | Revision-based page history | Reference model only: Git history of this repo plays the revision role | Reference only |

## Design choices from the research

- Evidence before synthesis: notes keep timestamps and short excerpts, and
  unsupported additions stay out. Lesson claims, model-added explanation, and
  editorial inference must remain visibly separate.
- Chapters are cut on time gaps and a five-minute ceiling, not arbitrary
  token counts.
- Out-of-order or malformed cues are quarantined by the timed parser instead
  of being silently sorted or dropped.
- Deferred deliberately: vector search, a wiki UI, and a job queue. Plain
  Markdown plus JSON in Git is sufficient for a single-operator corpus;
  revisit only if the corpus grows beyond hand-reviewable size.
- Chapter guides promoted from notes should carry learning objectives,
  definitions linked to `glossary.md`, on-screen code verified against
  frames, and human-added review questions.
