#!/usr/bin/env python3
"""Validate the multi-course layout of this repository (wave-3 migration).

Checks: catalog vs per-course playlist identity sets, memberships, legacy
paths removed, relative markdown links across ALL *.md files resolve, and
knowledge/claims.json citations validate via the pinned toolkit
(media_distill.contracts.validate_claim; CI installs it first, locally set
PYTHONPATH to a toolkit checkout). Exit 1 on any failure. Optional
`--report PATH` writes JSON.
"""

import argparse
import json
import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--report", type=Path, default=None)
    args = parser.parse_args(argv)
    root = args.root
    errors: list[str] = []
    catalog = json.loads((root / "catalog" / "sources.json").read_text(encoding="utf-8"))
    sources = {s["id"]: s for s in catalog.get("sources", [])}
    memberships = catalog.get("memberships", [])
    catalog_keys = {f"{s.get('platform', 'youtube')}:{s['id']}" for s in catalog.get("sources", [])}
    membership_keys = {m.get("source_key") for m in memberships if isinstance(m, dict)}
    if not membership_keys <= catalog_keys:
        errors.append(f"memberships reference missing catalog sources: {sorted(membership_keys - catalog_keys)}")
    if not catalog_keys <= membership_keys:
        errors.append(f"catalog sources without any membership: {sorted(catalog_keys - membership_keys)}")
    courses = json.loads((root / "catalog" / "courses.json").read_text(encoding="utf-8"))["courses"]

    report_courses = []
    for course in courses:
        cid = course["id"]
        playlist_path = root / "courses" / cid / "sources" / "playlist.json"
        if not playlist_path.is_file():
            errors.append(f"missing course playlist: courses/{cid}/sources/playlist.json")
            continue
        playlist = json.loads(playlist_path.read_text(encoding="utf-8"))
        pl_ids = [e["id"] for e in playlist]
        member_ids = [
            m["source_key"].split(":", 1)[-1]
            for m in memberships
            if m.get("course_id") == cid
        ]
        if set(pl_ids) != set(member_ids):
            errors.append(f"course {cid}: playlist/membership mismatch")
        unknown = [i for i in pl_ids if i not in sources]
        if unknown:
            errors.append(f"course {cid}: playlist ids missing from catalog: {unknown}")
        if len(pl_ids) != len(set(pl_ids)):
            errors.append(f"course {cid}: duplicate playlist ids")
        lessons = sorted((root / "courses" / cid / "lessons").glob("*.md"))
        report_courses.append({
            "course_id": cid,
            "playlist_entries": len(pl_ids),
            "memberships": len(member_ids),
            "lessons": len(lessons),
        })

    for legacy in ("sources/playlist.json", "distillations/videos", "distillations/course-map.md",
                   "distillations/practices.md", "distillations/glossary.md"):
        if (root / legacy).exists():
            errors.append(f"legacy path still present: {legacy}")

    link_files = [p for p in sorted(root.rglob("*.md"))
                  if not (set(p.relative_to(root).parts) & {".git", ".worktrees", "node_modules"})]
    links_checked = 0
    broken: list[str] = []
    for md in link_files:
        if not md.is_file():
            continue
        for target in LINK_RE.findall(md.read_text(encoding="utf-8")):
            target = target.strip()
            if not target or target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            links_checked += 1
            if not (md.parent / target).resolve().exists():
                broken.append(f"{md.relative_to(root)} -> {target}")
    errors += [f"broken link: {b}" for b in broken]

    knowledge_report: dict = {"evidence": 0, "claims": 0}
    evidence_path = root / "knowledge" / "evidence.json"
    claims_path = root / "knowledge" / "claims.json"
    if not evidence_path.is_file() or not claims_path.is_file():
        errors.append("knowledge/evidence.json and knowledge/claims.json are required (MD-KB-01 pilot)")
    else:
        try:
            from media_distill.contracts import validate_claim, validate_evidence
        except ImportError:
            errors.append("media_distill not importable: install the pinned toolkit (see .github/workflows/ci.yml) or set PYTHONPATH")
        else:
            evidence_list = json.loads(evidence_path.read_text(encoding="utf-8"))
            claims_list = json.loads(claims_path.read_text(encoding="utf-8"))
            index: dict[str, dict] = {}
            for entry in evidence_list if isinstance(evidence_list, list) else []:
                eid = entry.get("evidence_id") if isinstance(entry, dict) else None
                if eid in index:
                    errors.append(f"duplicate evidence_id: {eid}")
                if isinstance(eid, str):
                    index[eid] = entry
                ev_errors = validate_evidence(entry)
                if ev_errors:
                    errors.append(f"invalid evidence {eid}: {ev_errors}")
            knowledge_report = {"evidence": len(index), "claims": len(claims_list) if isinstance(claims_list, list) else 0}
            for i, claim in enumerate(claims_list if isinstance(claims_list, list) else []):
                cl_errors = validate_claim(claim, index)
                if cl_errors:
                    errors.append(f"invalid claim #{i}: {cl_errors}")

    report = {
        "schema_version": 1,
        "knowledge": knowledge_report,
        "catalog_sources": len(sources),
        "memberships": len(memberships),
        "courses": report_courses,
        "links_checked": links_checked,
        "broken_links": broken,
        "errors": errors,
        "status": "PASS" if not errors else "FAIL",
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
