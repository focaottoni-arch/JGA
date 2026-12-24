"""Instrumentos sintetizados só com numpy. Nenhuma amostra gravada: tudo nasce de conta."""
import numpy as np, math, functools
SR = 44100; rg = np.random.default_rng(8); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def filtro(x, baixa=None, alta=None, sinos=()):  # equalizador por FFT: passa-baixa, passa-alta e picos (freq, largura em oitavas, dB)
    n = len(x); N = 1 << (n - 1).bit_length(); X = np.fft.rfft(x, N); f = np.maximum(np.fft.rfftfreq(N, 1 / SR), 1); H = np.ones(len(f))
    if baixa: H /= np.sqrt(1 + (f / baixa) ** 6)
    if alta: H /= np.sqrt(1 + (alta / f) ** 6)
    for c, w, d in sinos: H *= 10 ** (d / 20 * np.exp(-(np.log2(f / c) / w) ** 2))
    return np.fft.irfft(X * H, N)[:n]
def env(n, a=.004, d=.1, s=.7, r=.05):  # ataque, queda, sustentação, soltura (segundos)
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * (s + (1 - s) * np.exp(-np.maximum(0, t - a) / d)); k = int(r * SR); k = min(k, n); e[-k:] *= np.linspace(1, 0, k) ** 1.4; return e
def serra(f, n, vib=0, brilho=9000, fase=None, det=0):  # dente de serra sem serrilhado, com vibrato que entra aos poucos
    t = np.arange(n) / SR; f = f * 2 ** (det / 1200); ph = f * t
    if vib: ph = ph + f * vib / 100 * .0578 / (2 * math.pi * 5.7) * -np.cos(2 * math.pi * 5.7 * t) * np.clip((t - .12) / .2, 0, 1)
    ph = ph + (rg.random() if fase is None else fase); o = np.zeros(n); K = int(min(60, brilho / f)) + 1
    z = np.exp(2j * math.pi * ph); w = np.ones(n, complex)
    for k in range(1, K + 1): w = w * z; o += w.imag / k * (1 - k / (K + 2)) ** .6
    return o * .6
def corda(f, n, dec=.996, tom=.5, forca=1.):  # Karplus-Strong em blocos: corda dedilhada
    P = SR / f; N = int(P); fr = P - N; o = np.zeros(n + N + 2); b = rg.uniform(-1, 1, N + 1); b = np.convolve(np.r_[b, b], [tom, 1 - tom], 'same')[:N + 1]; b -= b.mean(); o[:N + 1] = b * forca; i = N + 1
    while i < n: j = min(i + N - 1, n); a = o[i - N:j - N]; c = o[i - N - 1:j - N - 1]; o[i:j] = dec * (a * (1 - fr * .5 - .25) + c * (fr * .5 + .25)); i = j
    return o[:n]
def resampla(x, vib, prof):  # vibrato de dedo na guitarra
    n = len(x); t = np.arange(n) / SR; d = prof * np.sin(2 * math.pi * vib * t) * np.clip((t - .15) / .25, 0, 1); return np.interp(np.arange(n) + d, np.arange(n), x)
CAIXA = dict(baixa=4200, alta=95, sinos=((130, .5, 3), (700, .7, -4), (2500, .6, 7)))
@functools.lru_cache(None)
def guitarra(ms, dur, abafa=0, ganho=9):  # acorde de guitarra com distorção
    n = int(dur * SR); x = sum(corda(hz(m), n, .985 if abafa else .9985, .45) for m in ms); x = filtro(x, 2600 if abafa else 5200); x = np.tanh(x * ganho / len(ms) ** .5) * env(n, .002, .06 if abafa else 1.4, .0 if abafa else .75, .03); return filtro(x, **CAIXA) * .55
@functools.lru_cache(None)
def solo(m, dur):  # guitarra solo com sustentação
    n = int(dur * SR); x = corda(hz(m), n, .9992, .5) * 1.3 + .35 * serra(hz(m), n, 0, 6000); x = np.tanh(filtro(x, 5200) * 14 * (1 + np.arange(n) / SR * .8)); x = resampla(x, 5.6, 10 * 440 / hz(m) ** 1.0 * .35); return filtro(x, 5200, 220, ((900, .7, 2), (2400, .6, 6))) * env(n, .003, .5, .82, .06) * .42
@functools.lru_cache(None)
def baixo(m, dur, sujo=.0):
    n = int(dur * SR); x = corda(hz(m), n, .997, .5) * .9 + .5 * np.sin(2 * math.pi * hz(m) * np.arange(n) / SR); x = np.tanh(x * (1.6 + sujo * 4)); return filtro(x, 1500 + sujo * 1500, 32) * env(n, .003, .5, .7, .03) * .75
@functools.lru_cache(None)
def baixo_synth(m, dur, ab=1.):
    n = int(dur * SR); t = np.arange(n) / SR; x = serra(hz(m), n, 0, 3000 * ab, 0) + serra(hz(m), n, 0, 3000 * ab, .3, 9); lp = filtro(x, 260); hi = filtro(x, 1900 * ab, 200) * np.exp(-t / .13); return (lp * 1.0 + hi * .8 + .8 * np.sin(2 * math.pi * hz(m) * t)) * env(n, .004, .3, .75, .03) * .5
@functools.lru_cache(None)
def uau(m, dur, lfo):  # baixo que "fala"
    n = int(dur * SR); t = np.arange(n) / SR; x = np.tanh((serra(hz(m), n, 0, 5000, 0) + serra(hz(m) * 1.006, n, 0, 5000, .4)) * 2); q = .5 - .5 * np.cos(2 * math.pi * lfo * t); return (filtro(x, 220) * .9 + filtro(x, 900, 200) * q * 1.0 + filtro(x, 3200, 1100, ((1900, .3, 9),)) * q ** 2.5) * env(n, .005, 1, 1, .02) * .42
@functools.lru_cache(None)
def super(m, dur, curto=0, brilho=8000):  # 7 serras desafinadas
    n = int(dur * SR); x = sum(serra(hz(m), n, 0, brilho, None, d) * g for d, g in ((-14, .6), (-8, .8), (-3, .9), (0, 1), (4, .9), (9, .8), (15, .6))) / 3.2; return filtro(x, brilho, 160) * env(n, .004 if curto else .01, .14 if curto else .5, .15 if curto else .8, .06) * .42
@functools.lru_cache(None)
def dedo(m, dur):  # synth curto e brilhante
    n = int(dur * SR); t = np.arange(n) / SR; x = serra(hz(m), n, 0, 7000, 0); return (filtro(x, 1400) * np.exp(-t / .22) + filtro(x, 7000, 1400) * np.exp(-t / .06)) * env(n, .002, 1, 1, .02) * .55
@functools.lru_cache(None)
def violino(m, dur, forte=1., stac=0):
    n = int(dur * SR); t = np.arange(n) / SR; x = serra(hz(m), n, 0 if stac else 26, 9500) + rg.normal(size=n) * .05 * (np.exp(-t / .05) + .25); x = filtro(x, 6200, 180, ((290, .3, 3), (480, .3, 4), (1100, .5, 2), (2700, .45, 6), (1700, .3, -3))); return x * (env(n, .012, .09, .25, .05) if stac else env(n, .045, .3, .85, .09)) * .5 * forte
@functools.lru_cache(None)
def cordas(m, dur, stac=0):  # naipe
    n = int(dur * SR); x = sum(np.roll(serra(hz(m), n, 0 if stac else 18, 6500, None, d), int(rg.integers(0, 500))) for d in (-11, -5, 0, 6, 12)) / 2.6; x = filtro(x, 4200, 130, ((420, .5, 3), (2600, .6, 3))); return x * (env(n, .008, .10, .2, .05) if stac else env(n, .09, .6, .9, .16)) * .42
@functools.lru_cache(None)
def metais(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = sum(serra(hz(m), n, 12, 6000, None, d) for d in (-6, 0, 7)) / 1.8; a = np.minimum(1, t / .06); return (filtro(x, 700, 110) * 1.0 + filtro(x, 3400, 700, ((1300, .5, 4),)) * a ** 2 * (.55 + .45 * np.exp(-t / .25))) * env(n, .025, .3, .8, .07) * .46
@functools.lru_cache(None)
def coro(m, dur):
    n = int(dur * SR); x = sum(serra(hz(m), n, 30, 4500, None, d) for d in (-13, -6, 1, 8, 14)) / 2.6; return filtro(x, 3600, 160, ((720, .28, 11), (1150, .22, 9), (2800, .3, 6), (400, .3, -3))) * env(n, .14, 1, .95, .25) * .26
@functools.lru_cache(None)
def piano(m, dur, vel=1.):
    n = int((dur + .5) * SR); t = np.arange(n) / SR; f = hz(m); o = np.zeros(n)
    for k in range(1, 12):
        fk = f * k * math.sqrt(1 + .0004 * k * k)
        if fk > 11000: break
        o += np.sin(2 * math.pi * fk * t + k) * math.exp(-k * .42 / (vel + .15)) * np.exp(-t * (.9 + .35 * k) * (f / 330) ** .4)
    o += filtro(rg.normal(size=n), 2500) * np.exp(-t / .008) * .25; r = np.ones(n); a = int(dur * SR); r[a:] = np.exp(-(np.arange(n - a) / SR) / .09); return o * r * .62
@functools.lru_cache(None)
def sino(m, dur):
    n = int((dur + .9) * SR); t = np.arange(n) / SR; f = hz(m); return (np.sin(2 * math.pi * f * t + 2.2 * np.exp(-t / .25) * np.sin(2 * math.pi * f * 3.5 * t)) * np.exp(-t / .55) + .3 * np.sin(2 * math.pi * f * 4 * t) * np.exp(-t / .12)) * .4
@functools.lru_cache(None)
def almofada(m, dur):
    n = int(dur * SR); x = sum(serra(hz(m), n, 0, 2600, None, d) for d in (-9, 0, 10)) / 2; return filtro(x, 1500, 150) * env(n, min(.25, dur * .3), 1, 1, .2) * .3
# ---------- bateria ----------
def _r(n): return rg.normal(size=n)
@functools.lru_cache(None)
def bat(q, v=0):
    T = lambda s: np.arange(int(s * SR)) / SR; sn = lambda f, t: np.sin(2 * math.pi * f * t)
    if q == 'k': t = T(.32); return (np.sin(2 * math.pi * (50 * t + 130 * .028 * (1 - np.exp(-t / .028)))) * np.exp(-t / .13) * 1.15 + filtro(_r(len(t)), 6000, 1500) * np.exp(-t / .004) * .5) * env(len(t), .001, 9, 1, .02)
    if q == 'e': t = T(.42); return np.tanh((np.sin(2 * math.pi * (46 * t + 170 * .035 * (1 - np.exp(-t / .035)))) * np.exp(-t / .19) * 1.7 + filtro(_r(len(t)), 9000, 2500) * np.exp(-t / .003) * .5)) * .98 * env(len(t), .001, 9, 1, .03)
    if q == 's': t = T(.34); return (np.sin(2 * math.pi * (186 * t + 90 * .02 * (1 - np.exp(-t / .02)))) * np.exp(-t / .075) * .75 + sn(331, t) * np.exp(-t / .05) * .28 + filtro(_r(len(t)), 9500, 1100, ((3500, .8, 3),)) * np.exp(-t / .10) * .62) * .85
    if q == 'c':  # palma
        t = T(.32); e = sum(np.where(t > a, np.exp(-np.maximum(0, t - a) / .008), 0) for a in (0, .011, .022)) + np.where(t > .03, np.exp(-np.maximum(0, t - .03) / .085), 0) * .8; return filtro(_r(len(t)), 7500, 900, ((1500, .6, 6),)) * e * .42
    if q == 'h': t = T(.07); return filtro(_r(len(t)), None, 7200) * np.exp(-t / .016) * .55
    if q == 'o': t = T(.32); return filtro(_r(len(t)), None, 6300) * np.exp(-t / .11) * .42
    if q == 'r': t = T(.6); return (filtro(_r(len(t)), None, 5200) * .22 + sum(sn(f, t) for f in (3120, 4370, 5230, 6890)) * .03) * np.exp(-t / .22)
    if q == 'x': t = T(2.2); return (filtro(_r(len(t)), 13000, 2800) * .5 + sum(sn(f, t) for f in (2210, 3330, 4170, 5510, 7130)) * .02) * np.exp(-t / .55) * env(len(t), .002, 9, 1, .2)
    if q == 't': f = (150, 118, 92, 70)[v]; t = T(.42); return (np.sin(2 * math.pi * (f * t + f * .7 * .04 * (1 - np.exp(-t / .04)))) * np.exp(-t / .14) + filtro(_r(len(t)), 3000, 400) * np.exp(-t / .02) * .25) * 1.0
    if q == 'z': t = T(1.4); return (np.sin(2 * math.pi * (58 * t + 30 * .05 * (1 - np.exp(-t / .05)))) * np.exp(-t / .42) + filtro(_r(len(t)), 900) * np.exp(-t / .05) * .5) * 1.1
    if q == 'p': t = T(.05); return (sn(1650, t) + .5 * sn(2480, t)) * np.exp(-t / .012) * .4
@functools.lru_cache(None)
def sobe(dur):  # ruído que cresce antes do refrão
    n = int(dur * SR); t = np.linspace(0, 1, n); x = _r(n); return (filtro(x, 1800, 400) * (1 - t) + filtro(x, 9000, 2500) * t) * t ** 2.2 * .5 + np.sin(2 * math.pi * np.cumsum(180 + 900 * t ** 2) / SR) * t ** 2 * .10
def sala(x, seg=1.6, tom=5200, seed=1):  # eco de sala (estéreo)
    g = np.random.default_rng(seed); n = int(seg * SR); t = np.arange(n) / SR; o = []
    for c in range(2): ir = filtro(g.normal(size=n), tom, 180) * np.exp(-t * 6.2 / seg); ir[:int(.012 * SR)] *= .2; ir /= np.sqrt((ir ** 2).sum()); m = x.mean(0) if x.ndim > 1 else x; N = 1 << (len(m) + n).bit_length(); o.append(np.fft.irfft(np.fft.rfft(m, N) * np.fft.rfft(ir, N), N)[:len(m)])
    return np.array(o)
def eco(x, tempo, fb=.38, vezes=5):
    d = int(tempo * SR); o = np.zeros_like(x)
    for k in range(1, vezes): y = x[::-1] if k % 2 else x; o[:, d * k:] += y[:, :-d * k] * fb ** k
    return o
