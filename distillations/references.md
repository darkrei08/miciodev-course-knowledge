# References and prior art

External work that informed this repository's pipeline, and what was adopted
or deliberately deferred. Research date: 2026-12-13.

| Reference | What it does | Adopted here | Status |
| --- | --- | --- | --- |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp/blob/master/README.md) | Downloads creator subtitles and auto-generated captions, writes info JSON | `course_sync` fetches creator subs first, then auto-subs (`--write-subs --write-auto-subs`), Italian then English | Adopted in CI |
| [OpenAI Whisper](https://github.com/openai/whisper) | ASR with segment timestamps and optional word timestamps | Superseded by the unified faster-whisper adapter contract (MD-ASR-01); kept here only as historical reference | Historical |
| [WhisperX](https://github.com/m-bain/whisperX) | VAD plus forced phoneme alignment for accurate word-level timestamps and diarization | Quality upgrade over raw segment boundaries when timestamp precision matters | Documented upgrade, not yet wired in CI |
| [W3C PROV](https://www.w3.org/TR/prov-overview/) | Provenance model: entities, activities, agents | Our objects map to it: playlist entry = source entity, subtitle file + hash = transcript revision, chapter excerpt = evidence span, note file = note revision, CI run = activity | Adopted as vocabulary |
| [MediaWiki revisions](https://www.mediawiki.org/wiki/API:Revisions/en) | Revision-based page history | Reference model only: Git history of this repo plays the revision role | Reference only |

## Integrazioni dalle stelle GitHub dell'operatore (2026-12-13)

Inventario: 626 repo stellate, 96 con keyword video/trascrizione/distillazione.

| Repository | Ruolo | Stato |
| --- | --- | --- |
| `SYSTRAN/faster-whisper` | Whisper via CTranslate2, più veloce del riferimento | ADOPTED (MD-ASR-01): unico adapter ASR sia in locale sia in CI (`scripts/faster_whisper_adapter.py`); benchmark 2026-12-13: CPU int8, `small` WER 0.178 / RTF 0.68 su finestra di 45s con fixture autorizzata italiana |
| `kajisho5/ffmpeg-skill` | 41 tool FFmpeg con contratto machine-readable per agenti; `look.py` produce contact sheet per gli occhi dell'agente, `caption.py --srt/--transcribe` gestisce caption | Adottato come riferimento operativo per frame e caption nella skill media-distill |
| `lfnovo/open-notebook` | NotebookLM open source: fonti interrogabili con grounding | Pattern di riferimento; app non adottata, la distillazione statica in Git copre il bisogno attuale |
| `lucasastorian/llmwiki`, `nashsu/llm_wiki` | Implementazioni della wiki LLM composita (Karpathy) | Pattern adottato: mappa corso, pratiche e glossario rilegati a ogni run |
| `ggml-org/whisper.cpp` | Whisper in C/C++ per dispositivi locali | Riferimento per eventuale ASR locale futuro |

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


## Upstream ledger, benchmarks, and research stack (2026-12-13)

Full ledger with inspected commits, licenses, and ADOPT/ADAPT/REUSE/BENCHMARK/
REFERENCE/DEFER/REJECT verdicts for 15 candidates lives in the toolkit repo:
`media-distillation-toolkit/docs/upstream-ledger.md` (includes ASR/OCR/visual
benchmark tables, the canary result, and the `av==16.0.1` pin rationale).

- Data Research Stack: supplementary official documentation and source
  verification go through the existing `firecrawl-local` capability
  (read-only; no duplicate service deployed). Record source URL, retrieval
  date, version, and content hash next to each use; creator-specific
  references stay in this repository, never in generic toolkit code.
- `EbookFoundation/free-programming-books` (CC-BY-4.0): discovery catalog
  only. Listing is not authorization to reproduce linked content.
- `kajisho5/ffmpeg-skill` (MIT): patterns adopted in
  `media_distill/visual_evidence.py` (timestamped frames, tile contact
  sheets); no upstream code or dependencies copied.
