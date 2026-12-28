# "Bridge Guy" video — Delphi murders case (State of Indiana v. Richard Allen)

Acquired: 2026-12-28, for investigative research.

## The file that matters

**`67d1fb2d47a8a.MOV`** — the full, raw, unedited 43-second video extracted
directly from Liberty German's iPhone 6s by ISP Sgt. Brian Bunner on
Feb 15, 2017. This is the original file, not a re-encode.

- Size: 84,537,232 bytes
- SHA-256: `497154784f0f34f3274e7d88fa61bd34e8e3abfe5d41a7ce39557c582faeb811`
- Container: Apple QuickTime (`ftyp qt  `), moov at end (no fast-start)
- Video: H.264 High Profile, 1920x1080, 29.97 fps, ~15.51 Mbps, -90° rotation (portrait)
- Audio: AAC-LC mono, 44.1 kHz, ~88 kbps
- Creation time: 2017-02-13T19:13:52Z (2:13 p.m. EST)
- Device metadata: Apple iPhone 6s, iOS 10.2, Core Media handlers (no third-party editor markers)
- GPS (ISO 6709): +40.5819-086.6665+180.315/ — Monon High Bridge area, Delphi, IN
- Two Apple `mebx` metadata tracks present
- Full-file decode check (ffmpeg 8.1.4): zero errors
- ffprobe output saved alongside: `67d1fb2d47a8a.MOV.ffprobe.json`

All parameters match the forensic analysis published by the defense at
https://rickallenjustice.com/transparency/ (FFprobe / mp4info / mp4dump / ExifTool).

## Source chain

1. Recorded Feb 13, 2017 ~2:13 p.m. on Libby German's iPhone 6s; last video on the phone.
2. Extracted Feb 15, 2017 by Sgt. Brian Bunner (DHS/Indiana State Police).
3. Released to the public Mar 12, 2025 by Richard Allen's defense team via
   https://rickallenjustice.com/transparency/ ("Justice for Rick Allen").
4. File hosted at:
   https://storage.googleapis.com/ra-justice-user-uploads/67d1fb2d47a8a.MOV
   (signed URLs expired; bucket no longer public — returns 403 as of 2026-12-28).
5. Downloaded from the Internet Archive Wayback Machine capture of that exact
   object, made 2025-03-13 00:09:16 UTC (HTTP 200, full file):
   https://web.archive.org/web/20250313000916/https://storage.googleapis.com/ra-justice-user-uploads/67d1fb2d47a8a.MOV
   Retrieved via parallel HTTP range requests against the `id_` (raw) playback URL.
6. Cross-check: the Substack upload behind the article
   https://www.basedinlafayette.com/p/extended-bridge-guy-video-evidence
   (upload id 08427c36-4f6b-4ced-ba53-43442c100b8e, name
   "down the hill libby phone video.mov") reports primary_file_size = 84,537,232 —
   identical to this file. Same source file.

Note: the Wayback capture's original signed URL (Expires=1741827991) is preserved
in the timemap; the archived bytes are served by the Wayback Machine independently
of the expired signature.

## Other copies in this folder (re-encodes, kept for reference)

| File | Source | Notes |
|---|---|---|
| `bridge-guy_extended_1080p_substack.mp4` (48,085,136 B) | Substack/Mux "high" static rendition of the article's embedded video | 1080x1920, H.264 ~8.7 Mbps, audio upmixed to stereo 48 kHz. Best quality publicly served by the article page. SHA-256: `4b15f8dabc5a0b396aae7d4419987df191f8e3cbbb1a578b9cdba07a8d41730b` |
| `bridge-guy_43s_rickallenjustice.mp4` (56,851,505 B) | https://rickallenjustice.com/videos/bridge-guy-43-second-video.mp4 | "Compressed-for-web" copy: coded 1080x720 anamorphic (SAR 3:8, displays 9:16), ~10.3 Mbps, mono 44.1 kHz. SHA-256: `f580078bac0a6782b3d764569312e93034da254234d8f097bdc3bec34c5e0939` |

## Case context (as of acquisition date)

- Richard Allen convicted Nov 2024 of the Feb 13, 2017 murders of Abby Williams
  (13) and Libby German (14); sentenced to 130 years.
- The "Bridge Guy" video and the "Guys ... down the hill" audio were central
  prosecution exhibits; this extended 43-second version was first shown publicly
  at trial (Oct 2024, Day 4) and released online Mar 12, 2025.
- Dec 18, 2026: Indiana Court of Appeals reversed the convictions (2-1) and
  remanded for a new trial (solitary-confinement confessions inadmissible;
  third-party suspect evidence and defense firearms expert improperly excluded).
  Opinion: https://rickallenjustice.com/content/richard-allen-court-of-appeals-opinion-2026-12-18.pdf
