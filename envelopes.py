import numpy as np

from synth import *

def asdr(hold, attack, decay, sustain, release):
    t = clock(hold + release)
    times = [0, attack, attack+decay, hold, hold+release]
    levels = [0,  1, sustain, sustain, 0]
    return np.interp(t, times, levels)

def sound(note, envelope):
    t = np.arange(len(envelope)) / RATE
    f = freq(note)
    wave = np.zeros_like(t)
    for k in range(1, 8):
        wave += np.sin(2 * np.pi * (k*f) * t) / (k**2)
    return wave * envelope

silence = wave = np.zeros(2 * RATE)

pluck = sound(47, asdr(0.5, 0.005, 0.2, 0.1, 0.2))

organ = sound(47, asdr(1, 0.02, 0.01, 1.0, 0.05))

pad = sound(47, asdr(2, 0.9, 0.2, 0.8, 1.5))

play(np.concatenate([pluck, silence, organ, silence, pad]))