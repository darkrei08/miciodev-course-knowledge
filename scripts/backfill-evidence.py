#!/usr/bin/env python3
"""Regenerate knowledge/evidence.json chapter-window entries from local SRTs.

For every lesson in catalog courses, each chapter-window row already
published in the lesson notes becomes one `captions` evidence entry anchored
to a REAL WF-10 segment: evidence_id = media_distill.citations.segment_id
(first timed segment covering the window start, timed hash computed from the
local SRT via media_distill.timed_transcript). artifact_sha256 is the public
catalog transcript_hash. No transcript text is copied into this repository;
the SRT root stays local-only. The two pre-existing repository_code entries
are preserved. The creator claim in knowledge/claims.json is repointed to
the lesson-01 first-window anchor. Requires the toolkit on PYTHONPATH and
--srt-root (operator-local SRT checkout). Run by hand, never in CI.
"""

import argparse
import json
import re
import sys
from pathlib import Path

WINDOW_RE = re.compile(r"^\| `(\d{2}):(\d{2}):(\d{2})`", re.M)
VIDEO_ID_RE = re.compile(r"- Video ID: `([^`]+)`")


def ms(h: str, m: str, s: str) -> int:
    return ((int(h) * 60) + int(m)) * 60000 + int(s) * 1000


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--srt-root", type=Path, required=True)
    args = parser.parse_args(argv)
    root, srt_root = args.root, args.srt_root
    try:
        from media_distill.citations import segment_id
        from media_distill.timed_transcript import parse_timed_transcript, transcript_timed_hash
    except ImportError as exc:
        print(f"toolkit not importable (set PYTHONPATH): {exc}", file=sys.stderr)
        return 1
    catalog = json.loads((root / "catalog" / "sources.json").read_text(encoding="utf-8"))
    hashes = {s["id"]: s.get("transcript_hash") for s in catalog.get("sources", [])}
    courses = json.loads((root / "catalog" / "courses.json").read_text(encoding="utf-8"))["courses"]
    existing_path = root / "knowledge" / "evidence.json"
    preserved = []
    if existing_path.is_file():
        preserved = [e for e in json.loads(existing_path.read_text(encoding="utf-8"))
                     if isinstance(e, dict) and e.get("kind") != "captions"]
    entries: list[dict] = []
    errors: list[str] = []
    anchor_lesson01_w1: str | None = None
    for course in courses:
        cid = course["id"]
        for md in sorted((root / "courses" / cid / "lessons").glob("*.md")):
            text = md.read_text(encoding="utf-8")
            m = VIDEO_ID_RE.search(text)
            if not m:
                errors.append(f"{md.name}: no Video ID provenance")
                continue
            vid = m.group(1)
            srt = srt_root / f"{vid}.it.srt"
            if not srt.is_file():
                errors.append(f"{vid}: missing local SRT {srt}")
                continue
            if not hashes.get(vid):
                errors.append(f"{vid}: missing catalog transcript_hash")
                continue
            records = parse_timed_transcript(srt.read_text(encoding="utf-8")).records
            timed_hash = transcript_timed_hash(records)
            starts = [ms(h, mi, s) for h, mi, s in WINDOW_RE.findall(text)]
            for i, w_start in enumerate(starts):
                w_end = starts[i + 1] if i + 1 < len(starts) else int(records[-1]["end_ms"])
                # Lesson-note timestamps are rounded chapter starts; anchor to
                # the first segment not yet ended at w_start (segment start
                # may precede w_start by rounding, or follow it).
                anchor = next((r for r in records if int(r["end_ms"]) > w_start), None)
                if anchor is None or int(anchor["start_ms"]) >= w_end:
                    errors.append(f"{vid}: no segment inside window starting {w_start}")
                    continue
                eid = segment_id(anchor, timed_hash)
                entries.append({
                    "evidence_id": eid,
                    "kind": "captions",
                    "source_key": f"youtube:{vid}",
                    "schema_version": 1,
                    "start_ms": w_start,
                    "end_ms": w_end,
                    "artifact_sha256": hashes[vid],
                    "verification_status": "pending",
                    "locator": f"{md.name} chapter window at {w_start} ms, anchored to segment starting {anchor['start_ms']} ms (WF-10 segment_id)",
                })
                if vid == "Ms1jNmZYngQ" and w_start == 3000:
                    anchor_lesson01_w1 = eid
    if errors:
        for e in errors:
            print(f"error: {e}", file=sys.stderr)
        return 1
    if anchor_lesson01_w1 is None:
        print("error: lesson-01 first-window anchor not found", file=sys.stderr)
        return 1
    all_entries = sorted(entries + preserved, key=lambda e: (e["source_key"], e["start_ms"] or 0, e["evidence_id"]))
    existing_path.write_text(json.dumps(all_entries, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    claims_path = root / "knowledge" / "claims.json"
    claims = json.loads(claims_path.read_text(encoding="utf-8"))
    for claim in claims:
        if claim.get("attribution") == "creator":
            claim["evidence_ids"] = [anchor_lesson01_w1]
    claims_path.write_text(json.dumps(claims, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"captions_entries": len(entries), "preserved": len(preserved),
                      "total": len(all_entries), "anchor_lesson01_w1": anchor_lesson01_w1}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
