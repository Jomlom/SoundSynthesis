from synth import *

t = clock(2)
x = 2 * ((110 * t) % 1) - 1
play(fade(x), peak=0.15)