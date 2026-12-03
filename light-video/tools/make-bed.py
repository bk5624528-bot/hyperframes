#!/usr/bin/env python3
"""Compose the 15 s ambient music bed for "How light works" — pure Python, no deps.

Chosen story route was local offline music; with MusicGen unreachable in this
sandbox this synthesises the bed directly instead.

Musical map (96 BPM, six 2.5 s bars):
  bar 1  0.0-2.5   Cmaj7   pad + bass enter (title reads)
  bar 2  2.5-5.0   Cmaj7   eighth-note pluck enters
  bar 3  5.0-7.5   Am7     the absorption darkens the harmony
  bar 4  7.5-10.0  Fmaj7   red bounces, cut to the eye
  bar 5  10.0-12.5 G       the pull-back builds tension
  bar 6  12.5-15.0 C       resolution lands on the impact + final line

Layers: warm pad (fnd + 2nd/3rd harmonics), soft bass on the roots, a quiet
music-box pluck on eighths (bars 2-5), a bell on the final downbeat.
Baked fade-in 0-1.6 s, fade-out 13.9-15 s. Output peak ~-2.9 dBFS; the HTML
clip volume sets its level under the SFX.
"""
import math
import os
import wave

SR = 48000
DUR = 15.0
N = int(SR * DUR)
BAR = 2.5  # 96 BPM, 4/4

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "music", "bed.wav")


def midi_hz(m):
    return 440.0 * (2.0 ** ((m - 69) / 12.0))


def note_env(t, dur, atk, rel):
    if t < 0.0 or t > dur:
        return 0.0
    if t < atk:
        return t / atk
    if t > dur - rel:
        return max(0.0, (dur - t) / rel)
    return 1.0


sin = math.sin

# mono mix buses
pad = [0.0] * N
bass = [0.0] * N
arp = [0.0] * N
bell = [0.0] * N

CHORDS = [
    [60, 64, 67, 71],  # Cmaj7
    [60, 64, 67, 71],  # Cmaj7
    [57, 60, 64, 67],  # Am7
    [53, 57, 60, 65],  # Fmaj7
    [55, 59, 62, 67],  # G
    [60, 64, 67, 72],  # C  (resolution)
]
ROOTS = [48, 48, 45, 41, 43, 48]  # C3 C3 A2 F2 G2 C3

# ---------------------------------------------------------------- pad
for bi, chord in enumerate(CHORDS):
    t0 = bi * BAR
    dur = BAR + 0.55  # overlap into the next bar for a crossfade
    n0 = int(t0 * SR)
    n1 = min(N, int((t0 + dur) * SR))
    atk, rel = 0.5, 0.6
    for k, m in enumerate(chord):
        f = midi_hz(m)
        amp = (0.09 if k == 0 else 0.075)
        w1 = 2.0 * math.pi * f / SR
        w2 = 2.0 * w1
        w3 = 3.0 * w1
        a2, a3 = 0.40, 0.15
        for n in range(n0, n1):
            t = n / SR - t0
            e = note_env(t, dur, atk, rel)
            if e <= 0.0:
                continue
            p1 = w1 * n
            pad[n] += amp * e * (sin(p1) + a2 * sin(2 * p1) + a3 * sin(3 * p1))

# ---------------------------------------------------------------- bass
for bi, m in enumerate(ROOTS):
    t0 = bi * BAR
    dur = BAR + 0.35
    n0 = int(t0 * SR)
    n1 = min(N, int((t0 + dur) * SR))
    f = midi_hz(m)
    w1 = 2.0 * math.pi * f / SR
    for n in range(n0, n1):
        t = n / SR - t0
        e = note_env(t, dur, 0.10, 0.45)
        if e <= 0.0:
            continue
        p = w1 * n
        bass[n] += 0.16 * e * (sin(p) + 0.25 * sin(2 * p))

# ---------------------------------------------------------------- pluck (bars 2-5, eighths)
EIGHTH = BAR / 4.0
PLUCK_PATTERN = [0, 1, 2, 3, 2, 1, 2, 3]
for bi in range(1, 5):
    chord = CHORDS[bi]
    for j in range(8):
        t0 = bi * BAR + j * EIGHTH
        m = chord[PLUCK_PATTERN[j] % len(chord)]
        if PLUCK_PATTERN[j] >= len(chord):
            m += 12
        f = midi_hz(m)
        n0 = int(t0 * SR)
        n1 = min(N, n0 + int(0.42 * SR))
        w1 = 2.0 * math.pi * f / SR
        w2 = 2.0 * w1
        for n in range(n0, n1):
            t = (n - n0) / SR
            e = math.exp(-t / 0.10) * min(1.0, t / 0.002)
            arp[n] += 0.075 * e * (sin(w1 * n) + 0.3 * sin(w2 * n))

# ---------------------------------------------------------------- bell on the resolution
n0 = int(12.5 * SR)
n1 = min(N, n0 + int(2.2 * SR))
f = midi_hz(84)  # C6
w1 = 2.0 * math.pi * f / SR
for n in range(n0, n1):
    t = (n - n0) / SR
    e = math.exp(-t / 0.55) * min(1.0, t / 0.003)
    bell[n] += 0.10 * e * (sin(w1 * n) + 0.35 * sin(2 * w1 * n) + 0.12 * sin(3.77 * w1 * n))

# ---------------------------------------------------------------- mix + master
mix = [pad[i] + bass[i] + arp[i] + bell[i] for i in range(N)]

# baked global fades (smoothstep)
fade_in = int(1.6 * SR)
fade_out_start = int(13.9 * SR)
for i in range(fade_in):
    x = i / fade_in
    mix[i] *= x * x * (3 - 2 * x)
for i in range(fade_out_start, N):
    x = (N - 1 - i) / (N - 1 - fade_out_start)
    mix[i] *= x * x * (3 - 2 * x)

# soft limit, then normalise to -2.9 dBFS peak
peak = max(abs(v) for v in mix) or 1.0
mix = [v / peak for v in mix]
mix = [math.tanh(1.15 * v) / math.tanh(1.15) for v in mix]
peak = max(abs(v) for v in mix) or 1.0
target = 10 ** (-2.9 / 20)
mix = [v * (target / peak) for v in mix]

# ---------------------------------------------------------------- write stereo wav
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    frames = bytearray()
    for v in mix:
        s = int(max(-1.0, min(1.0, v)) * 32767)
        frames += s.to_bytes(2, "little", signed=True) * 2  # L = R
    w.writeframes(bytes(frames))

rms = math.sqrt(sum(v * v for v in mix) / N)
print(f"wrote {OUT}  {DUR}s  peak={20*math.log10(max(abs(v) for v in mix)):.2f} dBFS  rms={20*math.log10(rms):.2f} dBFS")
