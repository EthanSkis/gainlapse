"""Synthesize music bed + SFX from a cues JSON.  python3 audio.py cues.json out.wav DURATION BPM style"""
import json, sys
import numpy as np
from scipy.signal import butter, sosfilt, sosfilt_zi
from scipy.io import wavfile

SR = 48000
cues_path, out, DUR, BPM, STYLE = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
N = int(SR * (DUR + 0.6))
rng = np.random.default_rng(7)
tt = lambda d: np.arange(int(SR * d)) / SR

def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'band', fs=SR, output='sos'), x)
def place(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(x))
    buf[i:j] += g * x[: j - i]
def env(n, a, d):  # attack/exp decay
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / d)
    return e
def saw(f, t, ph=0):
    return 2 * ((f * t + ph) % 1) - 1
def note(m): return 440 * 2 ** ((m - 69) / 12)

# ---------------- SFX ----------------
def s_tick(p):
    t = tt(0.06); f = 1500 + 900 * p
    return (np.sin(2 * np.pi * f * t) * env(len(t), 0.001, 0.012) + 0.25 * np.sin(2 * np.pi * 2 * f * t) * env(len(t), 0.001, 0.006)) * 0.32
def s_alarm():
    t = tt(0.7)
    f = 140 * np.exp(-t * 6) + 45
    thud = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.002, 0.22)
    buzz = (np.sign(np.sin(2 * np.pi * 330 * t)) + np.sign(np.sin(2 * np.pi * 349 * t))) * 0.5
    buzz = lp(buzz, 2400) * env(len(t), 0.003, 0.09) * 0.35
    nz = hp(rng.standard_normal(len(t)), 3000) * env(len(t), 0.001, 0.03) * 0.25
    return (thud * 0.95 + buzz + nz)
def s_whoosh(d=0.55, lo=300, hi=4000):
    n = int(SR * d); x = rng.standard_normal(n)
    out = np.zeros(n); blk = 512
    for k in range(0, n, blk):
        p = k / n; fc = lo + (hi - lo) * np.sin(np.pi * p)
        out[k:k + blk] = bp(x[k:k + blk], fc * 0.6, min(fc * 1.6, 20000))
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return lp(out, 5200) * e * 0.26
def s_riser(d):
    t = tt(d); f = 200 * (6 ** (t / d))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.18
    nz = s_whoosh(d, 400, 6000)[: len(t)]
    e = (t / d) ** 2
    return (tone * 0.8 + nz * 1.2) * e * 0.8
def s_chime():
    t = tt(2.2); x = np.zeros(len(t))
    for m, g in [(81, 1), (88, 0.6), (93, 0.35), (76, 0.5)]:
        f = note(m); x += g * np.sin(2 * np.pi * f * t) * env(len(t), 0.004, 0.7)
        x += g * 0.2 * np.sin(2 * np.pi * f * 2.76 * t) * env(len(t), 0.002, 0.2)
    return x * 0.22
def s_pop():
    t = tt(0.12); f = 900 * np.exp(-t * 30) + 260
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.001, 0.03) * 0.5
def s_hit():
    t = tt(1.6); f = 110 * np.exp(-t * 4) + 38
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.003, 0.45)
    nz = lp(rng.standard_normal(len(t)), 1800) * env(len(t), 0.001, 0.12) * 0.35
    return (boom + nz) * 0.9
def s_swish(): return s_whoosh(0.28, 700, 5000) * 0.8
def s_snap():
    t = tt(0.09); nz = bp(rng.standard_normal(len(t)), 1500, 9000) * env(len(t), 0.0005, 0.018)
    return nz * 0.6 + s_pop()[: len(t)] * 0.4
def s_count(p):
    t = tt(0.05); f = 900 + 1400 * p
    return np.sin(2 * np.pi * f * t) * env(len(t), 0.001, 0.01) * 0.28
def s_shutter():
    t = tt(0.16); x = bp(rng.standard_normal(len(t)), 2000, 10000)
    e = env(len(t), 0.0005, 0.012); e2 = np.roll(env(len(t), 0.0005, 0.02), int(0.06 * SR)); e2[: int(0.06 * SR)] = 0
    return x * (e + 0.8 * e2) * 0.7

SFX = {'tick': lambda c: s_tick(c.get('p', 0.5)), 'alarm': lambda c: s_alarm(), 'whoosh': lambda c: s_whoosh(),
       'swish': lambda c: s_swish(), 'riser': lambda c: s_riser(c['d']), 'chime': lambda c: s_chime(), 'pop': lambda c: s_pop(),
       'hit': lambda c: s_hit(), 'snap': lambda c: s_snap(), 'count': lambda c: s_count(c.get('p', 0.5)), 'shutter': lambda c: s_shutter()}

sfx = np.zeros(N)
cues = json.load(open(cues_path))
for c in cues:
    if c['type'] in SFX: place(sfx, SFX[c['type']](c), c['t'], c.get('g', 1.0))

# ---------------- music ----------------
beat = 60 / BPM
music = np.zeros(N)
kick_env = np.zeros(N)
if STYLE == 'scale':
    prog = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 55, 60, 64]), (55, [55, 59, 62])]  # Am F C G
    bar = beat * 4; chord_len = bar * 2
    open_t = [c['t'] for c in cues if c['type'] == 'chime'][0]
    drop_t = [c['t'] for c in cues if c['type'] == 'hit'][0]
    kick_from = 0.0
else:  # wrapped: brighter, faster
    prog = [(53, [53, 57, 60, 64]), (55, [55, 59, 62, 67]), (52, [52, 55, 59, 64]), (57, [57, 60, 64, 69])]  # Fmaj7 G Em7 Am
    bar = beat * 4; chord_len = bar
    open_t = 0.0; drop_t = None; kick_from = 0.0

pad = np.zeros(N); bass = np.zeros(N)
t_all = np.arange(N) / SR
k = 0; t0 = 0.0
while t0 < DUR + 0.6:
    root, ch = prog[k % len(prog)]
    i0, i1 = int(t0 * SR), min(N, int((t0 + chord_len) * SR))
    seg_t = t_all[i0:i1] - t0
    seg = np.zeros(i1 - i0)
    for m in ch:
        for det in (-0.09, 0.0, 0.08):
            seg += saw(note(m + 12) * 2 ** (det / 12), seg_t, ph=rng.random())
    a = np.minimum(1, seg_t / 0.25) * np.minimum(1, (chord_len - seg_t) / 0.15)
    pad[i0:i1] += seg * a / (len(ch) * 3)
    # bass: root on each beat, plucky
    nb = int(round(chord_len / beat))
    for b in range(nb):
        bt = t0 + b * beat
        if STYLE != 'scale' or True:
            bi = int(bt * SR); L = int(beat * SR * 0.9)
            if bi + L > N: L = N - bi
            if L <= 0: continue
            st = np.arange(L) / SR
            bass[bi:bi + L] += np.sin(2 * np.pi * note(root - 12) * st) * env(L, 0.005, beat * 0.5) * 0.9
    k += 1; t0 += chord_len

# filter automation on the pad: closed (tension) -> open after reveal
cut = np.full(N, 3200.0)
if STYLE == 'scale':
    cut = np.where(t_all < open_t, 650 + 350 * (t_all / max(open_t, 1)), 2600)
    ramp = (t_all >= open_t - 1.9) & (t_all < open_t)
    cut[ramp] = 1000 + 1600 * ((t_all[ramp] - (open_t - 1.9)) / 1.9) ** 2
out_pad = np.zeros(N); blk = 256
sos_cache = {}
zi = None
for i in range(0, N, blk):
    f = int(cut[i] // 50 * 50)
    sos = sos_cache.setdefault(f, butter(2, f, 'low', fs=SR, output='sos'))
    if zi is None: zi = sosfilt_zi(sos) * 0
    out_pad[i:i + blk], zi = sosfilt(sos, pad[i:i + blk], zi=zi)
pad = out_pad

# drums
drums = np.zeros(N)
kt = tt(0.35); kf = 120 * np.exp(-kt * 28) + 46
kick = np.sin(2 * np.pi * np.cumsum(kf) / SR) * env(len(kt), 0.001, 0.12)
hat = hp(rng.standard_normal(int(SR * 0.05)), 7000) * env(int(SR * 0.05), 0.0005, 0.012)
clap = bp(rng.standard_normal(int(SR * 0.2)), 900, 5000) * env(int(SR * 0.2), 0.001, 0.06)
nbeats = int((DUR + 0.6) / beat)
for b in range(nbeats):
    bt = b * beat
    if STYLE == 'scale':
        # half-time feel in tension, full groove after reveal
        if bt < open_t and b % 2 == 1: continue
        if drop_t and drop_t - 0.05 < bt < drop_t + beat * 0.5: pass
    place(drums, kick, bt, 0.85)
    place(kick_env, np.ones(int(SR * 0.01)), bt)
    place(drums, hat, bt + beat / 2, 0.22)
    if STYLE != 'scale' and b % 2 == 1: place(drums, clap, bt, 0.28)
    if STYLE == 'scale' and bt >= open_t and b % 2 == 1: place(drums, clap, bt, 0.18)

# sidechain duck from kick
duck = np.ones(N)
for b in range(nbeats):
    i = int(b * beat * SR); L = int(SR * beat * 0.8)
    if i >= N: break
    L = min(L, N - i)
    if STYLE == 'scale' and b * beat < open_t and b % 2 == 1: continue
    d = 1 - 0.55 * np.exp(-np.arange(L) / SR / 0.09)
    duck[i:i + L] = np.minimum(duck[i:i + L], d)

music = pad * 0.55 * duck + lp(bass, 400) * 0.55 * duck + drums * 0.6
# music fades in/out
fade = np.minimum(1, t_all / 0.08) * np.clip((DUR + 0.3 - t_all) / 0.6, 0, 1)
music *= fade
# duck music under alarms/hits a little
mix = music * 0.6 + sfx * 0.85
mix = hp(mix, 30)
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.89
st = np.stack([mix, mix], 1)
# subtle stereo width on pad via tiny delay
st[:, 1] = np.roll(mix, int(0.0007 * SR))
wavfile.write(out, SR, (st[: int(SR * DUR)] * 32767).astype(np.int16))
print('wrote', out)
