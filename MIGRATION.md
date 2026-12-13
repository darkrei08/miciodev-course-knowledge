# Repository migration — prepared, NOT executed

Canonical target name: `miciodev-distill` (from `miciodev-course-knowledge`).
The remote rename requires explicit operator authorization and is intentionally not done here.

## Prepared (non-destructive)

- `catalog/creator.json`, `catalog/courses.json`, `catalog/sources.json` — 24 playlist entries preserved with memberships
- `courses/laravel-13-vue-3/` — course config, README index, `progress.json`
- `knowledge/` skeleton (INDEX + concepts/patterns/practices/antipatterns/troubleshooting/glossary)
- `standalone/videos/` placeholder for non-course videos
- `references/` pointer to the prior-art ledger

## Link inventory (legacy paths still referenced)

- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/-jdac6m4iqi.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/3codgjwy6x4.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/3dpim5vk9sy.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/51nr9yoaxdg.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/cimmwi4gnnc.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/eb3mgtz4sfs.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/eh7ud3lzekw.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/fxhoftlcwcg.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/hgebc9wpdja.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/itnko0tqbym.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/ixm52corgfs.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/jlt4_v6me5o.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/kefmieeonia.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/kle6nq_j3vo.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/lwx3qai9dmy.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/ms1jnmzyngq.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/pppms0bdel4.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/qygmmabha3m.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/rm02echr-k8.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/sarwp3eilga.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/stjrkilhpie.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/syqrhv2sno0.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/uvdi2htrpw8.md`
- `courses/laravel-13-vue-3/README.md -> ../../distillations/videos/wb6hlqixyhg.md`
- `knowledge/INDEX.md -> ../distillations/course-map.md`
- `knowledge/INDEX.md -> ../distillations/glossary.md`
- `knowledge/INDEX.md -> ../distillations/practices.md`
- `references/README.md -> ../distillations/references.md`

## Rename execution checklist (operator-authorized later)

1. Rename the GitHub repository to `miciodev-distill` (Settings or `gh api -X PATCH repos/darkrei08/miciodev-course-knowledge -f name=miciodev-distill`).
2. Update the local clone directory name and its `origin` remote URL.
3. Move `distillations/videos/` to `courses/laravel-13-vue-3/lessons/`, `distillations/practices.md` and `glossary.md` into `knowledge/`, and update the links inventoried above.
4. Update references to the old repository name in the toolkit README/docs and the media-distill skill.
5. Re-run toolkit tests including `test_course_migration.py` and a link check; keep `dev`/`master` history intact (rename preserves history).


## Wave-3 internal migration (2026-12-13, completed)

- `sources/playlist.json` -> `courses/laravel-13-vue-3/sources/playlist.json` (canonical identity stays in `catalog/sources.json`)
- `distillations/videos/*.md` -> `courses/laravel-13-vue-3/lessons/` (24 notes, filenames preserved)
- `distillations/course-map.md` -> `courses/laravel-13-vue-3/course-map.md`; practices/glossary -> `courses/laravel-13-vue-3/knowledge/`
- `distillations/references.md` stays creator-level research.
- Machine-readable comparison: `catalog/migration-report.json`. Validate anytime with `python3 scripts/validate-course-repo.py`.

## Remote rename checklist (operator-only, NOT executed)

1. GitHub Settings -> General -> Rename repository: `miciodev-course-knowledge` -> `miciodev-distill` (GitHub redirects web/git URLs).
2. Update local remotes: `git remote set-url origin https://github.com/darkrei08/miciodev-distill.git`
3. Update references in toolkit docs/configs and Pinchflat/course-sync settings pointing at the old name.
4. Re-run `python3 scripts/validate-course-repo.py` and CI on the renamed repo.
