# Handoff — AR Snack Poster
Updated: 2026-12-01 (moved to C:devARAR Snack Poster)

## Goal
Free WebAR for an OOH snack poster: the printed poster is a teaser ("DON'T LOOK."); scanning the QR code and pointing a phone at the poster plays the full animated ad on top of it. Brand is made up: Flare Bites chili-lime crisps.

## Done this session
- Teaser art: `assets/teaser_print.png` (2400x3600, 24x36 in @100ppi); tracking image `assets/target.png` (1000x1500).
- Animated ad: `assets/ad.mp4` (8 s, 720x1080, 2:3 so it matches the poster exactly, H.264, 1.4 MB).
- Tracking file: `assets/targets.mind`, compiled from `target.png` using `src/compile.html`.
- AR page: `ar.html` (MindAR 1.2.5 + A-Frame 1.5.0). If the camera fails, it shows the ad as a plain video.
- Simulated 9:16 demo: `assets/demo_simulated.mp4` (a mock-up, not a camera recording).
- Tested 2026-11-30 in Chrome with a fake camera (`src/test_ar.html`): tracking found the poster and the ad lined up with it.
- Guide: `README.md`.

## In progress (where it stopped)
- Published 2026-12-01: repo https://github.com/jmerboila/AR-camera-v.01 (public), live at https://jmerboila.github.io/AR-camera-v.01/ar.html. The QR code on the poster points to this link, and `targets.mind` was compiled again to match. `src/test_ar.html` is not published (.gitignore).
- Phone test PASSED 2026-12-01: user's phone scanned the QR, tracked target.png on the PC screen, and played the ad.

## Next steps
1. Test on the other phone type (iPhone or Android, whichever was not used) with an A3/A4 matte test print.
2. User tests a real iPhone and a real Android phone with an A3/A4 matte test print.
3. User builds the final teaser in InDesign and the final ad in After Effects (same 2:3 frame), then runs `python src/make_teaser.py https://jmerboila.github.io/AR-camera-v.01/ar.html`, compiles again with `python src/serve.py` + `http://localhost:8800/src/compile.html`, and pushes.

## Decisions & gotchas
- The local tunnel (localhost.run) worked only after `serve.py` listened on ::1 too, and it was slow. Use GitHub Pages instead.
- WebAR, not an AR app: an app download loses most people.
- The teaser cannot be blank. Trackers need detail everywhere, so it is a busy pattern with one hook line.
- Any change to the poster art (including a new QR code) means `targets.mind` must be compiled again.
- MindAR's compiler must be loaded as an ES module (`await import(...)`); a plain `<script>` tag gives "MINDAR undefined".
- In the fake-camera test the camera feed started paused and needed `play()`. Check that a real camera starts on its own.
- The in-app browser blocks the camera; use Claude in Chrome or a phone for AR tests.
- Print on matte stock, because gloss glare breaks tracking.

## Key files
- `C:\dev\AR Snack Poster\ar.html` — the live AR page
- `C:\dev\AR Snack Poster\src\make_teaser.py`, `make_ad.py`, `art.py` — re-make the art and the video
- `C:\dev\AR Snack Poster\src\compile.html` + `serve.py` — compile `targets.mind` locally
- `C:\dev\AR Snack Poster\src\test_ar.html` — fake-camera test page (testing only, do not publish)
- `C:\dev\AR` — the parked AR business card project, same tech stack
