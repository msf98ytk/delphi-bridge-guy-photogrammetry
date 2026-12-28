# delphi-bridge-guy-photogrammetry

The Delphi Bridge Video: Photogrammetry of the "Bridge Guy" Figure

Independent forensic re-analysis of the public 43-second "Bridge Guy" court exhibit
(Delphi murders, State of Indiana v. Richard Allen). GitHub Pages site in `docs/`. Repo/site slug: `delphi-bridge-guy-photogrammetry`.

**Verdict (conditional):** Bridge Guy stature ≈ 1.79 m (5'11") ± 0.15 m, conditional on a
camera–subject distance ≈ 20 m at t=11.408 s; one shared height fits all eight
both-subject frames (bundle rms 0.00 px). No unconditional metric height is supportable
from the footage alone. Clothing/gait/build/occlusion findings are anchor-independent.

## Layout
- `docs/` — the site (index, methodology, evidence gallery + source video, findings, reproduce)
- `docs/assets/` — 14 selected-frame JPEGs + original `.mov` (84,537,232 B); the only published media
- `PROVENANCE.md` — acquisition chain + hashes
- `analysis/` — `measurements.json` (single source of truth), `analyze.py`
  (master pipeline), FINDINGS/ANALYSIS/CALIBRATION/CHANGELOG, helper scripts, zooms
- `frames/`, root `*.MOV` / `*.mp4` — local working copies, git-ignored (size);
  regenerable from the public video (commands on the Reproduce page)

## Quickstart
```
cd analysis && python3 analyze.py
```
Regenerates all annotations, FINDINGS.md and CHANGELOG.md from `measurements.json`.

## Source video integrity
```
original .mov  sha256 497154784f0f34f3274e7d88fa61bd34e8e3abfe5d41a7ce39557c582faeb811
```

## License
Analysis text/overlays CC BY 4.0; scripts MIT; underlying video is a public court
exhibit released by the defense (no ownership claimed).
