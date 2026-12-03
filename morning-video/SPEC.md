# SPEC — "6:45" (morning routine → 9:14 hook)

## Goal / output

A 23-second kinetic-type short from the supplied script: a dull morning that stops
being dull at 9:14 a.m. Eastern. 1920×1080 · 30 fps · 690 frames · H.264/AAC.
Built with hyperframes in this repo, same pipeline as `light-video/` (Oswald caps,
flat illustration, six bundled SFX, a locally composed bed — no voice, no network).

## Script (verbatim, ends where the client's script ends)

> Let's back up. 6:45 a.m. Alarm goes off. Same as always. You hit snooze, then
> hit it again, then lie there doing the math on how many minutes of sleep you can
> steal before your body physically revolts. Kitchen. Coffee maker. You scroll your
> phone while it brews. Nothing interesting. Nothing ever is. Except today. At
> 9:14 a.m. Eastern,

The trailing comma is the point: the film ends on the hook, hard, last frame held.

## Look

- **Two worlds, one hard cut at 12.5 s** (bar-aligned with the bed's 96 BPM grid):
  - **Bedroom (0–12.5)** — pre-dawn. Wall `#2E3A4E`, floor `#242E3E`, window sky
    `#1C2433`, frame `#5A6B85`, bedding `#DCE3EC`/`#B9C4D4`, skin `#E8B48C`,
    LED `#FF6B4A` on `#1A1A22`. Text: `#FFF4E2`, accent `#FF6B4A`.
  - **Kitchen (12.5–23.0)** — warm day. Wall `#F0D6A6`, counter `#B57A44`/`#8A5730`
    (same family as `light-video`), coffee maker `#2E2E36`, glass `#DCE9F2`,
    coffee `#5A3A22`, clock face `#FFF7EA`, feed bars `#C9C4BA`. Text: `#3A2A1D`,
    accent `#D8382A`.
- Type: Oswald (FilmDisplay) — 140 px for `6:45 A.M.`, 96 px hooks, 72 px lines,
  60 px for the four-line math stack, 88 px for the final line. Title-safe
  x 192–1728, y 108–994. Placement varies per beat — nothing default-centred.
- No glow/bloom, no particles, no gradients, no HUD, no logo, no second camera
  move. Each scene is drawn for the full frame (camera scale 1, static); all
  motion is object motion, plus one hard cut.

## Beats (absolute seconds)

| t | text | picture / action |
|---|------|------------------|
| 0.00 | — | bedroom established: nightstand, digital clock reading 6:45, phone, sleeper |
| 0.35–1.90 | **LET'S BACK UP.** | whoosh; clock digits glitch once |
| 1.90–3.05 | **6:45 A.M.** | alarm: clock shakes, phone screen lights (ping) |
| 3.05–3.95 | **ALARM GOES OFF.** | clock vibrate continues |
| 3.95–4.65 | **SAME AS ALWAYS.** | settles |
| 4.65–5.75 | **YOU HIT SNOOZE.** | tap 1: screen pulse, clock flips **6:45→6:54** (ping) |
| 5.75–6.95 | **THEN HIT IT AGAIN.** | tap 2: flips **6:54→7:03** (ping) |
| 6.95–12.50 | 4-line stack: *then lie there doing the math / on how many minutes of sleep / you can steal / before your body physically revolts* | lines blur in at 6.95 / 8.30 / 9.70 / 10.90; thought-numbers (9 MIN, 14 MIN, 6 MIN, 11 MIN, 3 MIN) drift up and fade, 7.2–11.8 |
| 12.50 | — | **hard cut** (whoosh): kitchen — coffee maker dripping, carafe filling |
| 12.50–13.35 | **KITCHEN.** | drip |
| 13.35–14.45 | **COFFEE MAKER.** | carafe rises |
| 14.45–16.90 | **YOU SCROLL YOUR PHONE WHILE IT BREWS.** | feed bars scroll up (one long tween, no loop) |
| 16.90–18.15 | **NOTHING INTERESTING.** | world desaturates to 0.55 |
| 18.15–19.55 | **NOTHING EVER IS.** | scrolling still drags |
| 19.55–20.70 | **EXCEPT TODAY.** | scroll STOPS dead, colour snaps back, chime; kitchen clock hands start to move |
| 20.70–23.00 | **AT 9:14 A.M. EASTERN,** | hands sweep 7:10 → 9:14 (minute hand ≈744°); riser builds; impact at 22.5; hold to last frame |

## Sound (all local, bundled SFX only + composed bed)

whoosh-short 0.20 (rewind) · ping 1.60 (alarm, peak 1.91) · ping 4.34 (tap 1) ·
ping 5.44 (tap 2) · whoosh 12.35 (cut) · chime 19.40 (the turn) · riser
start 19.90 media-start 0.8 dur 2.6 (crest lands 22.5) · impact 22.40 (peak 22.50).
Lanes 3/4 alternating so overlapping clips never share a lane.
Bed: `tools/make-bed.py` → `assets/music/morning.wav` — 96 BPM, Am–F–Dm–E, a quiet
clock-tick on every beat from bar 3, resolution withheld (ends on the dominant,
unresolved — the cliffhanger's chord), fades baked, `data-volume 0.5` on lane 5.

## BANNED

Dark void ground with nothing in it; glow/bloom/flares; particles; gradients;
purple-blue synthwave; centred-by-default text; HUD/corner labels; logo; breathing
loops standing in for motion; a second camera move; text outside x 192–1728 /
y 108–994; any frame that is empty or black (the dawn room is dark but always
populated — clock, bed, window are visible from frame 0).

## QA timecodes

t=0.0 room + clock 6:45 visible, never black · t=2.5 alarm beat, LED shaking ·
t=5.2 clock reads 6:54 · t=7.0 math stack line 1 + first thought-number ·
t=12.5 cut lands on the kitchen, warm and bright · t=16.0 feed scrolling, line 3 ·
t=18.5 desaturated, "nothing ever is" · t=20.0 colour back, hands moving ·
t=22.6 clock near 9:14, final line held, impact ringing · t=23.0 last frame = hook.
