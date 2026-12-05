from synth import *

def db(d):
    return 10 ** (d / 20)

t = clock(0.6)
tone = np.sin(2 * np.pi * 220 * t)
steps = np.concatenate([tone * db(d) for d in (0, -6, -12, -18, -24)])
play(steps)