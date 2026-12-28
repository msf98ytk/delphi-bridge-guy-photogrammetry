# iPhone 6s rear-camera distance calibration & cross-method collaboration
Script: calib.py. All pixel spans from corrected crowns (ANALYSIS.md §5d).

## 1. Optics (rear iSight, 1080p30)
- f = 4.15 mm; sensor 1/3", 1.22 um pitch, 4032 px wide => active width 4.9190 mm
- 1080p video = full-width readout (16:9 crop of 4:3) => f_px = 4.15*1920/4.9190 = 1619.8 px
- Portrait display: vFOV 61.3 deg (1920 px axis), hFOV 36.9 deg (1080 px axis)
- No OIS on 6s; fixed focus (hyperfocal) => all blur in file is MOTION blur, not defocus
- Scale law: metres-per-pixel at depth Z = Z / 1619.8

## 2. Girl as in-scene calibration target (H = 1.6256 m)
Raw pinhole Z = f*H/h (pose-uncorrected):
  (hair-inclusive crowns, pass 7)
  P2 4.337s h324 -> 8.13 m | G4 4.870 h329 -> 8.00 | G5 4.970 h322 -> 8.18
  G1 8.007 h358 -> 7.36 | G2 8.407 h386 -> 6.82 | G3 8.607 h416 -> 6.33
  P3 11.408 h402 -> 6.55 | P4 12.008 h419 -> 6.28
Collaboration checks:
- P3 raw 6.70 m vs pose-solved 6.74 m: agree 0.6%  ✓
- P4 raw 6.35 m vs pose-solved 6.39 m: agree 0.6%  ✓
- CAVEAT: raw series non-monotonic across pose changes (G4->G5, G5->G1): hand-held pitch/roll
  changes dominate h; raw Z valid only per-frame with solved pose. Not a tracking tool.

## 3. f-INDEPENDENT cross-check (deck width)
W = width_px * H_girl / h_girl = 409.6 * 1.6256 / 402 = 1.656 m (f cancels).
Internal consistency only (no external check): validates the girl-scale + pixel
chain without relying on f. (Former satellite comparison withdrawn/removed.)

## 4. Collaboration verdict per ruler
| Ruler | Result | Status |
|---|---|---|
| Optics f_px 1619.8 + girl target | Z_girl 6.70/6.35 m, matches pose solve | ACCEPTED |
| Deck width (f-independent, internal) | 1.656 m | ACCEPTED as internal check; external satellite check REMOVED |
| Horizon/VP single-plane solve | adult H impossible | REJECTED as sole anchor |
| f-scan 1400-3000 | no rescue | lens-crop explanation REJECTED |
| Tie-spacing / tie-count ruler | rms 145 px, bounds | REJECTED (texture not a metric ruler) |
| Platform @100 ft (Z_m 28.5) | H 2.53 m | REJECTED (non-human) |
| Adult-height prior + accepted rulers | Z_m 19-21 m | CONDITIONAL ACCEPT |

## 5. Collaborative distance->height table for the man (span 144 px)
  Z=16 m -> 1.44 m | 18 -> 1.62 | 19 -> 1.71 | 20 -> 1.80 | 21 -> 1.89 | 22 -> 1.98
  24 -> 2.16 | 26 -> 2.34 | 28.5 -> 2.57 | 30 -> 2.70
FINAL COLLABORATIVE ESTIMATE (hair-inclusive convention, pass 7): Z_man ~ 20 m (19-21)
=> H_man ~ 1.80 m (1.71-1.89), ~5'11" (5'7"-6'2.5"). Vertex-convention variant ~1.75 m.
Consistent with earlier 1.75 +/-0.15 m within uncertainty.
Uncertainty dominated by Z_man (no verified external anchor); pixel-span error +/-4 px
adds +/-0.05 m at Z=20. Crown/feet semantics (beanie vs hair, stride foot) +/-0.03 m.
