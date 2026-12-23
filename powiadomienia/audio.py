"""Dźwięk do filmu "powiadomienia": lutnia, bęben, dzwonki powiadomień."""
import wave
import numpy as np

R, D = 44100, 26
N = R * D
o = np.zeros(N)
g = np.random.default_rng(7)


def add(t, x, v=1.0):
    i = int(t * R)
    x = x[:max(0, N - i)]
    o[i:i + len(x)] += x * v


def T(d):
    return np.arange(int(d * R)) / R


def noise(d, n, dec):
    t = T(d)
    x = np.convolve(g.normal(size=len(t)), np.ones(n) / n, 'same')
    return x / np.abs(x).max() * np.exp(-t * dec)


def lute(f, d=.7):
    t = T(d)
    return sum(np.sin(2 * np.pi * f * k * t * (1 + .0004 * k * k)) / k ** 1.1 * np.exp(-t * (3 + 1.7 * k)) for k in range(1, 9)) * np.minimum(1, t * 900)


def drum(f=70, d=.45):
    t = T(d)
    return np.sin(2 * np.pi * (f * t + f * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * 9) + .25 * noise(d, 12, 50)


def ding(f=1175):
    t = T(.9)
    a = sum(v * np.sin(2 * np.pi * f * m * t) * np.exp(-t * q) for m, v, q in ((1, 1, 6), (2.76, .35, 11), (5.4, .15, 18)))
    b = np.zeros_like(a)
    k = int(.09 * R)
    b[k:] = a[:-k]
    return a * .6 + b


def buzz(d=.35):
    t = T(d)
    return np.sign(np.sin(2 * np.pi * 88 * t)) * np.sin(np.pi * t / d) ** .3 * .5


def whoosh():
    t = T(.35)
    return noise(.35, 7, 0) * np.sin(np.pi * t / .35) ** 2


# skoczna melodia dorycka, ósemki co 0,2 s
D4, E, F, G, A, B, C, D5, E5 = 293.7, 329.6, 349.2, 392, 440, 493.9, 523.3, 587.3, 659.3
mel = [D4, F, A, F, G, E, A, 0, D5, C, A, F, G, E, D4, 0, F, A, C, A, B, G, D5, 0, E5, D5, C, A, G, E, D4, 0]
bas = [146.8, 146.8, 130.8, 146.8, 174.6, 196, 130.8, 146.8]
i, t = 0, 0.0
while t < 25:
    if t < 17.9 or t >= 21:
        fast = 13.4 <= t < 18
        if mel[i % 32]:
            add(t, lute(mel[i % 32] * (1.122 if fast else 1)), .17)
        if i % 4 == 0:
            add(t, lute(bas[(i // 4) % 8], 1.0), .2)
        if i % 4 == 0 or i % 8 == 6 or fast:
            add(t, drum(62 if i % 4 == 0 else 95), .55 if i % 4 == 0 else .3)
        if i % 4 == 2:
            add(t, noise(.08, 2, 45), .1)
    i += 1
    t = i * (.2 if t < 13.4 or t >= 21 else .17)

for s in (2.4, 5.2, 8, 11, 13.4):
    add(s - .1, whoosh(), .35)
for s in (.75, 2.7, 3.8, 5.5, 6.6, 8.3, 9.6, 11.4):
    add(s, ding(), .3)
for s in (13.5, 14.1, 14.8, 16.1):
    add(s, ding(880), .3)
    add(s, buzz(), .3)
for s in (2.8, 3.5, 4.2):
    x = ding(2100)
    add(s, x, .08)
t = T(4.4)
add(13.5, np.convolve(g.normal(size=len(t)), np.ones(40) / 40, 'same') * (.2 + t / 4.4), .9)
# urwanie muzyki, cisza, samotne powiadomienia
t = T(.45)
add(17.75, np.sin(2 * np.pi * (900 * t - 850 * t * t)) * noise(.45, 3, 2), .6)
add(18, drum(38, 1.2), 1.1)
add(18.5, ding(784), .3)
add(19.6, ding(587), .34)
add(19.6, drum(42, 1), .5)
add(21, drum(48, 1), .9)
add(21.8, ding(), .32)
add(23, drum(180, .15), .5)
for k, f in enumerate((D4, F, A, D5)):
    add(23.1 + k * .09, lute(f, 1.4), .3)
add(25, lute(146.8, 1), .3)
add(25, lute(D4, 1), .3)
o = np.tanh(o * 1.2)
o[-R // 2:] *= np.linspace(1, 0, R // 2)
o /= np.abs(o).max() * 1.1
w = wave.open('powiadomienia/audio.wav', 'wb')
w.setparams((1, 2, R, N, 'NONE', ''))
w.writeframes((o * 32767).astype('<i2').tobytes())
