# Knowledge index

Cross-course verified knowledge lives here (concepts, patterns, practices,
antipatterns, troubleshooting, glossary). Course-specific practices and glossary live under each course directory until
promoted with evidence; new cross-course material is added under this tree with backlinks
to lesson evidence.

- Practices: [`../courses/laravel-13-vue-3/knowledge/practices.md`](../courses/laravel-13-vue-3/knowledge/practices.md)
- Glossary: [`../courses/laravel-13-vue-3/knowledge/glossary.md`](../courses/laravel-13-vue-3/knowledge/glossary.md)
- Course map: [`../courses/laravel-13-vue-3/course-map.md`](../courses/laravel-13-vue-3/course-map.md)
- Courses: [`../courses/laravel-13-vue-3/README.md`](../courses/laravel-13-vue-3/README.md)

- Evidence index: [`evidence.json`](evidence.json) — 106 `captions` entries
  (one per published chapter window across all 24 lessons) anchored to REAL
  WF-10 `segment_id`s computed from local SRTs by
  [`../scripts/backfill-evidence.py`](../scripts/backfill-evidence.py)
  (operator-local, never in CI; no transcript text in this repo), plus the
  2 `repository_code` practice entries. Human verification still `pending`.
- Pilot claims: [`claims.json`](claims.json) — validated in CI via
  `media_distill.contracts.validate_claim`; creator attribution only with a
  cited creator-source kind, practices rows stay `inference`.
- Generated second-brain index: [`../generated/second-brain-index.md`](../generated/second-brain-index.md) (regenerate with `media-distill index <repo>`)
- Fisco Semplice course: [`../courses/affitti-brevi-fisco/README.md`](../courses/affitti-brevi-fisco/README.md)
- [affitti-brevi-fisco](../courses/affitti-brevi-fisco/README.md): lessons, practices and glossary under `courses/affitti-brevi-fisco/`.
- [laravel-13-vue-3](../courses/laravel-13-vue-3/README.md): lessons, practices and glossary under `courses/laravel-13-vue-3/`.
