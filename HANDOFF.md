# Handoff — AR Snack Poster
Updated: 2026-11-30 22:59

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
- Nothing is half-done. The test server has been stopped. The page is not published yet, and the QR code still points to `https://example.com/ar.html`.

## Next steps
1. With the user's OK, publish the folder to GitHub Pages (HTTPS is required for phone cameras).
2. Run `python src/make_teaser.py https://<published-url>/ar.html` to put the real URL in the QR code.
3. Run `python src/serve.py`, open `http://localhost:8800/src/compile.html`, wait for DONE (this re-makes `targets.mind`), then re-publish.
4. User tests on a real iPhone and an Android phone, using an A3/A4 matte test print.
5. User builds the final teaser in InDesign and the final ad in After Effects (same 2:3 frame), then repeat steps 2–3.

## Decisions & gotchas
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
