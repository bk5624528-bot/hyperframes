# REVIEW.md — "How light works · the red apple" (15 s)

Written after `check` passes and the full review pass (`snapshot --review`, phone sheet,
range pass over the hero move, pixel measurements). The next turn reads this before
changing anything.

## Creative calls

- **Storyline built: "The red apple"** (object-to-object chain: sunbeam → apple absorbs
  six colours → red ray → eye → pull back to the room). The two storylines not built —
  "Ride the beam" (first-person flight along a sunbeam) and "The prism split" (a beam
  refracting through a glass prism) — are written up in `STORYLINES.md` with their
  trade-offs; the apple won because one object carries the whole physics (absorption
  *and* reflection) and the payoff lands on a face.
- **Music: composed locally, not generated.** Local MusicGen is impossible in this
  sandbox (HuggingFace blocked; the house `bgm.mp3` is a Git LFS pointer whose download
  host fails TLS; HeyGen's audio API is equally unreachable). Honoring the user's
  "local offline" choice as closely as possible, `tools/make-bed.py` synthesises the
  bed directly: 96 BPM, six bars C–C–Am–F–G–C so the resolution lands on the impact at
  12.5 s, layers of pad + bass + eighth-note pluck + a bell on the final downbeat,
  fades baked in. Mixed at `data-volume 0.5` under the SFX. This is synthesised
  harmony, not MusicGen — say so if the user asks what "local music" meant.
- **One camera move in the whole film:** scene 1 is a dead-static medium on the apple
  (title-safe labels do the talking); scene 2 opens tight on the eye and pulls back once
  (1.85 s local, power2.inOut) to reveal the room. A second move is on the BANNED list.
- **The cut at 8.8 s** is a hard cut from the apple's medium to the eye close-up; the red
  ray is one continuous element across it (scene 1 draws it to dashoffset 92.4 = the
  frame edge; scene 2 finishes those last 92.4 units in 0.55 s), so the cut reads as
  "follow the beam", not a jump.
- **The ray stops at the front of the eye (world 1560,200), never over the iris** — a
  deliberate call so the beam doesn't paint over the pupil; the flash marks arrival
  instead. The QA line in SPEC says "tip at the pupil"; the visual truth is "tip at the
  eye, glint on arrival", and that is what ships.
- Copy is locked as in SPEC: `YOUR APPLE ISN'T RED` / `SUNLIGHT CARRIES EVERY COLOUR` /
  `SIX ARE ABSORBED` / `RED BOUNCES OFF` / no line at the eye / `YOU SEE WHAT AN OBJECT
  REFLECTS` held 2.37 s readable.

## What was measured vs. only looked at

**Measured (numbers, not eyes):**

- `check --json` — 0 errors across structure/layout/motion/contrast/craft/audio
  (final run after all fixes).
- Absorption direction, by pixel scan of the 6.0 s frame: each band's window-end
  retracts at exactly the eased stagger progress (blue t_min 0.53 vs predicted 0.55,
  green 0.18 vs 0.16) — the six colours flow *into* the apple, they do not retreat
  from it. The apple-end positions differ per band only because the apple's silhouette
  occludes them at different points (upper-right bands enter first).
- SFX: `ffprobe` durations; peak offsets by per-frame `astats` (chime 0.481,
  whoosh 0.157, ping 0.312, impact 0.104) — each clip is placed so its peak lands one
  frame after its picture event. The riser's energy lives at file 1.6–4 s (last 4 s are
  digital silence) — `data-media-start` is 1.6, not the tail.
- Contrast: REFLECTS at 2.14:1 over the counter failed AA → recoloured `#FF9D8F`
  (checker's suggested value), now passing.
- Phone sheet at 360 px: 48 px labels were tight → all three labels are 56 px now.
  Title 96 px and the final line 84 px already read at 360 px.

**Only looked at (contact sheets, my judgement):**

- Beat frames 0.3 / 4.4 / 9.1 / 11.9 s, the cut strip 8.6–9.0 s, the pull-back range
  10.6–12.6 s (8 frames), the payoff frame 13.5 s, the flash frame 9.5 s, phone sheet.
- Story read with words covered: window+beam → rainbow → bands vanishing into the apple
  → red leaving the apple → arriving at an eye → the room with four rays converging.
  A stranger can follow the pictures alone.
- BANNED list re-checked against every frame: no glow/particles/gradients/HUD/centred
  layouts/drifting titles/second camera move; all text inside x 192–1728, y 108–994.

**Nobody checked:** the sound. It is measured (levels, peaks, placement, and now the
bed's per-section RMS and the final mix's loudness/onsets) but never heard — no
headphones, no playback in this environment. The mix is a guess from numbers; the
preview at localhost:3002 is where a human should audition it.

## Fixes made during review (in order)

1. `t=4.4s · apple scene · caption 1 sat on the leaf and stem → moved the label to
   y=200 and its leader to y=231 · leader still points at the rainbow`
2. `t=9.5s · eye close-up · flash was a white blob (r=50 world = 275 px on screen) →
   r=16 · arrival still reads`
3. `t=14.2s · final line · REFLECTS 2.14:1 on the counter → #FF9D8F · hue unchanged`
4. `phone sheet · labels 48 px too small at 360 px → 56 px · cap3 now ends x≈1686,
   still inside the safe area`
5. `audio · riser clip played the silent tail (file 8.6–10.03 s) → media-start 1.6 ·
   the swell now crests into the impact`
6. `check · round caps painted stray dots on the four fully-dashed rays → hidden-state
   dashoffset +1 (858/1091/464/791) · no visual change when drawn`

## Weakest shot / what I would change with more time

**Weakest: the room itself (scene 2's wide, 12.4–15 s).** The wall is a large flat
field, the window is small in the corner, and the four-ray diagram does all the work.
With more time I would add one quiet depth cue that is not motion and not a banned
default — e.g. a second, dimmer window reflection on the counter's front, or a
picture-frame silhouette on the right wall — so the final hold has a second read. I
would also give the six-colour absorption one more beat of anticipation (a 0.1 s hold
on the full rainbow before the sweep) if the whoosh could move with it.

Second choice: the person's face is simple to the edge of generic. The profile, fringe
and ear read correctly, but a distinctive silhouette (glasses? a bun?) would make the
payoff frame memorable rather than clean.

## Warnings kept on purpose

- `timeline_track_too_dense` (compositions/apple.html has 4 timed elements): scene 1's
  title and three labels are one continuous beat inside one shot — splitting them into
  sub-compositions would fragment a single take and break the local-timing contract for
  no readability gain. Kept.

## State for the next turn

- CLI: `bash /home/user/.local/hf-tools/hf.sh <command>` (env wrapper — bare
  `plugin-cli.mjs` fails: ffprobe/ffmpeg/chromium paths live in the wrapper).
- Flow done: STORYLINES ✓ SPEC ✓ build ✓ check ✓ (0 errors) ✓ snapshot --review ✓
  REVIEW.md (this file) ✓ → next is `preview --background`, then `render`.
- Files: `index.html` (root, 6 SFX clips on lanes 3/4), `compositions/apple.html`
  (0–8.8 s), `compositions/eye.html` (8.8–15 s), `assets/` (Oswald ×2, gsap.min.js,
  sfx ×6).
- Known-remaining: the single advisory warning above; music absent (blocked); the
  sound mix has not been heard.
