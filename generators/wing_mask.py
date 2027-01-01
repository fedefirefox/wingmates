"""WingMates · original generator · CC BY-NC 4.0
https://creativecommons.org/licenses/by-nc/4.0/
Generate an anatomical wing mask. Red carries the branching vessels and
green carries the capillary net. Space colonisation follows Runions et al.
Thickness follows Murray's law. Coordinates are centimetres.
"""
from pathlib import Path
import sys
if len(sys.argv) != 2 or not sys.argv[1].endswith(".png") or Path(sys.argv[1]).exists():
    raise SystemExit("Supply a new .png path")

import numpy as np
from scipy.spatial import cKDTree, Voronoi
from PIL import Image
W, H, PX = 4096, 2090, 960/4096
R = np.random.default_rng(23)
h = (145.6, 431.2); a = np.array
ARM = [(128.8, 61.6), (84., 210.6), (151.2, 401.), h]; F1 = [h, (124.9, 589.), (83.8, 741.3), (22.9, 886.9)]; F2 = [h, (61.2, 567.2), (-39.6, 689.6), (-155.8, 797.6)]; F3 = [h, (-54.9, 546.4), (-274.4, 619.4)]; F4 = [h, (-81., 455.8), (-308., 434.6)]
E = [(22., 887.), (-15., 840.), (-75., 808.), (-155., 798.), (-152., 735.), (-185., 675.), (-274., 619.), (-258., 560.), (-262., 500.), (-308., 434.), (-230., 350.), (-170., 240.), (-145., 160.), (-145., 90.)]
# each field: its outline, and the bones its vessels come from with the way they start (towards the free edge)
FIELD = [(F1+E[:4]+F2[::-1], [(F1, .62), (F2, .38)]), (F2+E[3:7]+F3[::-1], [(F2, .55), (F3, .45)]), (F3+E[6:10]+F4[::-1], [(F3, .5), (F4, .5)]), (ARM+F4+E[9:]+[(-145., 40.), (128., 40.)], [(ARM, .70), (F4, .30)])]


def inside(p, poly):
    q = a(poly); n = len(q); c = np.zeros(len(p), bool); j = n-1
    for i in range(n):
        t = ((q[i, 1] > p[:, 1]) != (q[j, 1] > p[:, 1])); s = (q[j, 0]-q[i, 0])*(p[:, 1]-q[i, 1])/(q[j, 1]-q[i, 1]+1e-9)+q[i, 0]; c ^= t & (p[:, 0] < s); j = i
    return c


def along(line, gap):
    """Points on a row of bones, about 'gap' cm apart, with the direction of the bone"""
    q = a(line); s = np.linalg.norm(np.diff(q, axis=0), axis=1); at = np.r_[0, s.cumsum()]; k = np.arange(gap*.4, at[-1]-gap*.2, gap); k = np.clip(k+R.uniform(-.28, .28, len(k))*gap, 2, at[-1]-2); i = np.clip(np.searchsorted(at, k)-1, 0, len(s)-1)
    d = np.diff(q, axis=0)[i]/s[i, None]; return q[i]+d*(k-at[i])[:, None], d


def grow(outline, bones, points, reach, near, step, gap):
    poly = a(outline); lo, hi = poly.min(0), poly.max(0); P = R.uniform(lo, hi, (int(points*1.0), 2)); P = P[inside(P, outline)]
    N, Pa, Di = [], [], []
    for line, _ in bones:
        q, d = along(line, gap); mid = poly.mean(0); side = np.c_[-d[:, 1], d[:, 0]]; side *= np.sign(((mid-q)*side).sum(1))[:, None]; go = side*.75+d*.75; go /= np.linalg.norm(go, axis=1)[:, None]      # vessels leave the bone at a slant, towards the finger tip
        for x, g in zip(q, go): N.append(x+g*1.); Pa.append(-1); Di.append(g)
    N, Pa, Di = list(N), list(Pa), list(Di)
    for turn in range(700):
        if len(P) < 4: break
        X = a(N); dist, who = cKDTree(X).query(P, distance_upper_bound=reach); ok = np.isfinite(dist)
        if not ok.any(): break
        v = P[ok]-X[who[ok]]; v /= np.linalg.norm(v, axis=1)[:, None]+1e-9; S = np.zeros((len(X), 2)); np.add.at(S, who[ok], v); live = np.unique(who[ok]); new = []
        for i in live:
            g = S[i]; g = g/(np.linalg.norm(g)+1e-9)*.62+Di[i]*.38+R.normal(0, .13, 2); g /= np.linalg.norm(g)+1e-9; new.append((i, X[i]+g*step, g))
        q = a([n[1] for n in new]); far, _ = cKDTree(X).query(q); good = far > step*.55
        if not good.any(): break
        for n, k in zip(new, good):
            if k: N.append(n[1]); Pa.append(n[0]); Di.append(n[2])
        d2, _ = cKDTree(a(N)).query(P); P = P[d2 > near]
    X, Pa = a(N), a(Pa); r3 = np.zeros(len(X)); kids = np.bincount(Pa[Pa >= 0], minlength=len(X)); r3[kids == 0] = 1.
    for i in range(len(X)-1, -1, -1):
        if Pa[i] >= 0: r3[Pa[i]] += r3[i]
    # rounder ways: each point moves towards the middle of its neighbours
    for _ in range(3):
        m = X.copy(); t = Pa >= 0; ch = np.zeros_like(X); np.add.at(ch, Pa[t], X[t]); c = np.maximum(kids, 1)[:, None]; k = t & (kids > 0); m[k] = .5*X[k]+.25*X[Pa[k]]+.25*(ch/c)[k]; X = m
    return X, Pa, np.cbrt(r3)


def draw(img, A, B, ra, rb, dark, soft):
    """A tapering line with a soft side; the darkest line at a place wins"""
    for p, q, r, s, k in zip(A, B, ra, rb, dark):
        m = max(r, s)+soft*2; x0, x1 = min(p[0], q[0])-m, max(p[0], q[0])+m; y0, y1 = min(p[1], q[1])-m, max(p[1], q[1])+m
        i0, i1, j0, j1 = max(int(x0), 0), min(int(x1)+2, W), max(int(y0), 0), min(int(y1)+2, H)
        if i0 >= i1 or j0 >= j1: continue
        Y, X = np.mgrid[j0:j1, i0:i1].astype('f4'); e = q-p; t = np.clip(((X-p[0])*e[0]+(Y-p[1])*e[1])/(e@e+1e-6), 0, 1); d = np.hypot(X-p[0]-t*e[0], Y-p[1]-t*e[1]); w = r+(s-r)*t
        img[j0:j1, i0:i1] = np.maximum(img[j0:j1, i0:i1], k*np.exp(-np.maximum(d-w*.55, 0)**2/(2*(soft+.35*w)**2)))


pix = lambda p: np.c_[p[:, 1]/PX, (160-p[:, 0])/PX]
red, green = np.zeros((H, W), 'f4'), np.zeros((H, W), 'f4'); web = np.zeros((H, W), bool)
yy, xx = np.mgrid[0:H, 0:W:1]
for f, (outline, bones) in enumerate(FIELD):
    size = 9000 if f == 3 else 4500
    X, Pa, r = grow(outline, bones, size, 34., 5.2, 2.2, 47.); t = Pa >= 0; w = np.clip(.34*r**1.05, .22, 2.2)/PX          # half the width: 2 mm in the finest, 2 cm at the root
    k = np.clip(.40+.15*r, .40, 1.); draw(red, pix(X[t]), pix(X[Pa[t]]), w[t], w[Pa[t]], k[t], .9); print('field', f, 'points', len(X), 'thickest', round(float(r.max()), 1), flush=True)
    # the fine net: cells of about 5 cm between the vessels
    poly = a(outline); lo, hi = poly.min(0)-20, poly.max(0)+20; n = int(np.prod(hi-lo)/26.); S = R.uniform(lo, hi, (n, 2))
    for _ in range(2):          # a little more even
        V = Voronoi(S); S = a([V.vertices[g].mean(0) if g and -1 not in g else S[i] for i, g in enumerate(V.regions[j] for j in V.point_region)]); S = np.where(np.isfinite(S), S, 0); S = np.clip(S, lo, hi)
    V = Voronoi(S); e = a([v for v in V.ridge_vertices if -1 not in v]); A, B = V.vertices[e[:, 0]], V.vertices[e[:, 1]]; mid = (A+B)/2; ok = inside(mid, outline) & (np.linalg.norm(A-B, axis=1) < 12); A, B = A[ok], B[ok]; g = np.full(len(A), .30); draw(green, pix(A), pix(B), g*0+.45, g*0+.45, R.uniform(.35, .95, len(A)), .75)
from scipy.ndimage import gaussian_filter
red = np.maximum(red, np.clip(gaussian_filter(np.where(red > .55, red, 0), 13)*1.1, 0, .30))          # thicker skin on both sides of a great vessel
out = np.zeros((H, W, 3), 'u1'); out[..., 0] = np.clip(red*255, 0, 255); out[..., 1] = np.clip(green*255, 0, 255); Image.fromarray(out).resize((4096, 2048), Image.LANCZOS).save(sys.argv[1]); print('WRITTEN', sys.argv[1], 'share of vessels', round(float((red > .3).mean()), 3))
