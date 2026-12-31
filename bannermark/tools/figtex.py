# Oberflächen der Figuren (js/assets.js, Lagen 12–17): Gewebe, Leder, Metall, Haut, Fell, Stroh. Rechnet alles selbst, kachelt nahtlos, Mittelwert .5 = Farbe bleibt.
#   python3 bannermark/tools/figtex.py   → bannermark/assets/detail_fig.webp
import os; import numpy as np; from PIL import Image
N = 512; R = np.random.default_rng(7); y, x = np.mgrid[0:N, 0:N] / N; TAU = 2 * np.pi
def noise(fx, fy, seed, pw=1.):
    """Nahtloses Rauschen: Zufall im Frequenzraum, fx/fy = Wellen je Kachel"""
    r = np.random.default_rng(seed); a = np.fft.fft2(r.standard_normal((N, N))); u = np.fft.fftfreq(N) * N; q = np.exp(-((u[None] / fx) ** 2 + (u[:, None] / fy) ** 2) * pw); o = np.real(np.fft.ifft2(a * q)); return o / o.std()
def shade(h, k): return (np.roll(h, 1, 0) - np.roll(h, -1, 0)) * k + (np.roll(h, 1, 1) - np.roll(h, -1, 1)) * k * .5      # Licht von oben links
def norm(t, s): t = (t - t.mean()) / t.std(); return np.clip(.5 + t * s, .12, .9)
n = 20; wx, wy = x * n, y * n; ov = (np.floor(wx) + np.floor(wy)) % 2; a = np.sin(np.pi * (wx % 1)) ** .6; b = np.sin(np.pi * (wy % 1)) ** .6
cloth = np.where(ov, a * (.75 + .25 * b), b * (.75 + .25 * a)); cloth = norm(.6 * cloth + .3 * noise(5, 5, 1) + .1 * noise(60, 60, 2), .075)
g = np.abs(noise(44, 44, 3)); leather = norm(shade(np.minimum(g, .5), 1.2) * 4 + np.minimum(g, .35) * 2.2 + .35 * noise(4, 4, 4) - 1.2 * (np.abs(noise(6, 6, 5)) < .02), .062)
ham = noise(11, 11, 6); metal = norm(shade(ham, 1.) * 3 + .16 * noise(150, 3, 7) + .4 * noise(3, 3, 8) - 1.6 * (np.abs(noise(9, 2, 9)) < .012), .045)
skin = norm(noise(4, 4, 10) + .25 * noise(40, 40, 11), .035)
fur = norm(.7 * noise(75, 30, 12) + .6 * noise(130, 55, 13) + .9 * noise(5, 4, 14), .055)      # kurzes, dichtes Fell; lange grobe Strähnen sähen aus wie Rinde
k = 10; r = np.floor(y * k); u = (x * k + .5 * (r % 2)) % 1; v = (y * k) % 1; s = np.where(u < .5, 1, -1); st = np.sin(TAU * (v * 2.5 + s * u * 2.5)); straw = norm(.55 * st - 2.2 * np.exp(-(np.minimum(v, 1 - v) / .07) ** 2) + .4 * noise(30, 30, 15) + .4 * noise(4, 4, 16), .11)
o = (np.concatenate([cloth, leather, metal, skin, fur, straw]) * 255).astype('uint8'); f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'detail_fig.webp'); Image.fromarray(o).convert('RGB').save(f, quality=82, method=6); print(f, os.path.getsize(f))
