#!/usr/bin/env python3
"""
oloid_svg.py  -  translucent 3D oloid  ->  SVG (true vector, transparent background) and PNG

The oloid is the convex hull of two unit circles in perpendicular planes whose centres are
one radius apart (C1: x^2+(y+R/2)^2=R^2, z=0   and   C2: x=0, (y-R/2)^2+z^2=R^2).

Install:   pip install numpy scipy            (add Pillow only if you want PNG output)

Quick use (command line)
    python oloid_svg.py                                   # gold, default angle  -> oloid.svg
    python oloid_svg.py --color "#3a86ff" --elev 20 --azim 50 -o blue.svg
    python oloid_svg.py --color silver --alpha 0.3 --rulings 36 --png 2.5
    python oloid_svg.py --color teal --perspective 7 --no-circles
    python oloid_svg.py --turntable 12 --color rose       # 12 distinct views (the shape repeats every 180 deg)

Quick use (inside Python)
    from oloid_svg import make_oloid, to_svg, to_png
    sc = make_oloid(color="#c0392b", elev=25, azim=-40, roll=10, alpha=0.4, rulings=24)
    open("red.svg", "w").write(to_svg(sc));  to_png(sc, "red.png", scale=2)

Angles (degrees):  view = Rx(elev) @ Ry(azim) @ Rz(roll)    (body long axis = y, drawn upward)
    azim  : spin about the oloid's long axis        elev : tilt towards / away from you
    roll  : in-plane rotation of the picture        view : pass any 3x3 rotation matrix instead
"""
import argparse
import json
import sys

import numpy as np
from scipy.spatial import ConvexHull

R = 1.0

NAMED = {
    "gold": (238, 176, 40), "silver": (176, 184, 196), "copper": (200, 112, 64), "bronze": (176, 128, 64),
    "rose": (232, 96, 130), "red": (214, 54, 56), "orange": (240, 140, 40), "yellow": (244, 206, 52),
    "green": (66, 170, 96), "emerald": (24, 160, 120), "teal": (28, 160, 168), "cyan": (60, 200, 230),
    "blue": (58, 120, 230), "navy": (36, 60, 140), "violet": (140, 90, 220), "purple": (150, 60, 170),
    "pink": (244, 130, 190), "graphite": (90, 96, 108), "black": (40, 40, 48), "white": (240, 242, 246),
}


# --------------------------------------------------------------------------- helpers
def parse_color(c):
    if isinstance(c, (tuple, list, np.ndarray)):
        return tuple(int(v) for v in c[:3])
    c = str(c).strip().lower()
    if c in NAMED:
        return NAMED[c]
    if c.startswith("#"):
        h = c[1:]
        if len(h) == 3:
            h = "".join(ch * 2 for ch in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    if "," in c:
        return tuple(int(float(v)) for v in c.split(","))[:3]
    raise ValueError(f"unknown colour {c!r}; use a name {sorted(NAMED)}, '#rrggbb' or 'r,g,b'")


def hexc(c):
    return "#%02x%02x%02x" % tuple(int(max(0, min(255, v))) for v in c)


def rot(axis, deg):
    a = np.deg2rad(deg)
    c, s = np.cos(a), np.sin(a)
    return {"x": np.array([[1, 0, 0], [0, c, -s], [0, s, c]]),
            "y": np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]),
            "z": np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[axis]


def _runs(Q, mask):
    """Cyclic runs of True in `mask` -> list of point arrays (closed curves handled)."""
    if mask.all():
        return [np.vstack([Q, Q[:1]])]
    if not mask.any():
        return []
    k = int(np.flatnonzero(~mask)[0])
    Q2, m2 = np.roll(Q, -k, 0), np.roll(mask, -k)
    d = np.diff(np.concatenate([[0], m2.astype(np.int8), [0]]))
    out = []
    for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)):
        seg = Q2[a:min(b + 1, len(Q2))]
        if len(seg) > 1:
            out.append(seg)
    return out


# --------------------------------------------------------------------------- geometry
def _mesh(n):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    C1 = np.stack([R * np.cos(t), -R / 2 + R * np.sin(t), 0 * t], 1)
    C2 = np.stack([0 * t, R / 2 + R * np.cos(t), R * np.sin(t)], 1)
    pts = np.vstack([C1, C2])
    hull = ConvexHull(pts)
    tri = hull.simplices
    cen = pts[tri].mean(1)
    nrm = np.cross(pts[tri[:, 1]] - pts[tri[:, 0]], pts[tri[:, 2]] - pts[tri[:, 0]])
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)
    nrm *= np.sign(np.einsum("ij,ij->i", nrm, cen))[:, None]       # outward
    return pts, tri, cen, nrm


def make_oloid(color="gold", elev=30.0, azim=34.0, roll=0.0, view=None,
               size=1200, pad=0.07, tight=False,
               alpha=0.44, back_alpha=0.30,
               shade=True, light=(-0.40, 0.55, 0.73), spec=0.55, inner_dark=0.82,
               circles=True, hidden="dashed", rulings=0, silhouette=True,
               edge_color=None, edge_width=3.0, dash=(10, 8),
               perspective=None, background=None, resolution=180):
    """Build a scene description. Returns a dict that to_svg() / to_png() consume.

    color        name / '#rrggbb' / 'r,g,b' / (r,g,b)
    alpha        opacity of the outer (front) surface; back_alpha of the inner (far) surface. 1.0 = solid.
    shade        True = lit, shaded surface ; False = flat colour
    circles      draw the two generating circles ; hidden = 'dashed' | 'solid' | 'none' for their far halves
    rulings      number of straight generator lines (the segments the surface is made of); 0 = none
    perspective  None = orthographic (best for papers) ; or camera distance e.g. 6 for perspective
    tight        crop the canvas to the object instead of a square canvas
    background   None (transparent) or any colour for a solid background rectangle
    """
    base = np.array(parse_color(color), float)
    lo, hi = base * 0.80, base + (255 - base) * 0.45
    edge = np.array(parse_color(edge_color), float) if edge_color is not None else base * 0.50
    tint = base + (255 - base) * 0.85

    V = np.array(view, float) if view is not None else rot("x", elev) @ rot("y", azim) @ rot("z", roll)
    pts, tri, cen, nrm = _mesh(resolution)
    n = resolution
    L = np.array(light, float); L /= np.linalg.norm(L)
    cam = np.array([0, 0, perspective]) if perspective else None

    def to2d(A):
        B = A @ V.T
        if cam is not None:
            f = perspective / np.clip(perspective - B[:, 2], 1e-6, None)
            return B[:, :2] * f[:, None], B[:, 2]
        return B[:, :2], B[:, 2]

    xy, z = to2d(pts)
    # fit to canvas
    w0, h0 = np.ptp(xy[:, 0]), np.ptp(xy[:, 1])
    s = (1 - 2 * pad) * size / max(w0, h0)
    W = H = size
    if tight:
        W, H = int(round(w0 * s + 2 * pad * size)), int(round(h0 * s + 2 * pad * size))
    ox = W / 2 - s * (xy[:, 0].min() + xy[:, 0].max()) / 2
    oy = H / 2 + s * (xy[:, 1].min() + xy[:, 1].max()) / 2

    def P(A):
        q, zz = to2d(A)
        return np.stack([ox + s * q[:, 0], oy - s * q[:, 1]], 1), zz

    S, _ = P(pts)
    nv = nrm @ V.T
    cv = cen @ V.T
    facing = (nv[:, 2] > 0) if cam is None else (np.einsum("ij,ij->i", nv, cam - cv) > 0)

    def colour(nvec):
        if not shade:
            return np.tile(base, (len(nvec), 1))
        lam = np.clip(nvec @ L, 0, 1)
        half = L + np.array([0, 0, 1.0]); half /= np.linalg.norm(half)
        sp = np.clip(nvec @ half, 0, 1) ** 28
        c = lo[None] * (1 - lam[:, None]) + hi[None] * lam[:, None] + tint[None] * (spec * sp)[:, None]
        return np.clip(c, 0, 255)

    cF, cB = colour(nv), colour(-nv) * inner_dark
    front = [(S[tri[i]], cF[i]) for i in np.flatnonzero(facing)]
    back = [(S[tri[i]], cB[i]) for i in np.flatnonzero(~facing)]
    sil = S[ConvexHull(S).vertices]

    # generating circles
    circ = []
    if circles:
        m = 480
        t = np.linspace(0, 2 * np.pi, m, endpoint=False)
        for E in (np.stack([R * np.cos(t), -R / 2 + R * np.sin(t), 0 * t], 1),
                  np.stack([0 * t, R / 2 + R * np.cos(t), R * np.sin(t)], 1)):
            Q, zz = P(E)
            near = zz >= zz.mean()
            circ.append((_runs(Q, near), _runs(Q, ~near)))

    # rulings = hull edges joining C1 and C2
    rul_f, rul_b = [], []
    if rulings:
        edges = {}
        for ti, (a, b, c) in enumerate(tri):
            for u, v in ((a, b), (b, c), (c, a)):
                if (u < n) != (v < n):
                    key = (min(u, v), max(u, v))
                    edges.setdefault(key, []).append(ti)
        keys = sorted(edges)
        pick = np.unique(np.linspace(0, len(keys) - 1, rulings).round().astype(int))
        for k in pick:
            u, v = keys[k]
            seg = S[[u, v]]
            (rul_f if any(facing[t] for t in edges[keys[k]]) else rul_b).append(seg)

    return dict(W=W, H=H, front=front, back=back, sil=sil, circ=circ, rul_f=rul_f, rul_b=rul_b,
                edge=edge, edge_width=edge_width, dash=dash, hidden=hidden, silhouette=silhouette,
                alpha=alpha, back_alpha=back_alpha, background=background and parse_color(background),
                base=base)


# --------------------------------------------------------------------------- SVG writer
def _poly(p, c):
    h = hexc(c)
    return '<polygon points="%s" fill="%s" stroke="%s"/>' % (" ".join("%.2f,%.2f" % tuple(q) for q in p), h, h)


def _path(run):
    return '<path d="M%s"/>' % "L".join("%.1f %.1f" % tuple(q) for q in run)


def to_svg(sc, title="Translucent oloid"):
    W, H, e, ew = sc["W"], sc["H"], hexc(sc["edge"]), sc["edge_width"]
    d1, d2 = sc["dash"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}">',
         f"<title>{title}</title>",
         "<desc>Oloid: convex hull of two perpendicular circles. Orthographic/perspective 3D view, vector, transparent background.</desc>"]
    if sc["background"] is not None:
        o.append(f'<rect width="{W}" height="{H}" fill="{hexc(sc["background"])}"/>')
    o.append('<g id="oloid">')
    o.append(f'<g id="inner-faces" opacity="{sc["back_alpha"]}" stroke-width="1" stroke-linejoin="round">')
    o += [_poly(p, c) for p, c in sc["back"]]
    o.append("</g>")
    if sc["hidden"] != "none":
        dash = f' stroke-dasharray="{d1} {d2}"' if sc["hidden"] == "dashed" else ""
        o.append(f'<g id="hidden-curves" fill="none" stroke="{e}" stroke-opacity="0.75" stroke-width="{ew * 0.85:.2f}" stroke-linecap="round"{dash}>')
        for _, hid in sc["circ"]:
            o += [_path(r) for r in hid]
        o += [_path(r) for r in sc["rul_b"]]
        o.append("</g>")
    o.append(f'<g id="outer-faces" opacity="{sc["alpha"]}" stroke-width="1" stroke-linejoin="round">')
    o += [_poly(p, c) for p, c in sc["front"]]
    o.append("</g>")
    if sc["rul_f"]:
        o.append(f'<g id="rulings" fill="none" stroke="{e}" stroke-opacity="0.55" stroke-width="{ew * 0.35:.2f}" stroke-linecap="round">')
        o += [_path(r) for r in sc["rul_f"]]
        o.append("</g>")
    if sc["silhouette"]:
        o.append(f'<path id="silhouette" d="M{"L".join("%.1f %.1f" % tuple(q) for q in sc["sil"])}Z" fill="none" stroke="{e}" '
                 f'stroke-opacity="0.9" stroke-width="{ew}" stroke-linejoin="round"/>')
    if sc["circ"]:
        o.append(f'<g id="circles" fill="none" stroke="{e}" stroke-opacity="0.95" stroke-width="{ew}" stroke-linecap="round" stroke-linejoin="round">')
        for near, _ in sc["circ"]:
            o += [_path(r) for r in near]
        o.append("</g>")
    o.append("</g></svg>")
    return "\n".join(o)


# --------------------------------------------------------------------------- PNG writer (needs Pillow)
def to_png(sc, path, scale=2.0):
    """Raster copy of the same scene (transparent background). Pillow required."""
    from PIL import Image, ImageDraw
    ss = 2
    W, H = int(sc["W"] * scale), int(sc["H"] * scale)
    k = scale * ss
    L = (W * ss, H * ss)
    E = tuple(int(v) for v in sc["edge"])

    def faces(fl, op):
        im = Image.new("RGBA", L, (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for p, c in fl:
            col = tuple(int(v) for v in c) + (255,)
            d.polygon([tuple(q * k) for q in p], fill=col, outline=col)
        im.putalpha(im.getchannel("A").point(lambda v: int(v * op)))
        return im

    def lines(runs, alpha, width, dashed=False):
        im = Image.new("RGBA", L, (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for r in runs:
            Q = [tuple(q * k) for q in r]
            if dashed:
                for i in range(0, len(Q) - 8, 16):
                    d.line(Q[i:i + 9], fill=E + (int(255 * alpha),), width=max(1, int(width * k)))
            else:
                d.line(Q, fill=E + (int(255 * alpha),), width=max(1, int(width * k)), joint="curve")
        return im

    ew = sc["edge_width"]
    img = Image.new("RGBA", L, (0, 0, 0, 0))
    if sc["background"] is not None:
        img = Image.new("RGBA", L, tuple(sc["background"]) + (255,))
    img = Image.alpha_composite(img, faces(sc["back"], sc["back_alpha"]))
    if sc["hidden"] != "none":
        hid = [r for _, h in sc["circ"] for r in h] + list(sc["rul_b"])
        img = Image.alpha_composite(img, lines(hid, 0.75, ew * 0.85, sc["hidden"] == "dashed"))
    img = Image.alpha_composite(img, faces(sc["front"], sc["alpha"]))
    if sc["rul_f"]:
        img = Image.alpha_composite(img, lines(sc["rul_f"], 0.55, ew * 0.35))
    if sc["silhouette"]:
        img = Image.alpha_composite(img, lines([np.vstack([sc["sil"], sc["sil"][:1]])], 0.9, ew))
    if sc["circ"]:
        img = Image.alpha_composite(img, lines([r for n_, _ in sc["circ"] for r in n_], 0.95, ew))
    img.convert("RGBa").resize((W, H), Image.LANCZOS).convert("RGBA").save(path)


# --------------------------------------------------------------------------- CLI
def main(argv=None):
    ap = argparse.ArgumentParser(description="Translucent 3D oloid -> SVG / PNG", formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    ap.add_argument("-o", "--out", default="oloid.svg")
    ap.add_argument("--color", default="gold", help=f"name {sorted(NAMED)} | #rrggbb | r,g,b")
    ap.add_argument("--elev", type=float, default=30); ap.add_argument("--azim", type=float, default=34)
    ap.add_argument("--roll", type=float, default=0)
    ap.add_argument("--matrix", help="3x3 rotation as JSON, overrides elev/azim/roll")
    ap.add_argument("--alpha", type=float, default=0.44, help="outer surface opacity (1 = solid)")
    ap.add_argument("--back-alpha", type=float, default=0.30, help="inner/far surface opacity")
    ap.add_argument("--no-shade", action="store_true", help="flat colour, no lighting")
    ap.add_argument("--no-circles", action="store_true"); ap.add_argument("--no-silhouette", action="store_true")
    ap.add_argument("--hidden", choices=["dashed", "solid", "none"], default="dashed")
    ap.add_argument("--rulings", type=int, default=0, help="number of straight generator lines to draw")
    ap.add_argument("--edge-color"); ap.add_argument("--edge-width", type=float, default=3.0)
    ap.add_argument("--perspective", type=float, help="camera distance (omit for orthographic)")
    ap.add_argument("--bg", help="solid background colour (default transparent)")
    ap.add_argument("--size", type=int, default=1200); ap.add_argument("--tight", action="store_true")
    ap.add_argument("--res", type=int, default=180, help="mesh resolution")
    ap.add_argument("--png", type=float, nargs="?", const=2.0, help="also write PNG at this scale (default 2)")
    ap.add_argument("--turntable", type=int, help="write N distinct views spinning about the long axis (covers 180 deg)")
    a = ap.parse_args(argv)

    def build(azim):
        return make_oloid(color=a.color, elev=a.elev, azim=azim, roll=a.roll,
                          view=json.loads(a.matrix) if a.matrix else None, size=a.size, tight=a.tight,
                          alpha=a.alpha, back_alpha=a.back_alpha, shade=not a.no_shade,
                          circles=not a.no_circles, hidden=a.hidden, rulings=a.rulings,
                          silhouette=not a.no_silhouette, edge_color=a.edge_color, edge_width=a.edge_width,
                          perspective=a.perspective, background=a.bg, resolution=a.res)

    stem = a.out[:-4] if a.out.lower().endswith(".svg") else a.out
    angles = [a.azim + 180.0 * i / a.turntable for i in range(a.turntable)]   # oloid repeats every 180 deg if a.turntable else [a.azim]
    for i, az in enumerate(angles):
        sc = build(az)
        name = stem + (f"_{i:02d}" if a.turntable else "")
        open(name + ".svg", "w").write(to_svg(sc))
        msg = name + ".svg"
        if a.png:
            to_png(sc, name + ".png", a.png); msg += " + .png"
        print("wrote", msg)


if __name__ == "__main__":
    main()
