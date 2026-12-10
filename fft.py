from synth import *

f = 220
t = clock(1)
x = np.zeros_like(t)

for k in [1, 3, 5, 7, 9]:
    x += np.sin(2 * np.pi * (k*f) * t) / k

strength = np.abs(np.fft.rfft(x)) * 2 / len(x) # amplitudes
hz = np.fft.rfftfreq(len(x), 1 / RATE) # frequencies

for frequency, strength in zip(hz, strength):
    if strength > 0.001:
        print(round(frequency), round(strength, 4))