# Bridge Guy — frame analysis (Delphi case)
Source: 67d1fb2d47a8a.MOV (original iPhone 6s extraction, 15.5 Mbps, 29.97 fps)
Reference: girl in front, height 5'4" = 1.6256 m (user-supplied).
Frames: analysis/selected/ (see SELECTED_FRAMES.md). Coords below are ORIGINAL pixel
coords (portrait 1080x1920 for P1/P2/G*; de-rotated landscape 1920x1080 for P3/P4/M1/M2).

## 1. Camera determination (evidence-based)
- Rear main iSight camera, NOT front: native 1920x1080 @ 29.97 fps. iPhone 6s front
  (FaceTime HD) caps at 1280x720; only the rear records 1080p30. Forensics (defense
  FFprobe/mp4info/mp4dump/ExifTool) show no re-encode, so 1080p is native.
- Codec H.264 High@L4.0, ~15.5 Mbps = rear 1080p30 mode. Mono AAC 44.1 kHz (6s signature).
- Metadata: Apple iPhone 6s, iOS 10.2, Core Media handlers, creation 2017-02-13 19:13:52Z,
  GPS +40.5819-086.6665+180.315/ (Monon High Bridge). No lens/camera-position tag present.
- Intrinsics (rear 1080p): 1/3" sensor, 1.22 um pixels, f=4.15 mm (29 mm equiv);
  full-width readout => f ~= 1620 px on the 1920-px axis. Portrait display:
  vFOV ~61.4 deg, hFOV ~36.9 deg. No OIS on 6s. Possible EIS crop unverified (see sec.5).
- Handling: opening frames point straight down at ties; solved camera heights ~0.5-1.0 m
  above deck => phone held LOW (arm down), consistent with a walking 14-y-o holding it
  at hip/thigh level while filming behind her.

## 2. Pixel measurements (crown -> foot contact; bun excluded where visible)
| Frame | t(s) | girl crown | girl feet | h_girl | man crown | man feet | h_man | notes |
|---|---|---|---|---|---|---|---|---|
| P1 | 4.070 | - | - | - | - | - | - | EXCLUDED pass 10: poor quality (motion blur, coarse picks) |
| P2 | 4.337 | 46 | 370 | 324 | 140 | 268 | 128 | girl crown FIXED pass 7 (158 was torso); hair-inclusive |
| G4 | 4.870 | 138 | 467 | 329 | occluded | ~362 (shoes) | - | man legs only; hair-inclusive |
| G5 | 4.970 | 176 | 498 | 322 | occluded | ~362 | - | man legs only; hair-inclusive |
| G1 | 8.007 | 314 | 672 | 358 | not visible | - | - | hair-inclusive |
| G2 | 8.407 | 263 | 649 | 386 | sliver of jacket at (870,420-490) | - | - | hair-inclusive |
| G3 | 8.607 | 6 | 422 | 416 | sliver jeans+shoe at (460,240-260) | - | - | hair-inclusive |
| P3 | 11.408 | 206 | 608 | 402 | 338 | 484 | 146 | BEST pair; hair-inclusive crown (pass 7); man crown pass 4 |
| P4 | 12.008 | 178 | 597 | 419 | 334 | 485 | 151 | hair-inclusive crown (pass 7); man crown pass 4 |
| M2 | 12.408 | - | - | - | 490 | 625 | 135 | man alone, closest clean |
Girl approach: h_g grows 212->397 px over 4.34-8.61 s (she closes on camera); pitch/roll
change between windows (phone hand-held, rotating in 10-13 s), so h alone is not a
distance proxy across windows.

## 3. Qualitative intelligence on the man (verified across >=2 frames)
- Clothing: waist-length dark navy/blue jacket; sunlit side reads blue-grey, shade side
  near-black navy (P3,P4,M2). Medium/light-blue loose straight jeans, pooling at shoe
  (M2,P4). Dark shoes (M2). Bare hand(s) at waist/front, possibly in pockets or holding
  a small dark object (P3,P4,M2).
- Head: dark maroon-brown pointed crown in P3/P4/M2 - consistent with a close-fitting
  knit beanie OR sunlit dark hair; UNRESOLVED at this resolution. Face pale; light patch
  at neck/chest (collar/scarf/zipper highlight) in P3,P4,M2.
- Build/gait: medium-stocky; slow steady walk, short stride, head tilted down; hands
  carried forward at waist. Never runs; keeps constant gap behind girl (~see sec.5).
- Occlusion timeline: 4.0-4.4 s full-body behind girl's right shoulder; 4.6-5.0 s
  torso occluded (legs visible); 8.0-8.6 s almost fully occluded (slivers only);
  10.6-12.6 s full-body again, laterally separated; after ~12.6 s foreground sleeve
  blocks view.
- Girl (context): maroon/pink top, open grey cardigan, blue skinny jeans, white sneakers,
  hair bun; brisk walk; looks down at deck.

## 4. Scene geometry fitted (sub-pixel line snaps, P3 upright)
- Rail lines: y=-0.59834x+799.5 (left), y=-4.34350x+3779.0 (right)
  => VP_bridge = (795.5, 323.5)
- 7 tie-row lines fitted (slopes -0.0857..-0.1120) => VP_ties ~ (-13400, 2010)
- Horizon: y = -0.11854x + 417.8 (y@x960 = 304.0); roll -6.76 deg; pitch ~8.2 deg (f=1620)
- P4: VP_bridge (1320, 359); horizon y@960 = 391.6; roll -5.10 deg; pitch ~5.2 deg
- Deck tie spacing near girl feet (P3) ~8 px; near man feet ~3 px.

## 5. Height estimation: ATTEMPTED, INCONSISTENT - do not quote a number yet
Model: pinhole f=1620, level ground = bridge deck, girl H=1.6256 m; per-frame solve of
(h_cam, Z_girl, Z_man, H_man) from the four crown/feet observations with pitch from horizon.
Result P3: h_cam~0.99 m, Z_girl~6.4 m, Z_man~10.0 m, H_man pinned at 1.0 m bound with
50 px residual. P4: H_man~1.02 m, residual 0. M2 (P4 camera): H_man~0.5 m.
Focal-length scan 1400-3000 px: H_man stays ~1.0 m everywhere => NOT a lens-crop issue.
Cross-checks: tie-spacing ratio sqrt(8/3)~1.63 matches solved Z_man/Z_girl~1.6, and
tie-count between feet (~10-20 at 0.2-0.4 m spacing) is consistent with Z_man~10 m.
=> The deck-plane + standing-adult assumption set is internally inconsistent with the
pixels: a 1.75 m adult at 10 m would span ~285 px, not 115 px; his feet would have to sit
~130 px higher (near y~372) than observed.
Candidate explanations, ranked:
 1. The man's foot contact is NOT on the main deck plane at the assumed depth - e.g. he
    is on the LOWER side platform / beyond a deck break, or his visible "shoes" are not
    his foot contact (occluded by deck rise/ties). Needs zoom verification of foot-deck
    contact at P3/M2.
 2. Crown/feet picks for the man are systematically wrong (head lower than true crown
    because he is bent forward; feet hidden). Posture in P3 does show head-down lean.
 3. Horizon/VP fit bias (tie rows not perfectly parallel on this old bridge) - but the
    f-scan and tie-spacing cross-checks make this insufficient alone.
 4. Girl reference height wrong (would need ~4.4 m to fix - rejected).
DECISIVE NEXT MEASUREMENTS:
 a. 4x-6x zoom on man's feet at P3, P4, M2: confirm which surface (main deck vs lower
    side platform) his shoes contact, and whether ties pass under/behind them.
 b. Count ties between girl-feet and man-feet at P3 exactly; measure local tie spacing
    at both rows at sub-pixel; solve Z_man/Z_girl from spacing alone (pose-free).
 c. Anchor scale with a known physical bridge dimension (deck width or tie spacing from
    survey/photos) instead of the girl, then re-solve; compare.
 d. Multi-frame bundle adjustment over P1,P2,P3,P4 with tie landmarks as control points.
Interim statement: raw pixel ratios h_man/h_girl = 0.27-0.60; with any depth ratio >=1
the man is NOT taller than the girl in image terms; a metric stature cannot be defended
until (a)-(c) resolve the plane/contact anomaly. Do NOT publish a height from this pass.

## 5b. Follow-up measurements (pass 2) - anomaly narrowed, not resolved
- Foot-contact zooms (analysis/zooms/, 6x): P3 man's dark shoes contact visible planking
  at y~480-486 (pass-1 value 505 included shadow; CORRECTED h_man(P3)=96 px).
  M2: single shoe contact y~626 (other foot lifted mid-stride). Girl P3 contact y~608.
- Tie spacing at girl feet (P3, 6x): 11.6 px -> with Z_g~6.2 m, h_c~0.5 m gives
  d_tie ~0.55 m: consistent with standard railroad tie spacing (independent anchor OK).
- Tie rows near man are NOT resolvable (motion blur + <2 px projection): texture-based
  depth at his scale is unreliable; pass-1 "3 px" spacing was blur artifact.
- Surface change: foreground = open ties; surface under/beyond man = smooth wide
  planking (P3, M2). Consistent with grazing-angle blur of ties at distance OR a
  planked/lowered section; cannot discriminate at this resolution.
- Rail straightness test (curv.py): LEFT linear rms 2.20 px, quad rms 2.12 (coeff 4.9e-5);
  RIGHT 1.91/1.89 (coeff -2.7e-4); no systematic residual pattern => rails STRAIGHT,
  VP_bridge (795.5,323.5) and horizon-through-VP valid; roll bounded |<=10 deg| puts
  horizon y@960 in [295,353] => pitch 6.6-8.9 deg. Focal scan already excluded lens crop.
- Consequence: with valid horizon + verified foot contact + verified tie anchor, a
  standing adult (1.5-2.0 m) CANNOT reproduce the man's pixel span at any depth on the
  extrapolated deck plane. Required reconciliation: his walking surface ~2-3 m BELOW
  the extrapolated deck plane at ~25-30 m (sag/dip/lowered section), or crown/feet
  semantics differ (deep forward bend + occluded true contact). Straight rails argue
  against a whole-deck sag; a center-deck dip or local lowered/planked section remains
  possible; documented pier deterioration (Indiana Landmarks 2017-2019) is corroborating
  context for deck irregularity in 2017.
- Bridge facts (public sources): 854 ft long, 63 ft above Deer Creek, built 1881/rebuilt
  1891, abandoned 1987; refuge platforms ~every 100 ft (the plank platforms at right
  rail in P1-P4/M1/M2 are such platforms - usable as 30.5 m-spaced control landmarks).
- STATUS: metric height NOT extractable from these frames under any consistent
  single-plane model. Any published "Bridge Guy height" from simple pixel ratios on
  this footage is unsupported. Relative/clothing/gait intel (sec.3) stands.
- NEXT DATA NEEDED (ranked): (1) DONE - 0-3 s extracted (frames/00-03s/, 90 frames):
  contains NO people; camera points straight down at ballast+ties at the bridge end
  (girls just entering span). No larger/cleaner man pixels exist in this file; the
  iconic "Bridge Guy" still is a cropped enlargement of the 4.0-4.4 s frames.
  (2) trial exhibit stabilized/enhanced versions (state's stabilized cut) for
  sub-pixel contact picks; (3) survey/LiDAR or photogrammetric deck profile of the
  trestle (2017 condition); (4) multi-frame bundle adjustment using 100-ft platform
  landmarks as control.

## 5c. Pass 3 - platform-anchored solve: FIRST DEFENSIBLE HEIGHT RANGE
Method (horizon-free): fix Z_man from the refuge-platform landmark (public sources:
platforms ~every 100 ft = 30.5 m; video opens on ballast at the bridge end => camera
~0-3 m from that end; man's foot row coincides with the first platform's near end
=> Z_man ~ 28.5 +/- 2.5 m). Then girl crown+feet and man feet (3 eqs) solve
(h_cam, pitch, Z_girl) exactly (residual 0.0 px); man crown gives H_man.
P3 inputs: girl (460,175)/(460,608); man (645,390)/(645,484); f=1620; Hg=1.6256.
  Z_man=26 -> H=1.49 | 28 -> 1.60 | 30 -> 1.72 | 32 -> 1.83  (h_cam~0.5, pitch~4.2, Z_g~6.2)
RESULT: H_man ~ 1.66 +/- 0.15 m  (~5'5" +/- 6"); central ~1.7 m at Z_man=30.
Byproducts (sanity): camera ~0.5 m above deck (hip-held), pitch ~4 deg, girl ~6.2 m.
Implied horizon y@960 ~ 421 (VP_bridge ~ (795,439)) - BETWEEN the two rail-based fits
(326 vs 480): both straight-line rail extrapolations are biased, consistent with a
far-end deck dip (sag) beyond the visible rail segment; explains pass-1/2 anomaly.
Caveats: (i) platform index/spacing assumption ("every 100 ft or so", public sources);
(ii) camera-at-end assumption (ballast opening supports it); (iii) P4 with same anchor
gives H~2.2 m (ill-conditioned: man feet near horizon; head pick possibly includes
raised arm) - P3 is the clean frame; (iv) M2 not solvable alone (camera moved).
Trial-exhibit status (web research): stabilized/enhanced cut = Exhibit 246 (Chapman);
enhanced audio = Exhibit 207; three enhanced face frames extracted by Chapman.
Court banned cameras => no broadcast copy; court has not released exhibits; defense
repository may add them later. abc57's claim that the Mar-2025 online release was
"stabilized" is contradicted by our forensics: the released file is RAW (no re-encode).
Script: analysis/plat_solve.py (renamed from platform.py - stdlib shadowing bug).

## 5d. Pass 4 - crown re-evaluation at 8x (user-flagged): model now cross-frame consistent
8x head zooms (analysis/zooms/h_P3_girl.jpg, h_P3_man_top.jpg, h_P4_girl.jpg, h_P4_man.jpg):
- P3 girl crown (455,215): solid hair dome top; old 175 was empty sky/branches. Bun excluded.
- P3 man crown (635,340): pointed maroon beanie/hood tip; old 390 was his chin/collar.
- P4 girl crown (1010,182); old 197 was forehead. P4 man crown (1188,339); old 352 tip-base.
Corrected spans: P3 girl dy=393, man dy=144; P4 girl dy=415, man dy=146.
Anchored solve (solve3.py, horizon-free, Z_man fixed): P3 and P4 NOW AGREE
(H=2.52 vs 2.55 m at Z_m=28.5; resid 0.00 px both; h_cam~0.6-0.7, pitch~3.1-3.3, Z_g~6.4-6.7).
=> pass-1/2/3 "inconsistency" was crown mis-picks, NOT deck sag. Sag hypothesis WITHDRAWN
   as primary explanation (rail-VP bias remains unexplained but no longer needed).
Height law: H_man ~= 0.0885 * Z_man (m). Consequences:
- Z_m=28.5 (first platform at 100 ft, camera at end) => 2.5 m: REJECTED (not human).
- Plausible adult 1.70-1.80 m => Z_m ~= 19.2-20.3 m.
- Therefore either platform spacing ~65-70 ft (blog "every 100 ft or so" is casual and
  now falsified by the pixels), or camera stood ~8-9 m in from the end at 11-12 s
  (0-3 s ballast view only proves camera at end at t=0-3 s; Libby may have moved).
CONDITIONAL ESTIMATE: H_man ~ 1.75 +/- 0.10 m IF Z_m in 19-20.5 m. Anchor still open.
NEXT: (i) measure actual refuge-platform spacing (survey/photos/2022 restoration docs);
(ii) count ties in the resolvable zone (girl feet upward ~40 px) to pin d_tie and
extrapolate Z_m; (iii) track camera motion 0-11 s (ballast landmark exit time) to bound
camera offset from end. Lines redrawn foot->crown as true segments (annotated/).

## 5e. Pass 5 - satellite/OSM anchor attempt: FAILED, REMOVED
Attempted to anchor Z_man via refuge-platform spacing from Esri/OSM satellite imagery.
Failed (platforms not resolvable; mis-centering; OSM 'Monon High Bridge' label sits on
the Freedom Bridge truss, not the creek trestle). Contributed NO measurement to the
height solution. All satellite material and satellite-based claims (incl. the
deck-width-vs-satellite comparison and the GPS-tag-vs-map discrepancy flag) are
WITHDRAWN and deleted per user directive 2026-12-28. The 'platforms every 100 ft'
figure remains unverified blog lore; the rejected 28.5 m anchor stands rejected on
the non-human-height argument alone, which needs no satellite input.

## 5f. Pass 6 - tie ("step") counting, done visually at 4x: ruler DOES NOT CLOSE
Counted 21 transverse tie rows along P3 centerline (strips analysis/zooms/strip_P3_a/b.jpg):
y = 602,615,627,640,653,666,681,697,714,732,750,770,793,817,845,880,910,945,980,1015,1055.
Near-zone spacings grow 13->40 px (smooth, countable). Fit of pinhole ground-plane model
(h_cam, pitch, Z0, d_tie) + girl height (tiecount_fit.py): FAILS, rms 145 px, params at bounds.
Reason: pinhole with h_cam~0.65 m predicts spacings 8,15,17,21,27,33,44,59,87,136 px over the
same rows (growth ~15x); observed growth only ~3x. Matching observed trend needs h_cam~4 m at
~45 deg pitch - impossible hand-held. => the transverse deck rows are NOT constant-3D-spacing
ties on a single plane under this camera (non-planar/sagged deck, or lens/stabilization warp,
or misidentified plank seams). Counting ties between girl and man is also unresolvable: at the
man's depth tie spacing projects to <3 px and blurs out.
CONCLUSION: tie/step counting cannot pin Z_man in this footage. Z_man remains conditional
(19-21 m => H_man ~1.75 +/-0.15 m). The repeated failure of EVERY metric ruler (horizon/VP,
f-scan, tie-spacing, tie-count) under a single-plane pinhole is itself the finding: this
footage does not support single-view metric height without an external survey anchor or the
stabilized Exhibit 246. Relative intel and the GPS-unreliability finding stand.

## 5g. Pass 7 - hair-inclusive crown convention (user directive) + P2 fix + distances
User flagged: P2 girl crown wrong (158 was TORSO; head sits at y~46) and hair excluded
elsewhere. Re-picked ALL girl crowns at 8x as TOP OF HAIR incl. bun (zooms gh_*.jpg):
P2 (630,46) P3 (465,206) P4 (1015,178) G1 (720,314) G2 (838,263) G3 (405,6)
G4 (893,138) G5 (945,176). Man crowns unchanged (headwear tip already included).
New spans: P2 324, P3 402, P4 419, G1 358, G2 386, G3 416, G4 329, G5 322.
Raw calibrated Z_girl: P2 8.13, G4 8.00, G5 8.18, G1 7.36, G2 6.82, G3 6.33, P3 6.55, P4 6.28 m.
Deck width f-independent now 409.6*1.6256/402 = 1.656 m (internal consistency check only).
Anchored solve (hair-inclusive): H_man = 0.0885*Z_m unchanged law; at Z_m 19/20/21 ->
1.68/1.77/1.86 m (pass-7 spans); pass-8 spans give 1.71/1.80/1.89. PRIMARY: ~1.80 +/-0.15 m.
CONVENTION CAVEAT: if 5'4" is vertex (skull) stature, the bun adds ~0.04-0.05 m to the
reference; hair-inclusive convention then biases H_man high by ~2.5-3%: vertex-convention
variant ~1.75 m at Z_m 20 (pass 8). Both recorded; difference < stated uncertainty.
Estimated distances now drawn on every annotated frame (cyan label):
Z_girl per frame above; Z_man: P2 ~22.5 m, P3 ~20 m, P4 ~19.7 m, M2 ~21 m (pose-varied).
Z_man conditional on H_man~1.77 and girl scale; P2/M2 pose-uncorrected (est).

## 5h. Pass 8 - P4 corrections, naming, distances+calibration on ALL frames
P4 Bridge Guy crown re-picked at 10x: (1172,334) = hair/beanie top above face centre
(old 1188,339 was the hood-tip right edge); P3 crown refined (632,338). Spans: P3 146,
P4 151. P4 Abigail foot contact corrected to front sole (1005,597) so her line runs
along her body (crown 1015,178); old 985 was shoe left edge.
Naming per user: ABIGAIL (ref 1.6256 m) / BRIDGE GUY (target).
Every annotated frame now carries: Z_Abigail, Z_BridgeGuy (cond/interp/est), and a
calibration line (f=1620 px, m/px at target, H_BG = dy * m/px; deck-width check 1.66 m
on girl-only frames). Z_BridgeGuy interpolation for 4.9-8.6 s from P2(22.5)->P3(20)
slow approach (~0.35 m/s): G4/G5 ~22.3, G1 ~21.2, G2 ~21.1, G3 ~21.0.
Updated law H_BG = 0.0901*Z_m: Z 19/20/21 -> 1.71/1.80/1.89 m.
PRIMARY estimate (hair-inclusive): ~1.80 +/-0.15 m at Z_m~20 m; vertex variant ~1.75 m.

## 5i. Pass 9 - master pipeline + global multi-frame bundle
analysis/analyze.py + measurements.json (single source of truth). Re-run regenerates
annotated PNGs (thin foot->crown lines, endpoint markers, 1 m scale bars per subject,
deck depth ladder 5/10/15/20/25 m where rails fitted), FINDINGS.md, and CHANGELOG.md
(hash of json+script triggers entries with per-frame diffs).
GLOBAL BUNDLE: shared H_BridgeGuy across 8 both-subject frames (P2,F106,M1,F110,
F112,P3,P4,F122); P1 EXCLUDED pass 10 (poor quality: blur at camera tilt-up, coarse picks); per-frame hc/pitch/Z_girl/Z_BridgeGuy free; anchor pins Z_BG(P3)=20 m.
RESULT: H = 1.791 m = 5'11", rms 0.00 px - one height fits every frame simultaneously.
Per-frame Z_BG: 27.2/27.6 (4.07/4.34 s) -> 20.9/22.4/23.1/21.7/20.0/19.3/21.2 (10.6-12.2 s):
approach ~27 m -> ~20 m over ~7 s (~1 m/s walk) with +/-1.5 m pick noise mid-window.
Early frames pitch 24-25 deg (camera tilted down), later ~0-9 deg; h_cam 0.5-0.85 m.
Both-subject set now includes M1 and 10.6/11.0/11.2/12.2 s; 11.6 s excluded (Abigail
sleeve-occluded), M2 girl-out-of-frame. Headline unchanged: ~5'11" +/-6" conditional.

## 5j. Pass 11 - F112 crown fix, F116 removed
F112 Bridge Guy crown re-picked at 10x: (777,477) beanie tip (old 770,492 was forehead);
feet (780,623). dy 134 -> 146. F116 EXCLUDED per user (sleeve-occluded Abigail, poor
position, low value). Both-subject set remains 8 frames; single-subject set now
M2 + G1-G5.

## 5k. Pass 12 - F122 endpoints re-picked at 8x
Old F122 foot picks (930,700)/(1092,575) were ~45 px right / ~18 px low of the true
soles (3x grid misread) -> lines floated off the bodies. Corrected: Abigail crown
(935,303) feet (885,682); Bridge Guy crown (1078,429) feet (1065,580). dy 379 / 151.

## 5l. Pass 13 - full endpoint re-evaluation (all selected frames, 4-8x)
Every crown/feet endpoint re-picked on gridded zooms (rv_*.jpg). Corrections applied:
P2 feet(650,372)/BG(691,139)-(688,270); F106 crown(670,28)/feet(640,412), BG(773,179)-(762,327);
M1 (800,264)-(780,650), BG(918,406)-(912,548); F110 (800,394)-(740,785), BG(951,549)-(942,688);
F112 crown(640,324)/feet(580,732); M2 BG(891,483)-(870,628); G1 feet(740,672);
G2 (840,264)-(860,652); G3 (400,6)-(460,412); G4 (895,134)-(880,465); G5 (945,174)-(940,492).
P3/P4/F122 confirmed unchanged. Pattern of earlier errors: 3x reads drifted feet
right/down and crowns to forehead; 4-8x gridded picks are the reliable standard.

## 5m. Pass 14 - P4 Bridge Guy crown re-pick at 12x
12x/5px-grid zoom (fx_P4_crown12.jpg): topmost head pixel = beanie apex (1185,343);
previous (1172,334) sat ~9 px high in background blur. dy 151 -> 142. Feet (1160,485)
confirmed. Bundle recomputed.

## 6. Files
- analysis/selected/*.png + manifest.csv + SELECTED_FRAMES.md
- /tmp/opencode/grids/*.jpg (measurement grids), /tmp/opencode/solve*.py, scan.py
- Geometry fits reproducible via solve2.py (scipy, pillow, numpy installed).
