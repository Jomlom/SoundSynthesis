from synth import *

t = clock(2)
f = 50 + (300 - 50) * t / 2
cycles = np.cumsum(f) / RATE
x = np.sin(2 * np.pi * cycles)
play(fade(x), peak=0.15)

x = np.sin(2 * np.pi * 300 * t)
play(fade(x), peak=0.15)

x = np.sin(2 * np.pi * f * t)
play(fade(x), peak=0.15)

x = np.sin(2 * np.pi * 300 * t)
play(fade(x), peak=0.15)