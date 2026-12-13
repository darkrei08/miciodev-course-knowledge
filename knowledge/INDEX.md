# Knowledge index

Cross-course verified knowledge lives here (concepts, patterns, practices,
antipatterns, troubleshooting, glossary). Course-specific practices and glossary live under each course directory until
promoted with evidence; new cross-course material is added under this tree with backlinks
to lesson evidence.

- Practices: [`../courses/laravel-13-vue-3/knowledge/practices.md`](../courses/laravel-13-vue-3/knowledge/practices.md)
- Glossary: [`../courses/laravel-13-vue-3/knowledge/glossary.md`](../courses/laravel-13-vue-3/knowledge/glossary.md)
- Course map: [`../courses/laravel-13-vue-3/course-map.md`](../courses/laravel-13-vue-3/course-map.md)
- Courses: [`../courses/laravel-13-vue-3/README.md`](../courses/laravel-13-vue-3/README.md)

- Pilot evidence index: [`evidence.json`](evidence.json) — `evidence_id` is a
  deterministic pilot derivation (`sha256(source_key|locator|start_ms|end_ms|artifact_sha256)`),
  explicitly NOT a WF-10 `segment_id`; full 24-lesson backfill is out of pilot scope (#47).
- Pilot claims: [`claims.json`](claims.json) — validated in CI via
  `media_distill.contracts.validate_claim`; creator attribution only with a
  cited creator-source kind, practices rows stay `inference`.
