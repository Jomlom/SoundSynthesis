import numpy as np
from scipy.io import wavfile

RATE = 44100

def clock(seconds):
    return np.arange(int(seconds * RATE))/RATE

def save(name, x, peak=0.3):
    x = np.asarray(x, dtype=float)
    x = x * peak / max(np.abs(x).max(), 1e-12)
    wavfile.write(name, RATE, np.round(x*32767).astype(np.int16))

def play(x, name='out.wav', peak=0.3):
    save(name, x, peak)
    import winsound
    winsound.PlaySound(name, winsound.SND_FILENAME)

def freq(note):
    return 440 * 2 ** ((note-69) / 12)

def fade(x, seconds=0.01):
    y = np.array(x, dtype=float)
    n = int(seconds * RATE)
    y[:n] *= np.linspace(0, 1, n)
    y[-n:] *= np.linspace(1, 0, n)
    return y