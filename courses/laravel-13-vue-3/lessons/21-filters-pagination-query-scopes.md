# Video distillation: Filtri, search, pagination e query scopes | Laravel #20

## Provenance

- Video ID: `KefMiEEONiA`
- Video URL: `https://www.youtube.com/watch?v=KefMiEEONiA`
- Playlist/source URL: `https://www.youtube.com/watch?v=Ms1jNmZYngQ`
- Retrieval date: `2026-12-14`
- Input type: `asr` (local ASR transcript generated with the faster-whisper adapter in CI; NOT creator captions; distilled locally in the runner; not redistributed)
- Input location or content hash: `local-only input/KefMiEEONiA.it.srt`, sha256 `9534e3b285fa3e2644d99c9e8f33bd0420ea02a37a43f7434373ae85b8e796ca`
- Tool/model: `media-distill subtitles+timed` + faster-whisper adapter (ASR fallback), 19 timed records, transcript_timed_hash `54dd12e3b28bde2c...`

## Evidence status

- Confidence: `medium` (local ASR transcript; terminology not yet human-reviewed)
- Verification status: `pending`
- Reviewer: `automated distillation, pending human review`
- Verification date: `pending`

## Timestamped notes

| Timestamp | Note or claim | Evidence excerpt/reference | Confidence | Verification status |
| --- | --- | --- | --- | --- |
| `00:00:00` | Chapter window 00:00:00-00:05:00, 10 timed segments (filters/pagination/query scopes) | "molto molto bene ragazzacci oggi una lezione è velocissima per ripassare le funzioni scoped utilizzate soprattutto per i filtri di ricerca così non ci" | `medium` | `pending` |
| `00:05:00` | Chapter window 00:05:00-00:09:24, 9 timed segments (filters/pagination/query scopes) | "soli tutto qua oggi lezione corta per ripassare le funzioni scopte capire la questione del when come funzione qual è la logica e ricercare di non farl" | `medium` | `pending` |

## Open questions

- Human verification of chapter notes, terminology, and code shown on screen is pending.

## Sources

- Video: https://www.youtube.com/watch?v=KefMiEEONiA
- Official documentation: https://laravel.com/docs/13.x/pagination
- Official documentation: https://laravel.com/docs/13.x/eloquent
