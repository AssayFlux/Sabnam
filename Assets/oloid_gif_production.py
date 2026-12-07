#!/usr/bin/env python3
"""
oloid_roll_gif.py  -  a real oloid rolling without slipping, engraved with a guilloche pattern.
Transparent-background GIF (also WebP / APNG / PNG frames / single still).  Fully customisable.

Install:   pip install numpy scipy pillow

QUICK START
    python oloid_roll_gif.py                                   # gold, "weave" guilloche, 1080 px -> oloid_roll.gif
    python oloid_roll_gif.py --color "#3a86ff" --pattern lattice --speed 2
    python oloid_roll_gif.py --color rose --pattern rosette --lines 48 --waves 9 --amp 0.08
    python oloid_roll_gif.py --color silver --pattern grid --finish mirror --bg "#101018"
    python oloid_roll_gif.py --pattern none --color emerald --size 720          # plain smooth oloid
    python oloid_roll_gif.py --still 0.3 --size 2000 -o still.png               # one hi-res transparent PNG
    python oloid_roll_gif.py --webp --apng --size 800                           # full-alpha formats (smooth edges)

PATTERNS (--pattern)
    weave      two mirrored sine families -> interlaced guilloche (the original look)
    wave       one family of sine waves                moire     two families with slightly different frequency
    lattice    left + right spirals -> diamond cross-hatch      grid      rings x meridians
    rings      engraved rings around the long axis      meridians lines running along the body
    scallop    fish-scale arches                        zigzag    basket weave (triangle waves)
    rosette    phase-drifting waves -> rosette bunching  none      smooth gold only

SPEED   --speed 2 = twice as fast.   or set --period (seconds per roll cycle) and --fps directly.
        --reverse rolls the other way.  (GIF frame delays are multiples of 10 ms: 25 / 33 / 50 fps work best.)

ADD YOUR OWN PATTERN (Python)
    import oloid_roll_gif as O
    def mypattern(c):                      # c has .lines .waves .amp .harmonic .pitch .phase .npts
        th = np.linspace(0, 2*np.pi, c.npts, endpoint=False)
        fam = [(th, y0 + c.amp*np.sin(c.waves*th), True) for y0 in np.linspace(-1.3, 1.3, c.lines)]
        return [fam]                       # list of families; each curve = (theta, y, closed)
    O.PATTERNS["mine"] = mypattern;  O.DEFAULTS["mine"] = dict(lines=50, waves=12, amp=0.05)
    O.OloidRoller(color="teal", pattern="mine").save_gif("mine.gif")
    # theta = angle around the long axis, y = position along it (|y| < 1.45)

API
    r = O.OloidRoller(color="gold", pattern="weave", speed=1, size=1080)
    r.frame(0.25)            # PIL RGBA image at 25 % of the roll cycle
    r.save_gif("a.gif"); r.save_webp("a.webp"); r.save_apng("a.png"); r.save_frames("frames/")
"""
import argparse
import math
import os
import sys
import time
from types import SimpleNamespace

import numpy as np
from PIL import Image, ImageDraw
from scipy.spatial import ConvexHull

R = 1.0
Z = np.array([0.0, 0.0, 1.0])
YLIM = 1.45

NAMED = {
    "gold": (238, 176, 40), "silver": (176, 184, 196), "copper": (200, 112, 64), "bronze": (176, 128, 64),
    "rose": (232, 96, 130), "red": (214, 54, 56), "orange": (240, 140, 40), "yellow": (244, 206, 52),
    "green": (66, 170, 96), "emerald": (24, 160, 120), "teal": (28, 160, 168), "cyan": (60, 200, 230),
    "blue": (58, 120, 230), "navy": (36, 60, 140), "violet": (140, 90, 220), "purple": (150, 60, 170),
    "pink": (244, 130, 190), "graphite": (90, 96, 108), "black": (40, 40, 48), "white": (240, 242, 246),
}
FINISH = {"metal": (0.42, 0.85), "mirror": (0.80, 1.00), "satin": (0.20, 0.40), "matte": (0.03, 0.10), "glass": (0.55, 0.60)}


def parse_color(c):
    if c is None:
        return None
    if isinstance(c, (tuple, list, np.ndarray)):
        return tuple(int(v) for v in c[:3])
    c = str(c).strip().lower()
    if c in NAMED:
        return NAMED[c]
    if c.startswith("#"):
        h = c[1:]
        h = "".join(ch * 2 for ch in h) if len(h) == 3 else h
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    if "," in c:
        return tuple(int(float(v)) for v in c.split(","))[:3]
    raise ValueError(f"unknown colour {c!r}: use a name {sorted(NAMED)}, '#rrggbb' or 'r,g,b'")


# =============================================================================================
#  1.  ROLLING PHYSICS  (no-slip rolling: rotate about the contact segment, settle on the floor)
# =============================================================================================
def rodrigues(axis, a):
    axis = axis / np.linalg.norm(axis)
    Kx = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + np.sin(a) * Kx + (1 - np.cos(a)) * (Kx @ Kx)


def contact_points(Rb):
    """Body-frame support points of the two generating circles for floor normal Z."""
    q = Rb.T @ Z
    u1 = -np.array([q[0], q[1]]) / np.hypot(q[0], q[1])
    b1 = np.array([R * u1[0], -R / 2 + R * u1[1], 0.0])
    u2 = -np.array([q[1], q[2]]) / np.hypot(q[1], q[2])
    b2 = np.array([0.0, R / 2 + R * u2[0], R * u2[1]])
    return b1, b2, u1


def _gap(Rb, p):
    b1, b2, _ = contact_points(Rb)
    return (Rb @ b1 + p)[2] - (Rb @ b2 + p)[2]


def _settle(Rb, p):
    for _ in range(4):
        b1, b2, _ = contact_points(Rb)
        x0, x1 = Rb @ b1 + p, Rb @ b2 + p
        e = np.cross(Z, x1 - x0)
        if np.linalg.norm(e) < 1e-12:
            break
        m = 0.5 * (x0 + x1)

        def F(a):
            Ra = rodrigues(e, a)
            return _gap(Ra @ Rb, m + Ra @ (p - m))

        f0 = F(0.0)
        if abs(f0) < 1e-12:
            break
        a = -f0 / ((F(1e-6) - f0) / 1e-6)
        Ra = rodrigues(e, a)
        Rb, p = Ra @ Rb, m + Ra @ (p - m)
    b1, b2, _ = contact_points(Rb)
    p = p.copy()
    p[2] -= min((Rb @ b1 + p)[2], (Rb @ b2 + p)[2])
    return Rb, p


def simulate(dtheta=0.004, steps=6000):
    Rb = rodrigues(np.array([1.0, 0, 0]), 0.9) @ rodrigues(np.array([0, 0, 1.0]), 0.3)
    Rb, p = _settle(Rb, np.zeros(3))
    Rs, ps, th = [Rb], [p], [0.0]
    _, _, u1 = contact_points(Rb)
    th0 = prev = np.arctan2(u1[1], u1[0]); un = th0
    for _ in range(steps):
        b1, b2, _ = contact_points(Rb)
        x0, x1 = Rb @ b1 + p, Rb @ b2 + p
        Ro = rodrigues(x1 - x0, dtheta)
        Rb, p = _settle(Ro @ Rb, x0 + Ro @ (p - x0))
        _, _, u1 = contact_points(Rb)
        a = np.arctan2(u1[1], u1[0])
        un += (a - prev + np.pi) % (2 * np.pi) - np.pi
        prev = a
        Rs.append(Rb); ps.append(p); th.append(un - th0)
    return np.array(Rs), np.array(ps), np.array(th)


# =============================================================================================
#  2.  GUILLOCHE PATTERNS   (curves in surface coordinates:  theta = angle about the long axis,
#                            y = position along it;  each curve = (theta, y, closed))
# =============================================================================================
def _ys(k, n):
    return -1.40 + 2.80 * k / max(1, n - 1)


def _taper(y0):
    return max(0.35, math.sqrt(max(0.0, 1 - (y0 / 1.5) ** 2)))


def _th(c):
    return np.linspace(0, 2 * np.pi, c.npts, endpoint=False)


def _tri(x):
    return (2 / np.pi) * np.arcsin(np.sin(x))


def pat_weave(c):
    th, out = _th(c), []
    for sign in (1, -1):
        out.append([(th, _ys(k, c.lines) + sign * c.amp * _taper(_ys(k, c.lines)) *
                     (np.sin(c.waves * th) + c.harmonic * np.sin(3 * c.waves * th + 0.6)), True) for k in range(c.lines)])
    return out


def pat_wave(c):
    th = _th(c)
    return [[(th, _ys(k, c.lines) + c.amp * _taper(_ys(k, c.lines)) *
              (np.sin(c.waves * th) + c.harmonic * np.sin(3 * c.waves * th + 0.6)), True) for k in range(c.lines)]]


def pat_moire(c):
    th, h = _th(c), 1.4 / max(1, c.lines - 1)
    f0 = [(th, _ys(k, c.lines) + c.amp * _taper(_ys(k, c.lines)) * np.sin(c.waves * th), True) for k in range(c.lines)]
    f1 = [(th, _ys(k, c.lines) + h + c.amp * _taper(_ys(k, c.lines)) * np.sin((c.waves + 2) * th), True) for k in range(c.lines)]
    return [f0, f1]


def pat_lattice(c):
    out, T = [], 2 * YLIM / c.pitch
    n = max(300, int(c.npts * T / (2 * np.pi)))
    t = np.linspace(0, T, n)
    for sign in (1, -1):
        fam = []
        for k in range(c.lines):
            th = 2 * np.pi * k / c.lines + t
            y = (-YLIM + c.pitch * t) if sign > 0 else (YLIM - c.pitch * t)
            fam.append((th, y, False))
        out.append(fam)
    return out


def pat_rings(c):
    th, h = _th(c), 1.4 / max(1, c.lines - 1)
    f0 = [(th, _ys(k, c.lines) + c.amp * np.sin(c.waves * th) * 0.3, True) for k in range(c.lines)]
    f1 = [(th, _ys(k, c.lines) + h + c.amp * np.sin(c.waves * th) * 0.3, True) for k in range(c.lines)]
    return [f0, f1]


def _meridians(c, n, off=0.0):
    y = np.linspace(-YLIM, YLIM, 500)
    return [(2 * np.pi * (k + off) / n + c.amp * 2 * np.sin(c.waves * y * np.pi / YLIM), y, False) for k in range(n)]


def pat_meridians(c):
    return [_meridians(c, c.lines), _meridians(c, c.lines, 0.5)]


def pat_grid(c):
    th = _th(c)
    return [[(th, _ys(k, c.lines), True) for k in range(c.lines)], _meridians(c, int(c.lines * 1.4))]


def pat_scallop(c):
    th, h = _th(c), 1.4 / max(1, c.lines - 1)
    f0 = [(th, _ys(k, c.lines) + c.amp * _taper(_ys(k, c.lines)) * np.abs(np.sin(c.waves * th / 2)), True) for k in range(c.lines)]
    f1 = [(th, _ys(k, c.lines) + h + c.amp * _taper(_ys(k, c.lines)) * np.abs(np.sin(c.waves * th / 2 + np.pi / 2)), True) for k in range(c.lines)]
    return [f0, f1]


def pat_zigzag(c):
    th, out = _th(c), []
    for sign in (1, -1):
        out.append([(th, _ys(k, c.lines) + sign * c.amp * _taper(_ys(k, c.lines)) * _tri(c.waves * th), True) for k in range(c.lines)])
    return out


def pat_rosette(c):
    th, out = _th(c), []
    for sign in (1, -1):
        out.append([(th, _ys(k, c.lines) + c.amp * _taper(_ys(k, c.lines)) *
                     (np.sin(c.waves * th + sign * k * c.phase) + 0.5 * np.sin(2 * c.waves * th - sign * k * c.phase)), True)
                    for k in range(c.lines)])
    return out


PATTERNS = {"weave": pat_weave, "wave": pat_wave, "moire": pat_moire, "lattice": pat_lattice, "rings": pat_rings,
            "meridians": pat_meridians, "grid": pat_grid, "scallop": pat_scallop, "zigzag": pat_zigzag,
            "rosette": pat_rosette, "none": None}
DEFAULTS = {   # lines, waves, amp, harmonic, pitch, phase
    "weave": dict(lines=60, waves=15, amp=0.058, harmonic=0.16), "wave": dict(lines=60, waves=15, amp=0.058, harmonic=0.16),
    "moire": dict(lines=60, waves=14, amp=0.05), "lattice": dict(lines=40, pitch=0.30),
    "rings": dict(lines=70, waves=10, amp=0.0), "meridians": dict(lines=70, waves=0, amp=0.0),
    "grid": dict(lines=48), "scallop": dict(lines=40, waves=24, amp=0.07), "zigzag": dict(lines=44, waves=18, amp=0.06),
    "rosette": dict(lines=48, waves=8, amp=0.07, phase=0.4),
}

# --- surface lookup: for (theta, y) find the point on the oloid surface (ray from the long axis)
_MESH = {}


def _mesh(n):
    if n in _MESH:
        return _MESH[n]
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    C1 = np.stack([R * np.cos(t), -R / 2 + R * np.sin(t), 0 * t], 1)
    C2 = np.stack([0 * t, R / 2 + R * np.cos(t), R * np.sin(t)], 1)
    pts = np.vstack([C1, C2])
    hull = ConvexHull(pts)
    tri = hull.simplices
    cen = pts[tri].mean(1)
    nb = np.cross(pts[tri[:, 1]] - pts[tri[:, 0]], pts[tri[:, 2]] - pts[tri[:, 0]])
    nb /= np.linalg.norm(nb, axis=1, keepdims=True)
    nb *= np.sign(np.einsum("ij,ij->i", nb, cen))[:, None]
    _MESH[n] = (pts, tri, cen, nb, hull.equations[:, :3], hull.equations[:, 3])
    return _MESH[n]


def _surface_point(EQ_N, EQ_O, y, theta):
    o = np.stack([0 * y, y, 0 * y], -1)
    d = np.stack([np.cos(theta), 0 * theta, np.sin(theta)], -1)
    num, den = -(o @ EQ_N.T + EQ_O), d @ EQ_N.T
    with np.errstate(divide="ignore", invalid="ignore"):
        tt = np.where(den > 1e-9, num / den, np.inf)
    fi = tt.argmin(1)
    tmin = tt[np.arange(len(y)), fi]
    ok = np.isfinite(tmin) & (num.min(1) > 0) & (np.abs(y) < YLIM)
    return o + tmin[:, None] * d, EQ_N[fi], ok


def _smooth(A, w, closed):
    pad = w // 2
    Ap = np.concatenate([A[-pad:], A, A[:pad]], 0) if closed else np.pad(A, ((pad, pad), (0, 0)), mode="edge")
    ker = np.ones(w) / w
    return np.stack([np.convolve(Ap[:, c], ker, mode="valid") for c in range(A.shape[1])], 1)


def _runs(Q, vis):
    d = np.diff(np.concatenate([[0], vis.astype(np.int8), [0]]))
    return [Q[a:b] for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)) if b - a > 1]


# =============================================================================================
#  3.  THE ROLLER
# =============================================================================================
class OloidRoller:
    def __init__(self, color="gold", pattern="weave", size=1080, ss=4, mesh=240,
                 speed=1.0, period=None, fps=30, reverse=False,
                 elev=26.0, azim=-62.0, distance=6.6, margin=0.05, bg=None,
                 finish="metal", metal=None, spec=None, light=(-0.45, -0.35, 0.82),
                 lines=None, waves=None, amp=None, harmonic=None, pitch=None, phase=None, density=1.0, detail=1.0,
                 line_color=None, line_color2=None, line_alpha=0.67, line_alpha2=0.53, line_width=1.2,
                 sim_step=0.004, verbose=True):
        self.size, self.ss, self.fps, self.reverse, self.verbose = size, ss, fps, reverse, verbose
        self.base = np.array(parse_color(color), float)
        self.bg = parse_color(bg)
        m_, s_ = FINISH.get(finish, FINISH["metal"])
        self.metal = m_ if metal is None else metal
        self.spec = s_ if spec is None else spec
        self.light = np.array(light, float); self.light /= np.linalg.norm(self.light)
        self.elev, self.azim, self.dist = np.deg2rad(elev), np.deg2rad(azim), distance
        self.period = (4.0 / speed) if period is None else period
        self.nf = max(8, int(round(self.period * fps)))
        self.line_width = line_width

        # --- physics: one exact rolling period (contact point returns to its start)
        self._log("simulating rolling ...")
        Rs, ps, th = simulate(sim_step, int(8 * 0.004 / sim_step * 1000))
        idx = [i for i in range(1, len(th)) if th[i - 1] < 0 <= th[i]]
        self.K = idx[0]
        self.Rs, self.ps = Rs[: 2 * self.K + 1], ps[: 2 * self.K + 1]
        D = self.Rs[self.K] @ self.Rs[0].T
        al = np.arctan2(D[1, 0], D[0, 0])
        self.Rz = np.array([[np.cos(al), -np.sin(al), 0], [np.sin(al), np.cos(al), 0], [0, 0, 1]])
        self.t_off = self.ps[self.K] - self.Rz @ self.ps[0]

        # --- mesh + colours
        self.pts, self.tri, self.cen, self.nb, self.EQ_N, self.EQ_O = _mesh(mesh)
        ty = np.clip((self.cen[:, 1] + 1.5) / 3.0, 0, 1)[:, None]
        lo, hi = self.base * 0.95, self.base + (255 - self.base) * 0.40
        self.grad = lo[None] * (1 - ty) + hi[None] * ty
        self.env_c = self.base + (255 - self.base) * 0.75
        self.spec_c = self.base + (255 - self.base) * 0.92
        self.rim_c = self.base * 0.9

        # --- pattern
        self.pattern = pattern
        self.fams = []
        self.styles = []
        if pattern != "none":
            if pattern not in PATTERNS:
                raise ValueError(f"unknown pattern {pattern!r}; choose from {sorted(PATTERNS)}")
            cfg = dict(lines=60, waves=15, amp=0.058, harmonic=0.16, pitch=0.30, phase=0.4)
            cfg.update(DEFAULTS.get(pattern, {}))
            for k, v in dict(lines=lines, waves=waves, amp=amp, harmonic=harmonic, pitch=pitch, phase=phase).items():
                if v is not None:
                    cfg[k] = v
            cfg["lines"] = max(2, int(round(cfg["lines"] * density)))
            cfg["waves"] = int(round(cfg["waves"] * density)) if cfg["waves"] else 0
            cfg["npts"] = int(1500 * detail)
            self._log(f"building '{pattern}' guilloche ({cfg['lines']} lines) ...")
            c = SimpleNamespace(**cfg)
            dark = parse_color(line_color) or tuple(self.base * 0.38)
            light_ = parse_color(line_color2) or tuple(self.base + (255 - self.base) * 0.80)
            self.styles = [(tuple(int(v) for v in dark), line_alpha), (tuple(int(v) for v in light_), line_alpha2)]
            for fam in PATTERNS[pattern](c):
                curves = []
                for th_, y_, closed in fam:
                    P, N, ok = _surface_point(self.EQ_N, self.EQ_O, np.asarray(y_), np.asarray(th_))
                    P, N = _smooth(P, 9, closed), _smooth(N, 9, closed)
                    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
                    ok = _smooth(ok[:, None].astype(float), 9, closed)[:, 0] > 0.999
                    if closed:
                        P, N, ok = np.vstack([P, P[:1]]), np.vstack([N, N[:1]]), np.append(ok, ok[0])
                    curves.append((P, N, ok))
                self.fams.append(curves)
        self._fit(margin)

    def _log(self, s):
        if self.verbose:
            print(s, flush=True)

    # ---- camera
    def _state(self, t):
        t = (1.0 - (t % 1.0)) % 1.0 if self.reverse else t % 1.0
        k = self.K + int(round(t * self.K))
        return self.Rz.T @ self.Rs[k], self.Rz.T @ (self.ps[k] - self.t_off)

    def _camera(self, target):
        e, a = self.elev, self.azim
        cam = target + self.dist * np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
        f = target - cam; f /= np.linalg.norm(f)
        r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r)
        return cam, f, r, np.cross(r, f)

    def _proj(self, P, cam, f, r, u, k):
        P = np.atleast_2d(P) - cam
        zc = P @ f
        return np.stack([k * (self.CX + self.FOC * (P @ r) / zc), k * (self.CY - self.FOC * (P @ u) / zc)], 1)

    def _fit(self, margin):
        self.CX = self.CY = 0.0; self.FOC = 1.0
        xs, ys = [], []
        for i in range(48):
            Rb, p = self._state(i / 48)
            q = self._proj((self.pts @ Rb.T) + p, *self._camera(p.copy()), 1.0)
            xs += [q[:, 0].min(), q[:, 0].max()]; ys += [q[:, 1].min(), q[:, 1].max()]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        avail = self.size * (1 - 2 * margin)
        self.FOC = min(avail / (x1 - x0), avail / (y1 - y0))
        self.CX = self.size / 2 - self.FOC * (x0 + x1) / 2
        self.CY = self.size / 2 - self.FOC * (y0 + y1) / 2

    # ---- one frame
    def frame(self, t):
        """RGBA PIL image at progress t in [0,1) of the roll cycle."""
        Rb, p = self._state(t)
        cam, f, r, u = self._camera(p.copy())
        ss, Wp = self.ss, self.size * self.ss
        img = Image.new("RGBA", (Wp, Wp), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        wp = (self.pts @ Rb.T) + p
        S = self._proj(wp, cam, f, r, u, ss)

        nw, cw = self.nb @ Rb.T, self.cen @ Rb.T + p
        view = cam - cw; view /= np.linalg.norm(view, axis=1, keepdims=True)
        ndv = np.einsum("ij,ij->i", nw, view)
        lam = np.clip(nw @ self.light, 0, None)
        refl = 2 * ndv[:, None] * nw - view
        env = 0.5 + 0.5 * refl[:, 2]
        half = self.light[None] + view; half /= np.linalg.norm(half, axis=1, keepdims=True)
        sp = np.clip(np.einsum("ij,ij->i", nw, half), 0, None) ** 40
        rim = (1 - np.clip(ndv, 0, None)) ** 2.5
        col = self.grad * (0.26 + 0.70 * lam ** 1.2)[:, None] + self.env_c * (self.metal * env ** 3)[:, None] \
            + self.spec_c * (self.spec * sp)[:, None] + self.rim_c * (0.10 * rim)[:, None]
        col = np.clip(col, 0, 255).astype(int)
        for ti in np.argsort(-((cw - cam) @ f)):
            if ndv[ti] > 0:
                c = tuple(col[ti]) + (255,)
                d.polygon([tuple(S[v]) for v in self.tri[ti]], fill=c, outline=c)

        if self.fams:
            ov = Image.new("RGBA", (Wp, Wp), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            wid = max(1, int(round(self.line_width * ss)))
            for fam, (rgb, al) in zip(self.fams, self.styles):
                fill = rgb + (int(255 * al),)
                for P, N, ok in fam:
                    wpp = P @ Rb.T + p
                    vis = ok & (np.einsum("ij,ij->i", N @ Rb.T, cam - wpp) > 0.10)
                    if not vis.any():
                        continue
                    Q = self._proj(wpp, cam, f, r, u, ss)
                    for run in _runs(Q, vis):
                        od.line([tuple(q) for q in run], fill=fill, width=wid)
            img = Image.alpha_composite(img, ov)

        out = img.convert("RGBa").resize((self.size, self.size), Image.LANCZOS).convert("RGBA")
        if self.bg is not None:
            bgi = Image.new("RGBA", out.size, tuple(self.bg) + (255,)); bgi.alpha_composite(out); out = bgi
        return out

    def frames(self):
        for i in range(self.nf):
            if self.verbose and i % 10 == 0:
                print(f"  frame {i + 1}/{self.nf}", flush=True)
            yield self.frame(i / self.nf)

    # ---- exporters
    def save_gif(self, path, frames=None):
        fr = frames or list(self.frames())
        _write_gif(fr, path, max(20, int(round(1000 / self.fps / 10)) * 10), transparent=self.bg is None)
        self._log(f"wrote {path}  ({os.path.getsize(path) / 1e6:.1f} MB)")

    def save_webp(self, path, frames=None, quality=100):
        fr = frames or list(self.frames())
        kw = dict(lossless=True) if quality >= 100 else dict(quality=quality, method=4)
        fr[0].save(path, save_all=True, append_images=fr[1:], duration=int(1000 / self.fps), loop=0, **kw)
        self._log(f"wrote {path}  ({os.path.getsize(path) / 1e6:.1f} MB)")

    def save_apng(self, path, frames=None):
        fr = frames or list(self.frames())
        fr[0].save(path, format="PNG", save_all=True, append_images=fr[1:], duration=int(1000 / self.fps), loop=0)
        self._log(f"wrote {path}  ({os.path.getsize(path) / 1e6:.1f} MB)")

    def save_frames(self, folder, frames=None):
        os.makedirs(folder, exist_ok=True)
        for i, im in enumerate(frames or self.frames()):
            im.save(os.path.join(folder, f"frame_{i:04d}.png"))
        self._log(f"wrote {self.nf} PNG frames to {folder}/")


def _write_gif(frames, path, delay_ms, transparent=True):
    """GIF writer with a shared 255-colour palette + 1 transparent index (no dithering = no shimmer)."""
    rng = np.random.default_rng(0)
    pick = [frames[i] for i in np.linspace(0, len(frames) - 1, min(8, len(frames))).astype(int)]
    px = []
    for im in pick:
        a = np.asarray(im)
        m = a[..., 3] > 127
        v = a[..., :3][m]
        if len(v):
            px.append(v[rng.choice(len(v), min(60000, len(v)), replace=False)])
    px = np.concatenate(px)
    side = int(math.ceil(math.sqrt(len(px))))
    px = np.vstack([px, np.zeros((side * side - len(px), 3), np.uint8) + px[0]])
    pal = Image.fromarray(px.reshape(side, side, 3).astype(np.uint8)).quantize(colors=255 if transparent else 256, method=Image.Quantize.MEDIANCUT)
    out = []
    for im in frames:
        q = im.convert("RGB").quantize(palette=pal, dither=Image.Dither.NONE)
        if transparent:
            mask = Image.fromarray(((np.asarray(im)[..., 3] < 128) * 255).astype(np.uint8))
            q.paste(255, mask=mask)
        out.append(q)
    kw = dict(transparency=255, disposal=2) if transparent else dict(disposal=1)
    out[0].save(path, save_all=True, append_images=out[1:], duration=delay_ms, loop=0, optimize=False, **kw)


# =============================================================================================
#  4.  COMMAND LINE
# =============================================================================================
def main(argv=None):
    ap = argparse.ArgumentParser(description="Rolling guilloche oloid -> transparent GIF", formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    ap.add_argument("-o", "--out", default="oloid_roll.gif")
    g = ap.add_argument_group("look")
    g.add_argument("--color", default="gold", help=f"name {sorted(NAMED)} | #rrggbb | r,g,b")
    g.add_argument("--finish", choices=sorted(FINISH), default="metal"); g.add_argument("--metal", type=float); g.add_argument("--spec", type=float)
    g.add_argument("--bg", help="solid background colour (default: transparent)")
    g.add_argument("--size", type=int, default=1080, help="output size in pixels (square)")
    g.add_argument("--ss", type=int, default=4, help="supersampling (quality vs time)")
    g.add_argument("--mesh", type=int, default=240, help="surface smoothness")
    p = ap.add_argument_group("guilloche")
    p.add_argument("--pattern", default="weave", choices=sorted(PATTERNS))
    p.add_argument("--lines", type=int); p.add_argument("--waves", type=int); p.add_argument("--amp", type=float)
    p.add_argument("--harmonic", type=float); p.add_argument("--pitch", type=float, help="lattice spiral steepness"); p.add_argument("--phase", type=float)
    p.add_argument("--density", type=float, default=1.0, help="multiplies lines and waves (finer / coarser)")
    p.add_argument("--detail", type=float, default=1.0, help="points per curve (smoothness)")
    p.add_argument("--line-color"); p.add_argument("--line-color2")
    p.add_argument("--line-alpha", type=float, default=0.67); p.add_argument("--line-alpha2", type=float, default=0.53)
    p.add_argument("--line-width", type=float, default=1.2, help="engraving line width in output pixels")
    m = ap.add_argument_group("motion & camera")
    m.add_argument("--speed", type=float, default=1.0, help="roll speed multiplier"); m.add_argument("--period", type=float, help="seconds per roll cycle (overrides --speed)")
    m.add_argument("--fps", type=int, default=30); m.add_argument("--reverse", action="store_true")
    m.add_argument("--elev", type=float, default=26); m.add_argument("--azim", type=float, default=-62)
    m.add_argument("--distance", type=float, default=6.6, help="camera distance (smaller = stronger perspective)")
    o = ap.add_argument_group("outputs")
    o.add_argument("--webp", action="store_true", help="also write animated WebP (full alpha)")
    o.add_argument("--apng", action="store_true", help="also write animated PNG (full alpha)")
    o.add_argument("--frames", metavar="DIR", help="also write PNG frames")
    o.add_argument("--still", type=float, metavar="T", help="write ONE transparent PNG at cycle position T in [0,1) and exit")
    a = ap.parse_args(argv)

    rl = OloidRoller(color=a.color, pattern=a.pattern, size=a.size, ss=a.ss, mesh=a.mesh, speed=a.speed, period=a.period,
                     fps=a.fps, reverse=a.reverse, elev=a.elev, azim=a.azim, distance=a.distance, bg=a.bg, finish=a.finish,
                     metal=a.metal, spec=a.spec, lines=a.lines, waves=a.waves, amp=a.amp, harmonic=a.harmonic, pitch=a.pitch,
                     phase=a.phase, density=a.density, detail=a.detail, line_color=a.line_color, line_color2=a.line_color2,
                     line_alpha=a.line_alpha, line_alpha2=a.line_alpha2, line_width=a.line_width)
    if a.still is not None:
        out = a.out if a.out.lower().endswith(".png") else os.path.splitext(a.out)[0] + ".png"
        rl.frame(a.still).save(out); print("wrote", out); return
    t0 = time.time()
    fr = list(rl.frames())
    stem = os.path.splitext(a.out)[0]
    rl.save_gif(a.out, fr)
    if a.webp: rl.save_webp(stem + ".webp", fr)
    if a.apng: rl.save_apng(stem + "_apng.png", fr)
    if a.frames: rl.save_frames(a.frames, fr)
    print(f"done in {time.time() - t0:.0f}s  ({rl.nf} frames, {rl.period:.2f}s per roll cycle @ {rl.fps} fps)")


if __name__ == "__main__":
    main()
