# Evidence organization

How transcript evidence is organized in this repository, and in every
future distillation. The same scheme is used by the sister knowledge
repositories (one builder script, `scripts/build-evidence.py`).

## Best practices applied

- **Claim-evidence ledger**: every material statement is an atomic claim
  citing precise evidence spans (never a whole page or homepage), with
  source contribution and limits stated on the topic page.
- **W3C PROV (lite)**: catalog entries are source *entities*; lesson
  chapter windows and topic excerpts are derived evidence *entities*;
  distillation (`cli run` / `generate_docs`) is the *activity*; the
  toolkit is the software *agent*. Lesson headers record this
  provenance (tool, input hash, retrieval date).
  References: https://www.w3.org/TR/prov-overview/ and
  https://www.w3.org/TR/prov-dm/
- **Atomic claims**: one falsifiable statement per claim, attribution
  (`creator`) backed only by creator-source evidence kinds
  (captions/spoken/asr/visual/ocr), per the toolkit contracts.
- **Negative space is explicit**: sub-themes without official
  verification say `pending` on the page; nothing is silently upgraded.

## Layers

1. `catalog/sources.json` — source records: video ID, URL, state,
   transcript SHA-256. The catalog is the provenance root.
2. `knowledge/evidence.json` — evidence spans, three kinds of rows:
   - source records (`full-live window`, preserved verbatim),
   - lesson chapter windows (5-minute spans from lesson notes),
   - topic excerpts (30 s spans cited on topic pages).
   Every row: `evidence_id` (content hash), `source_key`, `kind`,
   `start_ms`/`end_ms`, `artifact_sha256`, `verification_status`,
   `locator` (human-readable, names the lesson or topic page).
3. `knowledge/claims.json` — atomic claims citing span IDs.
4. Topic pages (`knowledge/topics/`) — maps over claims and spans:
   synthesis with official-source status per sub-theme, live list,
   timestamped excerpts that deep-link to the original videos.
5. Lessons — the distilled notes; their chapter windows are the span
   source for layer 2.

## Lifecycle

`pending` (automatic captions, machine-distilled) → `verified`
(official source checked, tier recorded in the glossary) or
`rejected`. Human review moves spans and claims along it; the builder
never changes statuses.

## Rebuild (after any new distillation)

```sh
python3 scripts/build-evidence.py   # lessons + topics -> evidence/claims
python3 scripts/validate-course-repo.py
```

The builder is deterministic and offline (repo artifacts only). It
preserves source-record rows and non-captions entries, drops claims
whose evidence vanished (and reports them), and seeds one claim per
topic page. Transcripts themselves are never committed.
