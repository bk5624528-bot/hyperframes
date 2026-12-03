# SPEC — "You see what an object reflects" (15 s)

GOAL:    The viewer leaves knowing one thing: an object's colour is the light it
         reflects, and you see it only because that light reaches your eye.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps.
TIME:    15.0 s x 30 = 450 frames. No music (offline: no catalog, no MusicGen
         model reachable) — bundled Pixabay SFX only, six hits, each caused by
         something on screen. No voiceover (not requested); large type + pictures
         carry every word.
LOOK:    ground: warm sunlit plaster wall `#F0D6A6`, flat, no gradient, 3% grain;
         ink `#3A2A1D`; one accent — apple red `#D8382A` (bright `#FF6A55` on dark
         grounds), allowed only on: the apple, the red band/ray, one highlighted
         word per title. Medium: flat cut-paper science poster — every object one
         flat shape with one hard shadow, light is the only translucent layer.
         Display face: Oswald 700 caps, titles 96 px / final line 84 px,
         tracking -0.005em; labels Oswald 500 caps 48 px, tracking 0.02em.
         Light and depth: sunlight wedge `#FFFCF0` at 55% with hard edges (the
         only translucent fill in the film), contact shadow under the apple
         `#6B421F` 38%, no glow, no bloom, no vignette, no grain over 3%.
OBJECTS: apple — flat disc `#D8382A`, darker crescent `#A82A1F` on the right,
         cream highlight, brown stem, one green leaf to the LEFT (clear of the
         ray); window — white frame, four sky-blue `#9CC9E8` panes, sill;
         counter — light wood top band `#B57A44`, dark front `#8A5730`;
         person — profile facing left, skin `#E8B48C`, hair `#2E2620`, denim
         shirt `#3D6A8E`, one visible eye at the silhouette line; light — a
         straight 100 px shaft from the window into the apple's left cheek; rays
         — 10 px red (hero), 7 px red, 6 px cream `#FFF1D6`, 6 px sky `#EAF6FF`.
MOTION:  camera: scene 1 dead static at 1.35x centred (760,560); scene 2 is the
         film's ONE camera move — 5.5x on the eye → 1.0x wide, 1.75 s
         power2.inOut. Enter: per-word blur 6→0 px, 0.13 s, 0.067 s apart.
         Exit: blur-out 0.15-0.18 s. Labels: whole-line blur 8→0 px in 0.16 s.
         Absorption: each band pulled into the apple, 0.35 s power2.in, 0.12 s
         apart (6 bands). Ray draw-on: stroke-dashoffset, power1.inOut, constant
         enough to read as light. Blink: scaleY to 0.06 in 0.08 s, back in 0.10 s.
         Springs: none. Staggers: 0.05 s (bands), 0.3 s (payoff rays).
SHOTS:   0.0-3.0   hook · medium on the apple, beam landing, title top-right
                   "YOUR APPLE ISN'T RED" (ISN'T in red) · chime-free silence,
                   hands off by the title blurring out.
         3.0-5.45  reveal · the white shaft opens into seven colour bands sliding
                   down it, label right of the beam "SUNLIGHT CARRIES EVERY
                   COLOUR" + leader line · chime peaks 3.33.
         5.35-7.03 proof A · six bands swallowed one by one, label under the apple
                   "SIX ARE ABSORBED" · whoosh peaks 5.53.
         7.05-8.8  proof B · the red band retracts, one red ray draws out of the
                   apple's top toward the upper right, label "RED BOUNCES OFF" ·
                   whoosh peaks 7.09.
         8.8-10.75 cut to close-up on the eye (5.5x); the ray's tip crosses the
                   last of the frame into the pupil at 9.35, flash + pupil
                   constricts, blink at 9.75 · ping peaks 9.38.
         10.75-12.4 pull back to the wide room; three more rays draw in — window
                   light, wall light, second red ray from the apple — all
                   converging on the eye · riser crests 12.63, bass impact peaks
                   12.68.
         12.65-15.0 claim · wide hold, final line bottom-left over the counter
                   front "YOU SEE WHAT AN OBJECT REFLECTS" (REFLECTS in red),
                   holds 2.35 s, blink at 13.7, ends on it.
BANNED:  a black/dark void ground; glow, bloom, lens flares, glowing rings;
         floating particles (no dust motes); purple or blue gradients, glass
         cards; cream-paper-serif-mono-label look; everything centred; everything
         fading in at once; every element sliding up; titles drifting after they
         land; corner labels, borders, HUD readouts; three cards in a row; docked
         logo; breathing/floating loops standing in for motion; a second camera
         move; text crossing the 80% title-safe box (x 192-1728, y 108-994).
QA:      t=0.0 frame 0 has the kitchen, apple, beam (never black);
         t=1.6 title readable, apple ≥40% of frame height;
         t=4.0 seven bands visible mid-shaft, label 1 readable;
         t=6.0 four+ bands gone, red remaining;
         t=8.0 red ray 60-80% drawn, label 3 readable;
         t=9.5 close-up: eye large, ray tip at the pupil, flash;
         t=11.5 mid pull-back, rays drawing, no text collision;
         t=13.5 wide room, four rays converge on the eye, final line readable;
         t=14.9 same, nothing clipped, nothing drifting.
