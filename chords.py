from synth import *

t = clock(1)
tone = np.sin(2 * np.pi * freq(60) * t) + np.sin(2 * np.pi * freq(64) * t) + np.sin(2 * np.pi * freq(69) * t)
play(tone)

tone2 = np.sin(2 * np.pi * freq(60) * t) + np.sin(2 * np.pi * freq(65) * t) + np.sin(2 * np.pi * freq(69) * t)
play(tone2)