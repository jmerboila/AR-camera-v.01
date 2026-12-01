# Handoff — AR Snack Poster (repo: AR-camera-v.01)
Updated: 2026-12-01

## Goal
Free WebAR for an OOH snack poster: the printed poster is a teaser ("DON'T LOOK."); scanning the QR code and pointing a phone at the poster plays the full animated ad on top of it. This is the practice version with a made-up brand (Flare Bites chili-lime crisps). Next: the real projects.

## Done
- Teaser art: `assets/teaser_print.png` (2400x3600, 24x36 in @100ppi); tracking image `assets/target.png` (1000x1500).
- Animated ad: `assets/ad.mp4` (8 s, 720x1080, 2:3 to match the poster, H.264, 1.4 MB).
- Tracking file: `assets/targets.mind`, compiled from `target.png` using `src/compile.html`.
- AR page: `ar.html` (MindAR 1.2.5 + A-Frame 1.5.0). If the camera fails, it shows the ad as a plain video.
- Simulated 9:16 demo: `assets/demo_simulated.mp4` (a mock-up, not a camera recording).
- Published 2026-12-01: repo https://github.com/jmerboila/AR-camera-v.01 (public), live at https://jmerboila.github.io/AR-camera-v.01/ar.html. The poster's QR code points there. `src/test_ar.html` is not published (.gitignore).
- Phone test PASSED 2026-12-01: the user's phone scanned the QR, tracked `target.png` on the PC screen, and played the ad.
- 3D test 2026-12-01: `ar3d.html` adds `assets/bag3d.glb` (122 KB, animated bag + 14 chips, built headless by `src/3d/make_glb.py` in Blender 5.3) on top of the video, played by aframe-extras 7.2.0 `animation-mixer`. Passed in Chrome with the fake camera (`src/test_ar3d.html`, not published). Live at https://jmerboila.github.io/AR-camera-v.01/ar3d.html. Not tested on a phone yet. Known look issue: the 3D bag overlaps the 2D bag in the video.
- SFX 2026-12-01: `src/add_sfx.py` mixes Adobe Audition SFX (royalty-free; license in `C:\dev\SFX\SFX Library\LICENSES.md`) into `assets/ad.mp4`: sizzle bed, whoosh, bass hit, crunch, 2 punches, bell. The silent original is kept locally as `assets/_ad_silent.mp4` (gitignored). Viewers tap "Tap for sound". A person has not listened to it yet.
- 3D on QR page 2026-12-01: the user's phone test showed 2D (the QR opens `ar.html`) and shaking. Now `ar.html` = 3D version (same as `ar3d.html`): `assets/ad_3d.mp4` (ad without the flat bag/chips, made with `python src/make_ad.py --no-bag` then `python src/add_sfx.py ad_3d.mp4`) + `bag3d.glb`, plus MindAR smoothing `filterMinCF: 0.0001; filterBeta: 0.001`. The fallback video is still the full `ad.mp4`. The old 2D page is `ar2d.html`. Passed the fake-camera test in Chrome. Not re-tested on a phone yet.
- Still 3D 2026-12-01: the user asked for no movement, only 3D depth when the phone moves. The bag now rises once (1.5 s), turns -15°, then holds; it is thicker (0.2 deep). The 14 chips burst out and freeze at depths 0.1–0.75 in front of the poster. `animation-mixer="clip: *; loop: once; clampWhenFinished: true"`. Fake-camera test: 0 movement after the intro. Not re-tested on a phone yet.
- Back to 2D 2026-12-01: the user found 3D "not that good". `ar.html` (the QR target) is the 2D page again (same as `ar2d.html`, full `ad.mp4` with SFX) and keeps the anti-shake smoothing. 3D stays at `ar3d.html`. 3D improvements are listed in `C:\dev\AR\TODO.md`.
- 2026-12-01: moved the folder from `C:\dev\AR Snack Poster` to `C:\dev\AR\AR Snack Poster`. The git remote is unchanged.

## In progress (where it stopped)
- Nothing open. The practice build is done. The local server and tunnel are stopped.

## Next steps
1. See the master to-do list `C:\dev\AR\TODO.md`.
2. Start the real projects: get the real product/brand, the poster size, and the InDesign file from the user.
2. For each real project, copy this folder as a template (new repo, for example AR-camera-v.02), swap in the real art and ad, put the new URL in the QR code, compile `targets.mind` again, and push.
3. Test on both iPhone and Android with an A3/A4 matte test print before final printing.

## Decisions & gotchas
- WebAR, not an AR app: an app download loses most people. Hosting is free on GitHub Pages (HTTPS, which phone cameras need).
- The teaser cannot be blank. Trackers need detail everywhere, so it is a busy pattern with one hook line.
- Any change to the poster art (including a new QR code) means `targets.mind` must be compiled again.
- MindAR's compiler must be loaded as an ES module (`await import(...)`); a plain `<script>` tag gives "MINDAR undefined".
- The in-app browser blocks the camera. Use Claude in Chrome (fake camera: `src/test_ar.html`) or a phone.
- The localhost.run tunnel was slow and needed `serve.py` to listen on ::1 too. Use GitHub Pages instead.
- Repo names cannot contain spaces: "AR camera v.01" became `AR-camera-v.01`.
- Print on matte stock, because gloss glare breaks tracking.

## Key files
- `C:\dev\AR\AR Snack Poster\ar.html` — the live AR page
- `C:\dev\AR\AR Snack Poster\src\make_teaser.py`, `make_ad.py`, `art.py` — re-make the art and the video
- `C:\dev\AR\AR Snack Poster\src\compile.html` + `serve.py` — compile `targets.mind` locally
- `C:\dev\AR\AR Snack Poster\src\test_ar.html` — fake-camera test page (testing only, do not publish)
- `C:\dev\AR\AR Snack Poster\README.md` — full step-by-step method
- `C:\dev\AR` — parent folder; also holds the parked AR business card project (same tech stack)
