# FINDINGS (auto-generated 2026-12-28T20:33:37; measurements.json sha 9babd084f1b4)

Calibration: iPhone 6s rear iSight, 1080p30, f=4.15mm, sensor width 4.919mm; f=1619.8 px; convention: hair-inclusive (top of hair incl. bun); vertex variant ~ -0.05 m.
Anchor: Z_BridgeGuy(P3)=20.0 m (19.0-21.0); status: CONDITIONAL - depth anchor open (platform spacing unverified).
REJECTED anchor: Z=28.5 m (blog 'platforms every 100 ft' + camera-at-end) -> 2.57 m: non-human.

## Global bundle (shared H, per-frame pose+depth): H_BridgeGuy = 1.791 m = 5'11"; rms 0.00px

| frame | t(s) | Abigail dy | BG dy | Z_Abigail | Z_BridgeGuy | pitch deg | h_cam m | quality |
|---|---|---|---|---|---|---|---|---|
| P2 | 4.337 | 326 | 131 | 9.80 m / 32'02" | 26.96 m / 88'06" | 24.9 | 0.84 | ABIGAIL:fine; BRIDGE GUY:fine |
| F106 | 10.608 | 384 | 148 | 7.11 m / 23'04" | 20.22 m / 66'04" | 9.1 | 0.57 | ABIGAIL:coarse-crown-cut; BRIDGE GUY:fine |
| M1 | 10.808 | 386 | 142 | 6.84 m / 22'05" | 20.46 m / 67'02" | 1.5 | 0.65 | ABIGAIL:fine; BRIDGE GUY:fine |
| F110 | 11.008 | 391 | 139 | 6.73 m / 22'01" | 20.92 m / 68'08" | -3.6 | 0.59 | ABIGAIL:fine; BRIDGE GUY:fine |
| F112 | 11.208 | 408 | 146 | 6.45 m / 21'02" | 19.87 m / 65'02" | -1.1 | 0.64 | ABIGAIL:fine; BRIDGE GUY:fine |
| P3 | 11.408 | 402 | 146 | 6.59 m / 21'08" | 20.00 m / 65'07" | 4.1 | 0.76 | ABIGAIL:fine; BRIDGE GUY:fine |
| P4 | 12.008 | 419 | 142 | 6.33 m / 20'09" | 20.56 m / 67'05" | 3.7 | 0.64 | ABIGAIL:fine; BRIDGE GUY:fine |
| F122 | 12.208 | 379 | 151 | 6.95 m / 22'10" | 19.22 m / 63'01" | 0.6 | 0.69 | ABIGAIL:fine; BRIDGE GUY:fine |

## Single-subject frames

| frame | t(s) | subject dy | Z | note |
|---|---|---|---|---|
| M2 | 12.408 | BG 145 | 20.01 m / 65'08" | BRIDGE GUY:fine |
| G1 | 8.007 | Abigail 358 | 7.36 m / 24'02" | ABIGAIL:fine |
| G2 | 8.407 | Abigail 388 | 6.79 m / 22'03" | ABIGAIL:fine |
| G3 | 8.607 | Abigail 406 | 6.49 m / 21'03" | ABIGAIL:fine |
| G4 | 4.870 | Abigail 331 | 7.96 m / 26'01" | ABIGAIL:fine |
| G5 | 4.970 | Abigail 318 | 8.28 m / 27'02" | ABIGAIL:fine |

## Headline
H_BridgeGuy = 1.79 m (5'11") shared across 8 both-subject frames; Z_BridgeGuy approach 19.2-27.0 m. CONDITIONAL on anchor; vertex-convention ~ 1.74 m (5'09").

Distance guides: per-subject 1 m scale bar; deck depth ladder 5/10/15/20/25 m on P3/P4 (rail geometry).
