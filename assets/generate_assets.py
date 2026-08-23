#!/usr/bin/env python3
"""Generate the profile README's SVG plates.

Every graphic the README shows is built here and committed, so the profile
never depends on a third-party badge or stats service staying online.

Design language — SpaceX (see DESIGN.md tokens below). The system is an
exercise in negation: pure black canvas, white uppercase D-DIN display set in
tight leading and wide positive tracking, 1px hairline chrome, and the imagery
itself as the only decoration. There is no accent colour, and that rule is
load-bearing. Depth is photographic; here the photography is the kinematic
linework and the rendered PyBullet captures the README embeds alongside.

    python3 assets/generate_assets.py
"""

import base64
import math
from pathlib import Path

OUT = Path(__file__).parent

# colors ---------------------------------------------------------------------
NIGHT = "#000000"          # canvas-night
NIGHT_SOFT = "#0a0a0a"     # canvas-night-soft — barely-lifted separation
ON = "#ffffff"             # on-primary
ON_MUTE = "#f0f0fa"        # on-primary-mute
HAIR = "#3a3a3f"           # hairline-on-dark

# typography -----------------------------------------------------------------
# D-DIN-Bold for display, D-DIN regular for UI. The fallback chain prioritises
# width compression over ornament, exactly as the brand specifies. No mono.
DISPLAY = "'D-DIN-Bold','D-DIN Condensed','Arial Narrow',Arial,Verdana,sans-serif"
UI = "'D-DIN','Arial Narrow',Arial,Verdana,sans-serif"

RADIUS = 4      # rounded.xs — chrome
PILL = 32       # rounded.pill — the one ghost CTA silhouette

# Order matters: a media query adds no specificity, so the base rule must come
# first or it silently overrides the reduced-motion override.
REDUCE = ('<style>.still{display:none}'
          '@media (prefers-reduced-motion:reduce){'
          '.motion{display:none}.still{display:block}}</style>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


_NARROW = set("iljtfrI.,:;'|!()[]{}/ ")
_WIDE = set("mwMW@")


def w(s, size, bold=False, ls=0.0):
    """Text width, sized for the widest fallback in the font chain, never the
    narrowest — the condensed DIN cut may not resolve on the viewer's machine."""
    total = 0.0
    for ch in s:
        if ch in _NARROW:
            total += 0.30
        elif ch in _WIDE:
            total += 0.92
        elif ch.isupper() or ch.isdigit():
            total += 0.68
        else:
            total += 0.55
    return total * size * (1.05 if bold else 1.0) + len(s) * ls


def write(name, body):
    (OUT / name).write_text(body.strip() + "\n", encoding="utf-8")
    print(f"  {name}")


# ---------------------------------------------------------------------------
# Type helpers — every tier from the brand's hierarchy table
# ---------------------------------------------------------------------------
def display(x, y, text, size=80, fill=ON, anchor="start"):
    """display-xxl/xl/lg — uppercase, weight 700, positive tracking at 0.02em."""
    return (f'\n  <text x="{x:.0f}" y="{y:.0f}" font-family="{DISPLAY}" font-size="{size}" '
            f'font-weight="700" fill="{fill}" letter-spacing="{size * 0.02:.2f}" '
            f'text-anchor="{anchor}">{esc(text.upper())}</text>')


def micro(x, y, text, fill=ON_MUTE, size=12, op=0.62, anchor="start"):
    """micro-cap — all-caps eyebrow microtext, +0.96px tracking."""
    return (f'\n  <text x="{x:.0f}" y="{y:.0f}" font-family="{UI}" font-size="{size}" '
            f'fill="{fill}" fill-opacity="{op}" letter-spacing="0.96" '
            f'text-anchor="{anchor}">{esc(text.upper())}</text>')


def body(x, y, text, size=16, fill=ON_MUTE, op=1.0, weight=400, anchor="start"):
    """body-lg/md — +0.32px tracking."""
    return (f'\n  <text x="{x:.0f}" y="{y:.0f}" font-family="{UI}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" fill-opacity="{op}" letter-spacing="0.32" '
            f'text-anchor="{anchor}">{esc(text)}</text>')


def ghost_pill(x, y, text, size=13, h=26):
    """button-ghost-on-dark — 1px white outline, never filled, never coloured."""
    tw = w(text.upper(), size, bold=True, ls=1.17)
    pw = tw + 28
    return (f'\n  <rect x="{x:.0f}" y="{y:.0f}" width="{pw:.0f}" height="{h}" rx="{h / 2:.0f}" '
            f'fill="none" stroke="{ON}" stroke-opacity="0.55" stroke-width="1"/>'
            f'\n  <text x="{x + pw / 2:.0f}" y="{y + h / 2 + 4.5:.0f}" text-anchor="middle" '
            f'font-family="{UI}" font-size="{size}" font-weight="700" fill="{ON}" '
            f'letter-spacing="1.17">{esc(text.upper())}</text>')


def hairline(x1, y, x2, op=1.0):
    return (f'\n  <line x1="{x1:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y:.0f}" '
            f'stroke="{HAIR}" stroke-opacity="{op}" stroke-width="1"/>')


def plate(W, H, content, ground=NIGHT, eyebrow=None, eyebrow_right=None, label=""):
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H:.0f}" viewBox="0 0 {W} {H:.0f}"
     role="img" aria-label="{esc(label)}">
  <rect width="{W}" height="{H:.0f}" rx="{RADIUS}" fill="{ground}"/>
{micro(24, 30, eyebrow) if eyebrow else ""}
{micro(W - 24, 30, eyebrow_right, anchor="end") if eyebrow_right else ""}
{content}
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1:.0f}" rx="{RADIUS}" fill="none"
        stroke="{HAIR}"/>
</svg>"""


# ---------------------------------------------------------------------------
# The hero image. Illustration is not part of this design language — depth is
# photographic — so the hero is a real ManipulaPy render, matted off its
# PyBullet checkerboard by assets/extract_robot.py. It is inlined as a data URI
# because an SVG loaded through <img> is a sandboxed context: it may not fetch
# external files, so a relative href would silently render nothing.
# ---------------------------------------------------------------------------
ROBOT = OUT / "ur5.png"
ROBOT_W, ROBOT_H = 720, 377


def robot_image(x, y, width):
    if not ROBOT.exists():
        raise SystemExit("assets/ur5.png is missing — run assets/extract_robot.py first")
    b64 = base64.b64encode(ROBOT.read_bytes()).decode("ascii")
    h = width * ROBOT_H / ROBOT_W
    return (f'\n  <image x="{x:.0f}" y="{y:.0f}" width="{width:.0f}" height="{h:.1f}" '
            f'preserveAspectRatio="xMidYMid meet" '
            f'href="data:image/png;base64,{b64}"/>')


# ---------------------------------------------------------------------------
# header.svg — the hero band
# ---------------------------------------------------------------------------
def header():
    W, H = 1200, 280
    c = robot_image(786, 46, 390)
    c += display(24, 142, "boelnasr", 80)
    c += micro(26, 172, "robot manipulators · kinematics · dynamics · control", op=0.72)
    c += body(26, 210, "Open-source tooling that makes the math of robot arms usable.", 16)
    c += micro(1176, 264, "UR5 / PyBullet / ManipulaPy", anchor="end", op=0.45)
    return plate(W, H, c, eyebrow="github.com/boelnasr", eyebrow_right="Germany",
                 label="boelnasr — robot manipulators, kinematics, dynamics, control")


# ---------------------------------------------------------------------------
# typing.svg — the one moment of motion outside the hero
# ---------------------------------------------------------------------------
def typing():
    lines = [
        "screw theory, from first principles",
        "kinematics / dynamics / planning / control",
        "differentiable on numpy, cupy, pytorch, jax",
        "physics-informed networks for robot motion",
        "cad / urdf / ros 2, end to end",
    ]
    W, H, FS = 1200, 52, 17
    n, per = len(lines), 3.4
    T = per * n
    c = f"  {REDUCE}\n"
    w0 = w(lines[0].upper(), FS, ls=1.6)
    c += f'  <g class="still">{micro((W - w0) / 2, 33, lines[0], op=0.9, size=FS)}</g>\n'
    c += '  <g class="motion">'
    for i, ln in enumerate(lines):
        tw = w(ln.upper(), FS, ls=1.6)
        x0 = (W - tw) / 2
        s, e = i / n, (i + 1) / n
        typed = s + 0.42 * (e - s)
        kt = f"0;{s:.4f};{typed:.4f};{e - 0.03 / n:.4f};{e:.4f};1"
        c += f"""
    <defs><clipPath id="c{i}"><rect x="{x0:.1f}" y="0" width="0" height="{H}">
      <animate attributeName="width" dur="{T}s" repeatCount="indefinite" keyTimes="{kt}"
        values="0;0;{tw:.1f};{tw:.1f};{tw:.1f};{tw:.1f}"/></rect></clipPath></defs>
    <g clip-path="url(#c{i})" opacity="0">
      <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite"
        keyTimes="{kt}" values="0;1;1;1;0;0"/>{micro(x0, 33, ln, op=0.9, size=FS)}
    </g>
    <rect y="20" width="11" height="2" fill="{ON}" opacity="0">
      <animate attributeName="x" dur="{T}s" repeatCount="indefinite" keyTimes="{kt}"
        values="{x0:.1f};{x0:.1f};{x0 + tw + 4:.1f};{x0 + tw + 4:.1f};{x0 + tw + 4:.1f};{x0 + tw + 4:.1f}"/>
      <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite"
        keyTimes="{kt}" values="0;1;1;1;0;0"/>
    </rect>"""
    c += "\n  </g>"
    return plate(W, H, c, ground=NIGHT_SOFT, label="; ".join(lines))


# ---------------------------------------------------------------------------
# rule.svg — a 1px hairline. The brand's only divider.
# ---------------------------------------------------------------------------
def rule():
    W, H = 1200, 24
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"
     role="presentation">{hairline(0, H / 2, W)}
</svg>"""


# ---------------------------------------------------------------------------
# stack.svg — dense factual rows, hairline separated
# ---------------------------------------------------------------------------
def stack():
    groups = [
        ("Languages", [("Python", 1), ("C", 0), ("C++", 0), ("MATLAB", 0), ("CMake", 0)]),
        ("Robotics", [("ROS 2 Humble", 1), ("MoveIt 2", 1), ("PyBullet", 1),
                      ("URDF / xacro", 0), ("CoppeliaSim", 0), ("Screw theory / SE(3)", 1)]),
        ("Numerical", [("NumPy", 1), ("SciPy", 0), ("CUDA / Numba", 1), ("CuPy", 0),
                       ("PyTorch", 1), ("JAX", 1), ("scikit-learn", 0), ("OpenCV / YOLO", 0)]),
        ("Engineering", [("pytest", 1), ("GitHub Actions", 1), ("Sphinx / RTD", 0),
                         ("Docker", 0), ("Linux", 0), ("PyPI releases", 0)]),
    ]
    W, PAD, GUT, FS, GAP = 1200, 24, 176, 16, 40.0
    x0 = PAD + GUT
    avail = W - x0 - PAD

    c, y = "", 76
    for gi, (label, items) in enumerate(groups):
        rows, cur, cw = [], [], 0.0
        for name, core in items:
            iw = w(name, FS, bool(core))
            add = iw + (GAP if cur else 0)
            if cur and cw + add > avail:
                rows.append(cur)
                cur, cw = [], 0.0
                add = iw
            cur.append((name, core, iw))
            cw += add
        if cur:
            rows.append(cur)

        if gi:
            c += hairline(PAD, y - 24, W - PAD)
        c += micro(PAD, y + 1, label, op=0.55)

        ry = y
        for row in rows:
            spans = ""
            for i, (name, core, _iw) in enumerate(row):
                if i:
                    spans += f'<tspan fill="{HAIR}">   ·   </tspan>'
                spans += (f'<tspan font-weight="{700 if core else 400}" '
                          f'fill="{ON if core else ON_MUTE}" '
                          f'fill-opacity="{1.0 if core else 0.6}">{esc(name)}</tspan>')
            c += (f'\n  <text x="{x0}" y="{ry:.0f}" font-family="{UI}" font-size="{FS}" '
                  f'letter-spacing="0.32">{spans}</text>')
            ry += 28
        y = ry + 22

    c += micro(PAD, y - 6, "bold marks what the work is built on", op=0.4, size=11)
    return plate(W, y + 14, c, eyebrow="toolbox", eyebrow_right="index",
                 label="Toolbox")


# ---------------------------------------------------------------------------
# figures.svg
# ---------------------------------------------------------------------------
def figures():
    rows = [
        ("25", "robot models bundled", "UR / KUKA / Franka / Kinova / ABB"),
        ("4", "array backends", "NumPy / CuPy / PyTorch / JAX"),
        ("100&#215;", "faster inverse dynamics", "CUDA kernels, auto-engaged on size"),
        ("4", "IK solver strategies", "DLS / SQP / TRAC-IK / multi-start"),
        ("385", "tests green in cad2urdf", "CLI / GUI / MCP server"),
        ("3", "PINN tasks, one physics source", "dynamics / IK / trajectory"),
    ]
    W, PAD = 1200, 24
    colw = (W - 2 * PAD) / 2
    rh, top = 82, 70
    c = ""
    for i, (num, label, note) in enumerate(rows):
        cx = PAD + (i % 2) * colw
        cy = top + (i // 2) * rh
        c += hairline(cx, cy, cx + colw - 28)
        c += (f'\n  <text x="{cx + 104:.0f}" y="{cy + 50:.0f}" text-anchor="end" '
              f'font-family="{DISPLAY}" font-size="46" font-weight="700" fill="{ON}" '
              f'letter-spacing="0.92" style="font-variant-numeric:tabular-nums">{num}</text>')
        c += body(cx + 126, cy + 36, label, 16, fill=ON, weight=700)
        c += micro(cx + 126, cy + 58, note, op=0.5)
    return plate(W, top + 3 * rh + 20, c, eyebrow="by the numbers", eyebrow_right="figures",
                 label="By the numbers")


# ---------------------------------------------------------------------------
# card-*.svg — hairline band, ghost pill role, imagery as the only ornament
# ---------------------------------------------------------------------------
def _seg(p, q, rp=0.0, rq=0.0, op=0.4, sw=1.3):
    """A link that stops at each node's edge instead of running under it."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    if L < 1e-6:
        return ""
    ux, uy = dx / L, dy / L
    return (f'<line x1="{p[0] + ux * rp:.1f}" y1="{p[1] + uy * rp:.1f}" '
            f'x2="{q[0] - ux * rq:.1f}" y2="{q[1] - uy * rq:.1f}" stroke="{ON}" '
            f'stroke-opacity="{op}" stroke-width="{sw}"/>')


def _node(x, y, r=3.4, sw=1.5, op=1.0):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{NIGHT}" stroke="{ON}" '
            f'stroke-opacity="{op}" stroke-width="{sw}"/>')


def glyph_arm(x, y):
    """The drafting angle-dimension mark — two rays, a swept arc, a vertex pin.
    Rotation is what the library is about, and the rays keep it from reading as
    a signal icon the way bare nested arcs do."""
    vx, vy = x - 20, y + 16
    ray = 50.0
    a = math.radians(-52)
    tip = (vx + ray * math.cos(a), vy + ray * math.sin(a))
    out = (f'<path d="M{vx},{vy} L{vx + ray:.1f},{vy} M{vx},{vy} L{tip[0]:.1f},{tip[1]:.1f}" '
           f'fill="none" stroke="{ON}" stroke-opacity="0.85" stroke-width="1.7" '
           f'stroke-linecap="round"/>')
    for r, op in ((15, 0.85), (23, 0.4)):
        s0 = (vx + r, vy)
        s1 = (vx + r * math.cos(a), vy + r * math.sin(a))
        out += (f'<path d="M{s0[0]:.1f},{s0[1]:.1f} A{r},{r} 0 0 0 {s1[0]:.1f},{s1[1]:.1f}" '
                f'fill="none" stroke="{ON}" stroke-opacity="{op}" stroke-width="1.5"/>')
    return out + f'<circle cx="{vx}" cy="{vy}" r="2.8" fill="{ON}"/>'


def glyph_net(x, y):
    """3-2-1 network: the residual collapsing to one physics loss."""
    left = [(x, y - 16), (x, y), (x, y + 16)]
    mid = [(x + 26, y - 9), (x + 26, y + 9)]
    out = [(x + 52, y)]
    s = ""
    for a in left:
        for b in mid:
            s += _seg(a, b, 3.4, 3.4)
    for a in mid:
        for b in out:
            s += _seg(a, b, 3.4, 4.2)
    for cx, cy in left + mid:
        s += _node(cx, cy)
    return s + _node(out[0][0], out[0][1], r=4.2, sw=1.8)


def glyph_tree(x, y):
    """An isometric solid resolving into a kinematic tree."""
    s = (f'<path d="M{x},{y - 11} l13,-7 l13,7 l0,15 l-13,7 l-13,-7 Z" fill="none" '
         f'stroke="{ON}" stroke-opacity="0.55" stroke-width="1.4" stroke-linejoin="round"/>'
         f'<path d="M{x},{y - 11} l13,7 l13,-7 M{x + 13},{y - 4} l0,15" fill="none" '
         f'stroke="{ON}" stroke-opacity="0.55" stroke-width="1.4"/>')
    s += (f'<path d="M{x + 33},{y + 4} l9,0 M{x + 38},{y} l4,4 l-4,4" fill="none" '
          f'stroke="{ON}" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>')
    root = (x + 51, y + 4)
    hub = (x + 62, y + 4)
    kids = [(x + 74, y - 8), (x + 74, y + 16)]
    s += _seg(root, hub, 3.2, 0, op=0.75, sw=1.4)
    for k in kids:
        s += (f'<path d="M{hub[0]},{hub[1]} L{hub[0]},{k[1]} L{k[0] - 3.2},{k[1]}" '
              f'fill="none" stroke="{ON}" stroke-opacity="0.75" stroke-width="1.4"/>')
    s += _node(*root)
    for k in kids:
        s += _node(*k, r=3.2)
    return s


def glyph_agents(x, y):
    """Three actors reporting to one centralized critic."""
    critic = (x + 22, y + 15)
    s = ""
    for i in range(3):
        a = (x + i * 22, y - 16)
        s += _seg(a, critic, 4.2, 7.5, op=0.4)
    for i in range(3):
        s += _node(x + i * 22, y - 16, r=4.2, sw=1.6)
    return s + _node(critic[0], critic[1], r=7.5, sw=1.9)


CARDS = [
    ("manipulapy", "ManipulaPy", "library", glyph_arm,
     ["The full manipulator stack behind one API — kinematics,",
      "dynamics, control, planning, simulation, perception.",
      "GPU kernels engage on size; 25 robots bundled."],
     ["Python", "PyPI", "Docs", "JOSS review"]),
    ("pinn", "manipulapy-pinn", "research", glyph_net,
     ["Physics-informed networks for manipulators, every",
      "residual differentiated live through real kinematics",
      "and dynamics — no hand-derived approximations."],
     ["PyTorch", "Forward dynamics", "IK", "Trajectory"]),
    ("cad2urdf", "cad2urdf", "tool", glyph_tree,
     ["CAD assemblies to ROS 2-ready URDF packages. STEP and",
      "IGES import, geometry-based joint inference, inertia",
      "from meshes. CLI, PyQt6/VTK GUI, and MCP server."],
     ["Python", "v1.0.0", "385 tests"]),
    ("ikrl", "IK_RL", "experiment", glyph_agents,
     ["Multi-agent PPO for inverse kinematics — one actor per",
      "joint, centralized critic, GAE, per-joint clip params",
      "and dynamic difficulty, on a KUKA IIWA in PyBullet."],
     ["PyTorch", "MAPPO", "PyBullet"]),
]


def card(key, title, role, glyph, desc, meta):
    W, H = 588, 216
    c = ghost_pill(24, 24, role)
    c += display(24, 92, title, 27)
    c += f'\n  <g>{glyph(W - 108, 62)}</g>'
    for i, ln in enumerate(desc):
        c += body(24, 122 + i * 21, ln, 14, op=0.66)
    c += hairline(24, H - 44, W - 24)
    c += micro(24, H - 20, "   /   ".join(meta), op=0.62)
    return plate(W, H, c, ground=NIGHT_SOFT, label=title)


# ---------------------------------------------------------------------------
# footer.svg — footer-dark: micro-cap columns, caption row
# ---------------------------------------------------------------------------
def footer():
    cells = [("drawn by", "boelnasr", 250),
             ("contact", "aboelnasr1997@gmail.com", 340),
             ("repository", "github.com/boelnasr", 300),
             ("open to", "swarm · planning · diff-sim", 310)]
    W, H, PAD = 1200, 92, 24
    c, x = "", PAD
    for i, (label, value, cw) in enumerate(cells):
        if i:
            c += (f'\n  <line x1="{x:.0f}" y1="24" x2="{x:.0f}" y2="{H - 24}" '
                  f'stroke="{HAIR}" stroke-width="1"/>')
        c += micro(x + 20, 42, label, op=0.45)
        c += body(x + 20, 66, value, 15, fill=ON)
        x += cw
    return plate(W, H, c, label="Contact")


if __name__ == "__main__":
    print("plates:")
    write("header.svg", header())
    write("typing.svg", typing())
    write("rule.svg", rule())
    write("stack.svg", stack())
    write("figures.svg", figures())
    write("footer.svg", footer())
    for key, title, role, glyph, desc, meta in CARDS:
        write(f"card-{key}.svg", card(key, title, role, glyph, desc, meta))
