#!/usr/bin/env python3
"""Compose the 23 s bed for "6:45" — pure Python, no deps. Same recipe family as
light-video's bed, mood flipped: pre-dawn minor, a clock-tick pulse from bar 3,
and no resolution — the film ends on the dominant (E), the chord of a question.

96 BPM, 2.5 s bars: Am Am F F Dm Dm E E E  (bars 0-8, 0-22.5 s) + tail to 23.0.
"""
import math
import os
import wave

SR = 48000
DUR = 23.0
N = int(SR * DUR)
BAR = 2.5
EIGHTH = BAR / 4.0
BEAT = BAR / 4.0  # 0.625 s at 96 BPM, 4/4

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "music", "morning.wav")

sin = math.sin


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


pad = [0.0] * N
bass = [0.0] * N
tick = [0.0] * N

CHORDS = [
    [57, 60, 64, 69],  # Am
    [57, 60, 64, 69],  # Am
    [53, 57, 60, 65],  # F
    [53, 57, 60, 65],  # F
    [50, 57, 62, 65],  # Dm
    [50, 57, 62, 65],  # Dm
    [52, 56, 59, 64],  # E  (G# = 56 — the tension)
    [52, 56, 59, 64],  # E
    [52, 56, 59, 64],  # E — held past 22.5, unresolved
]
ROOTS = [45, 45, 41, 41, 38, 38, 40, 40, 40]  # A2 A2 F2 F2 D2 D2 E2 E2 E2

# ---------------------------------------------------------------- pad
for bi, chord in enumerate(CHORDS):
    t0 = bi * BAR
    dur = BAR + 0.6
    n0 = int(t0 * SR)
    n1 = min(N, int((t0 + dur) * SR))
    for k, m in enumerate(chord):
        f = midi_hz(m)
        amp = 0.085 if k == 0 else 0.07
        w1 = 2.0 * math.pi * f / SR
        for n in range(n0, n1):
            t = n / SR - t0
            e = note_env(t, dur, 0.55, 0.65)
            if e <= 0.0:
                continue
            p = w1 * n
            pad[n] += amp * e * (sin(p) + 0.38 * sin(2 * p) + 0.14 * sin(3 * p))

# ---------------------------------------------------------------- bass
for bi, m in enumerate(ROOTS):
    t0 = bi * BAR
    dur = BAR + 0.4
    n0 = int(t0 * SR)
    n1 = min(N, int((t0 + dur) * SR))
    f = midi_hz(m)
    w1 = 2.0 * math.pi * f / SR
    for n in range(n0, n1):
        t = n / SR - t0
        e = note_env(t, dur, 0.12, 0.5)
        if e <= 0.0:
            continue
        p = w1 * n
        bass[n] += 0.17 * e * (sin(p) + 0.25 * sin(2 * p))

# ---------------------------------------------------------------- clock tick, every beat from bar 3
t = 5.0
while t < 22.55:
    n0 = int(t * SR)
    n1 = min(N, n0 + int(0.05 * SR))
    for n in range(n0, n1):
        lt = (n - n0) / SR
        e = math.exp(-lt / 0.012)
        tick[n] += 0.05 * e * (sin(2 * math.pi * 1750 * lt) + 0.5 * sin(2 * math.pi * 3500 * lt))
    t += BEAT

# ---------------------------------------------------------------- mix + master
mix = [pad[i] + bass[i] + tick[i] for i in range(N)]

fade_in = int(1.6 * SR)
fade_out_start = int(22.65 * SR)
for i in range(fade_in):
    x = i / fade_in
    mix[i] *= x * x * (3 - 2 * x)
for i in range(fade_out_start, N):
    x = (N - 1 - i) / (N - 1 - fade_out_start)
    mix[i] *= x * x * (3 - 2 * x)

peak = max(abs(v) for v in mix) or 1.0
mix = [v / peak for v in mix]
mix = [math.tanh(1.15 * v) / math.tanh(1.15) for v in mix]
peak = max(abs(v) for v in mix) or 1.0
target = 10 ** (-2.9 / 20)
mix = [v * (target / peak) for v in mix]

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    frames = bytearray()
    for v in mix:
        s = int(max(-1.0, min(1.0, v)) * 32767)
        frames += s.to_bytes(2, "little", signed=True) * 2
    w.writeframes(bytes(frames))

rms = math.sqrt(sum(v * v for v in mix) / N)
print(
    f"wrote {OUT}  {DUR}s  peak={20*math.log10(max(abs(v) for v in mix)):.2f} dBFS  "
    f"rms={20*math.log10(rms):.2f} dBFS"
)
