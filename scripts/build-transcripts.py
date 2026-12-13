#!/usr/bin/env python3
"""Build one complete transcript file per video, grouped by topic.

Usage: python3 scripts/build-transcripts.py <srt-dir> [repo-root]
Reads catalog/sources.json for titles and courses/*/course.json topics
(course.json `topics` taxonomy, or the embedded Fisco Semplice taxonomy
for the affitti-brevi-fisco course). Writes:
  transcripts/<course-id>/<topic-slug>/<video-id>-<title-slug>.md
  transcripts/INDEX.md
Each transcript file: YAML frontmatter (provenance) + full ASR text in
~45s timestamped paragraphs. Deterministic and offline.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ENGINE = "whisper.cpp Vulkan ggml-small-q5_0 (+ caption term repair)"

FISCO_TAX = [
    ("cedolare-secca-e-redditi", ["cedolare", "redditi", "dichiarazione", "modello redditi", "quadro b", "ravvedimento"]),
    ("forfettario-e-partita-iva", ["forfettario", "partita iva", "contributi", "gestione separata", "inps", "coefficiente"]),
    ("adempimenti-cin-scia-registrazione", ["cin", "scia", "banca dati", "registrazione", "rli"]),
    ("sublocazione-e-property-manager", ["sublocazione", "property manager", "mandato"]),
    ("piattaforme-e-commissioni", ["airbnb", "booking", "commissioni", "trattenuta"]),
    ("comproprieta-e-convivenza", ["comproprietà", "comproprietario", "coniuge", "convivente"]),
    ("inquadramento-locazione-breve", ["locazione breve", "casa vacanze"]),
]


def slugify(text: str) -> str:
    text = text.lower().replace("'", "").replace('"', "")
    text = re.sub(r"[^a-z0-9àèéìòù]+", "-", text).strip("-")
    return text[:70].strip("-") or "senza-titolo"


def parse_srt(text: str):
    segs = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        ts = [l for l in lines if "-->" in l]
        if not ts:
            continue
        m = re.match(r"(\d\d):(\d\d):(\d\d),(\d{3}) --> (\d\d):(\d\d):(\d\d),(\d{3})", ts[0].strip())
        if not m:
            continue
        g = list(map(int, m.groups()))
        start = ((g[0] * 60 + g[1]) * 60 + g[2]) * 1000 + g[3]
        end = ((g[4] * 60 + g[5]) * 60 + g[6]) * 1000 + g[7]
        txt = " ".join(l for l in lines if "-->" not in l and not l.strip().isdigit())
        txt = " ".join(txt.split())
        if txt:
            segs.append((start, end, txt))
    return segs


def course_topics(course: dict):
    """Return list of (topic_name, matcher_texts) or embedded Fisco taxonomy."""
    if course.get("course_id") == "affitti-brevi-fisco":
        return [(name, kws) for name, kws in FISCO_TAX]
    out = []
    for t in course.get("topics", []):
        kws = list(t.get("any_of", [])) + list(t.get("all_of", []))
        out.append((t["topic"], [k.lower() for k in kws]))
    return out


def assign_topic(text: str, topics, default: str) -> str:
    low = text.lower()
    best, best_score = None, 0
    for name, kws in topics:
        score = sum(low.count(k) for k in kws)
        if score > best_score:
            best, best_score = name, score
    return slugify(best) if best and best_score > 0 else slugify(default)


def main() -> int:
    srt_dir = Path(sys.argv[1])
    root = Path(sys.argv[2]) if len(sys.argv) > 2 else Path.cwd()
    catalog = json.loads((root / "catalog/sources.json").read_text(encoding="utf-8"))
    by_key = {s["key"]: s for s in catalog["sources"]}
    memberships = {}
    for m in catalog.get("memberships", []):
        memberships.setdefault(m["source_key"], []).append(m["course_id"])
    courses = {}
    for cj in sorted(root.glob("courses/*/course.json")):
        c = json.loads(cj.read_text(encoding="utf-8"))
        courses[c["course_id"]] = c
    out_root = root / "transcripts"
    index = {}
    written = 0
    for srt in sorted(srt_dir.glob("*.srt")):
        vid = srt.name[: -len(".it.srt")] if srt.name.endswith(".it.srt") else srt.stem
        key = f"youtube:{vid}"
        src = by_key.get(key)
        if not src:
            print(f"SKIP no catalog entry: {vid}")
            continue
        course_ids = memberships.get(key) or []
        if not course_ids:
            continue
        course_id = course_ids[0]
        course = courses.get(course_id, {"course_id": course_id, "default_topic": "generale"})
        raw = srt.read_bytes()
        segs = parse_srt(raw.decode("utf-8", errors="replace"))
        full_text = " ".join(t for _, _, t in segs)
        topic = assign_topic(full_text, course_topics(course), course.get("default_topic", "generale"))
        sha = hashlib.sha256(raw).hexdigest()
        title = src.get("title") or vid
        fname = f"{vid}-{slugify(title)}.md"
        dest = out_root / course_id / topic / fname
        dest.parent.mkdir(parents=True, exist_ok=True)
        # ~45s paragraphs with timestamp of first segment in block
        blocks, cur, cur_start = [], [], None
        for start, _end, txt in segs:
            if cur_start is None:
                cur_start = start
            if cur and start - cur_start > 45000:
                blocks.append((cur_start, " ".join(cur)))
                cur, cur_start = [], start
            cur.append(txt)
        if cur:
            blocks.append((cur_start, " ".join(cur)))
        def ts(ms):
            s = int(ms) // 1000
            return f"{s // 3600:02d}:{(s % 3600) // 60:02d}:{s % 60:02d}"
        body = "\n\n".join(f"[{ts(s)}] {t}" for s, t in blocks)
        dur = src.get("duration_seconds")
        content = (
            "---\n"
            f"title: {json.dumps(title, ensure_ascii=False)}\n"
            f"id: {vid}\n"
            f"course: {course_id}\n"
            f"topic: {topic}\n"
            f"source: {src.get('url', '')}\n"
            f"duration_s: {dur if dur is not None else 'unknown'}\n"
            f"engine: {ENGINE}\n"
            f"transcript_sha256: {sha}\n"
            f"segments: {len(segs)}\n"
            "---\n\n"
            f"# {title}\n\n"
            f"Trascrizione completa da audio (ASR). Video: {src.get('url', '')} — "
            f"argomento: `{topic}`. Generata dai segmenti ASR con riparazione terminologica "
            "dalle caption YouTube; verifica umana pending.\n\n"
            f"{body}\n"
        )
        dest.write_text(content, encoding="utf-8")
        index.setdefault(course_id, {}).setdefault(topic, []).append((fname, title, vid))
        written += 1
    lines = ["# Trascrizioni complete", "", "Una trascrizione intera per video, organizzate per corso e argomento.", ""]
    for course_id in sorted(index):
        lines += [f"## {course_id}", ""]
        for topic in sorted(index[course_id]):
            lines += [f"### {topic}", ""]
            for fname, title, vid in sorted(index[course_id][topic]):
                lines.append(f"- [{title}]({course_id}/{topic}/{fname}) (`{vid}`)")
            lines.append("")
    (out_root / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"transcripts written: {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
