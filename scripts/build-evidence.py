#!/usr/bin/env python3
"""Rebuild knowledge/evidence.json (+ topic claims) from repo artifacts only.

Layers (PROV-lite): catalog entry = source record; lesson chapter windows and
topic-page excerpts = precise evidence spans. Existing full-live source
records and non-captions entries are preserved verbatim. Claims keep only
evidence_ids that still exist; dropped claims are reported on stdout.
Run from repo root: python3 scripts/build-evidence.py
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path.cwd()


def hms_to_ms(hms: str) -> int:
    h, m, s = (int(p) for p in hms.split(":"))
    return ((h * 60 + m) * 60 + s) * 1000


def eid(source_key: str, start: int, end: int, artifact: str) -> str:
    return hashlib.sha256(f"{source_key}|{start}|{end}|{artifact}".encode()).hexdigest()


def entry(source_key, start, end, artifact, locator):
    return {
        "evidence_id": eid(source_key, start, end, artifact),
        "kind": "captions",
        "source_key": source_key,
        "schema_version": 1,
        "start_ms": start,
        "end_ms": end,
        "artifact_sha256": artifact,
        "verification_status": "pending",
        "locator": locator,
    }


TOPIC_CLAIMS = {
    "cedolare-secca-e-redditi": "Le live 2026 trattano la cedolare secca sulle locazioni brevi (aliquote 21%/26% dal 2024 secondo Agenzia delle Entrate) e la scelta dell'unità agevolata.",
    "forfettario-e-partita-iva": "Le live 2026 trattano regime forfettario e partita IVA per gli affitti brevi, inclusi coefficiente di redditività e contributi.",
    "adempimenti-cin-scia-registrazione": "Le live 2026 trattano CIN, SCIA e registrazione dei contratti di locazione breve.",
    "sublocazione-e-property-manager": "Le live 2026 trattano sublocazione turistica e property manager, inclusa la presunzione di imprenditorialità oltre quattro appartamenti.",
    "piattaforme-e-commissioni": "Le live 2026 trattano commissioni Airbnb/Booking e la ritenuta dell'intermediario come acconto sul corrispettivo lordo.",
    "comproprieta-e-convivenza": "Le live 2026 trattano la dichiarazione dei redditi da locazione breve in comproprietà/coniugi per quote di possesso.",
    "inquadramento-locazione-breve": "Le live 2026 distinguono locazione breve (contratti fino a 30 giorni) e casa vacanze.",
}


def main() -> int:
    catalog = json.loads((ROOT / "catalog/sources.json").read_text(encoding="utf-8"))
    distilled = {}
    for s in catalog["sources"]:
        if s.get("state") == "distilled" and s.get("transcript_hash"):
            distilled[s["key"]] = s["transcript_hash"]

    entries = {}
    # Preserve source-record (full-live) and non-captions entries verbatim.
    ev_path = ROOT / "knowledge/evidence.json"
    old = json.loads(ev_path.read_text(encoding="utf-8")) if ev_path.is_file() else []
    for e in old:
        if e.get("kind") != "captions" or str(e.get("locator", "")).startswith("full-live window"):
            entries[e["evidence_id"]] = e

    # Lesson chapter windows -> precise spans.
    win_re = re.compile(r"Chapter window (\d\d:\d\d:\d\d)-(\d\d:\d\d:\d\d)")
    vid_re = re.compile(r"Video ID: `([^`]+)`")
    for lesson in sorted(ROOT.glob("courses/*/lessons/*.md")):
        text = lesson.read_text(encoding="utf-8")
        m = vid_re.search(text)
        if not m:
            continue
        key = f"youtube:{m.group(1)}"
        art = distilled.get(key)
        if not art:
            continue
        for w in win_re.finditer(text):
            loc = f"lesson chapter window {lesson.parent.parent.name}/{lesson.name} {w.group(1)}-{w.group(2)}"
            e = entry(key, hms_to_ms(w.group(1)), hms_to_ms(w.group(2)), art, loc)
            entries[e["evidence_id"]] = e

    # Topic-page excerpts -> precise spans (30s window from excerpt start).
    topic_excerpts = {}
    ex_re = re.compile(r"\[(?P<vid>[\w-]+) @(?P<ts>\d\d:\d\d:\d\d)\]\(https://www\.youtube\.com/watch\?v=(?P=vid)&t=(?P<sec>\d+)\)")
    for page in sorted(ROOT.glob("courses/*/knowledge/topics/*.md")):
        slug = page.stem
        for m in ex_re.finditer(page.read_text(encoding="utf-8")):
            key = f"youtube:{m.group('vid')}"
            art = distilled.get(key)
            if not art:
                continue
            start = int(m.group("sec")) * 1000
            e = entry(key, start, start + 30000, art, f"topic excerpt {slug} @{m.group('ts')}")
            entries[e["evidence_id"]] = e
            topic_excerpts.setdefault(slug, []).append(e["evidence_id"])

    evidence = sorted(entries.values(), key=lambda e: (e["source_key"], e["start_ms"] or 0, e["locator"]))

    # Claims: preserve existing (surviving ids only), seed topic claims.
    cl_path = ROOT / "knowledge/claims.json"
    claims = json.loads(cl_path.read_text(encoding="utf-8")) if cl_path.is_file() else []
    kept, dropped = [], []
    for c in claims:
        ids = [i for i in c.get("evidence_ids", []) if i in entries]
        if ids:
            c = {**c, "evidence_ids": ids}
            kept.append(c)
        else:
            dropped.append(c.get("text", "")[:80])
    for slug, text in TOPIC_CLAIMS.items():
        ids = sorted(set(topic_excerpts.get(slug, [])))[:5]
        if ids and not any(c.get("text") == text for c in kept):
            kept.append({"text": text, "attribution": "creator", "evidence_ids": ids})

    ev_path.write_text(json.dumps(evidence, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    cl_path.write_text(json.dumps(kept, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    kinds = {}
    for e in evidence:
        kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
    print(f"evidence={len(evidence)} kinds={kinds} claims={len(kept)} dropped_claims={len(dropped)}")
    for d in dropped:
        print(f"DROPPED CLAIM: {d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
