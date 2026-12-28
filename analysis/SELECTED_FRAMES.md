# Selected frames — "Bridge Guy" analysis
Reference subject: girl in front (maroon top, grey cardigan, blue jeans, white shoes),
height 5 ft 4 in = 162.56 cm. Target: man behind her (dark blue jacket, blue jeans).
All copies are lossless PNGs from the original 67d1fb2d47a8a.MOV (15.5 Mbps, 29.97 fps).
`*_upright.png` = lossless 90° CW de-rotation of the sideways phone frames (10–13 s window).

## Primary measurement frames (both subjects full-body, man unoccluded)

| Tag | t (s) | File | Why valuable | Caveats |
|---|---|---|---|---|
| P1 | 4.0700 | P1_0033_t04.0700.png | First upright frame with BOTH head-to-feet; man clear behind girl's right shoulder; tie gaps between them give relative depth | mild motion blur (camera just tilted up); man small (~130 px) |
| P2 | 4.3367 | P2_0041_t04.3367.png | Both full-body; girl sharp; man's head, jacket, jeans, feet all clear; best 4 s-window pair | man ~135 px; slight blur |
| P3 | 11.4083 | P3_..._upright.png | **Best overall**: both full-body AND laterally separated (zero occlusion); tie rows + rail lines + horizon all visible; man's clothing clearest here | phone sideways (de-rotated); slight residual camera tilt; dark sleeve at left edge (not on subjects) |
| P4 | 12.0083 | P4_..._upright.png | Both full-body; man mid-stride with hands forward → gait + posture; tie geometry clear | same as P3 |

## Man-only detail / depth-series frames

| Tag | t (s) | File | Why valuable | Caveats |
|---|---|---|---|---|
| M1 | 10.8083 | M1_..._upright.png | Man full-body at farther bridge position → start of his approach depth-series | small (~110 px); sideways |
| M2 | 12.4083 | M2_..._upright.png | Man's closest CLEAN full-body view (girl already past camera); best for jacket/jeans/shoe/head detail and stride | girl not in frame → scale must come from landmark-matched girl frames |

## Girl scale-reference series (known 162.56 cm; upright, sharp, full-body)

| Tag | t (s) | File | Role |
|---|---|---|---|
| G1 | 8.0067 | G1_0001_t08.0067.png | pixel-height vs distance point 1 (mid) |
| G2 | 8.4067 | G2_0013_t08.4067.png | point 2 |
| G3 | 8.6067 | G3_0019_t08.6067.png | point 3 (closest upright before pan) |
| G4 | 4.8700 | G4_0057_t04.8700.png | point 4; man's legs/lower jacket also visible beside her |
| G5 | 4.9700 | G5_0060_t04.9700.png | point 5 (closest in 3–5 s window) |

## Method notes for the next step (height estimation)

1. In every paired frame the man is FARTHER from camera than the girl → a raw
   pixel-height ratio UNDERESTIMATES his height. Depth correction is mandatory.
2. Depth cues available: railroad tie rows (regular spacing), both rail lines
   (vanishing point), and the plank platform on the right rail (fixed landmark,
   visible in P1–P4, M1–M2).
3. The girl walks the same centerline path the man later occupies: match bridge
   landmarks (tie counts / platform edge) between her frames and his to transfer
   the pixels-per-cm scale from her known height to his depth.
4. Level the 10–13 s upright copies against the horizon/tree line before taking
   vertical measurements (residual roll of a few degrees).
5. Measure head-crown to foot-contact (not shoe sole edge) on both subjects;
   prefer frames where the supporting leg is near-vertical (P2, P3, G2, G3).

## First-pass visual observations (to be verified at pixel level)

- Man: dark navy/blue jacket (body darker than sleeves in some frames), medium-blue
  straight-leg jeans, dark shoes; dark hair or dark close-fitting headwear;
  hands held forward/at waist (pockets?); slow, steady walk behind the girl.
- Girl: maroon/pink top, open grey cardigan, blue skinny jeans, white sneakers,
  hair in a bun; brisk walk.
- 8–9 s window: man NOT visible (occluded directly behind girl / out of frame) —
  those frames are girl-scale only.
- 4.60–4.97 s: man partially occluded by girl's body — excluded from primary set.
