from synth import *

def additive (freq, seconds, strengths):

    t = clock(seconds)
    wave = np.zeros_like(t)

    for k, strength in strengths.items():
        harmonic = k * freq
        if harmonic < RATE / 2: # nyquist shannon theorem
            wave += strength * np.sin(2 * np.pi * harmonic * t)

    return wave

def saw(freq, seconds):
    # every harmonic
    # fades with 1/k
    strengths = {}
    for k in range(1, 200):
        strengths[k] = 1 / k

    return additive(freq, seconds, strengths)

def square(freq, seconds):
    # odd harmonics
    # fading with 1/k
    strengths = {}
    for k in range(1, 200, 2):
        strengths[k] = 1 / k
    return additive(freq, seconds, strengths)

def triangle(freq, seconds):
    # odd harmonics
    #fading with 1/k^2
    strengths = {}
    for k in range(1, 200, 2):
        strengths[k] = 1 / (k**2)
    return additive(freq, seconds, strengths)

# play(triangle(freq(57), 1))

# sounds = [
#     np.sin(2 * np.pi * freq(57) * clock(1)),
#     triangle(freq(57), 1),
#     square(freq(57), 1),
#     saw(freq(57), 1),
# ]
# play(np.concatenate(sounds))

play(np.concatenate([additive(110, 0.5, {k: 1 / k for k in range(1, n + 1)}) for n in range(1,
17)]))

t = clock(3)
sweep = 200 * (20 ** (t / 3))
phase = np.cumsum(sweep) / RATE
play(2 * (phase % 1) - 1)
