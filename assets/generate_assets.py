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

REDUCE = ('<style>@media (prefers-reduced-motion:reduce){'
          '.motion{display:none}.still{display:block}}.still{display:none}</style>')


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
            total += 0.84
        elif ch.isupper() or ch.isdigit():
            total += 0.60
        else:
            total += 0.51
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
# Kinematic study — real 3R planar forward kinematics, drawn in white
# ---------------------------------------------------------------------------
L1, L2, L3 = 78.0, 62.0, 30.0


def fk(t):
    a1 = math.radians(135 - 90 * t)
    a2 = a1 + math.radians(-60 + 40 * t)
    a3 = a2 + math.radians(-35 + 25 * t)
    p1 = (L1 * math.cos(a1), L1 * math.sin(a1))
    p2 = (p1[0] + L2 * math.cos(a2), p1[1] + L2 * math.sin(a2))
    p3 = (p2[0] + L3 * math.cos(a3), p2[1] + L3 * math.sin(a3))
    return [(0.0, 0.0)] + [(x, -y) for x, y in (p1, p2, p3)]


def pose_study(ox, oy, n=9):
    reach = L1 + L2 + L3
    a, b = math.radians(138), math.radians(42)
    out = (f'\n  <path d="M{ox + reach * math.cos(a):.1f},{oy - reach * math.sin(a):.1f} '
           f'A{reach},{reach} 0 0 1 {ox + reach * math.cos(b):.1f},'
           f'{oy - reach * math.sin(b):.1f}" fill="none" stroke="{ON}" stroke-opacity="0.22" '
           f'stroke-width="1" stroke-dasharray="3 5"/>')

    ee = []
    for k in range(n):
        t = k / (n - 1)
        pts = fk(t)
        ee.append((ox + pts[3][0], oy + pts[3][1]))
        if k == n - 1:
            continue
        d = " ".join(f"{'M' if i == 0 else 'L'}{ox + x:.1f},{oy + y:.1f}"
                     for i, (x, y) in enumerate(pts))
        out += (f'\n  <path d="{d}" fill="none" stroke="{ON}" '
                f'stroke-opacity="{0.10 + 0.20 * t:.3f}" stroke-width="2.4" '
                f'stroke-linecap="round"/>')

    trace = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in ee)
    live = fk(1.0)
    d = " ".join(f"{'M' if i == 0 else 'L'}{ox + x:.1f},{oy + y:.1f}"
                 for i, (x, y) in enumerate(live))
    joints = "".join(
        f'\n  <circle cx="{ox + x:.1f}" cy="{oy + y:.1f}" r="{4.5 if i else 5.5}" '
        f'fill="{NIGHT}" stroke="{ON}" stroke-width="2"/>'
        for i, (x, y) in enumerate(live[:3]))

    return f"""{out}
  <path id="trace" d="{trace}" fill="none" stroke="{ON}" stroke-opacity="0.4"
        stroke-width="1" stroke-dasharray="2 4"/>
  <path d="{d}" fill="none" stroke="{ON}" stroke-width="3" stroke-linecap="round"/>
{joints}
  <rect x="{ox - 26:.0f}" y="{oy - 1:.0f}" width="52" height="6" rx="1" fill="{ON}"
        fill-opacity="0.5"/>
  <circle class="still" cx="{ee[-1][0]:.1f}" cy="{ee[-1][1]:.1f}" r="4" fill="{ON}"/>
  <circle class="motion" r="4" fill="{ON}">
    <animateMotion dur="6s" repeatCount="indefinite" calcMode="linear"
      keyPoints="0;1;0" keyTimes="0;0.5;1"><mpath href="#trace"/></animateMotion>
  </circle>"""


# ---------------------------------------------------------------------------
# header.svg — the hero band
# ---------------------------------------------------------------------------
def header():
    W, H = 1200, 260
    c = f"  {REDUCE}"
    c += display(24, 132, "boelnasr", 80)
    c += micro(26, 162, "robot manipulators · kinematics · dynamics · control", op=0.72)
    c += body(26, 200, "Open-source tooling that makes the math of robot arms usable.", 16)
    c += pose_study(1046, 212)
    c += micro(1176, 244, "kinematic study / 3R planar", anchor="end", op=0.45)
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
    W, PAD, GUT, FS, GAP = 1200, 24, 176, 16, 34.0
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
            rx = x0
            for i, (name, core, iw) in enumerate(row):
                if i:
                    c += (f'\n  <text x="{rx + GAP / 2:.1f}" y="{ry:.0f}" text-anchor="middle" '
                          f'font-family="{UI}" font-size="{FS}" fill="{HAIR}">&#183;</text>')
                    rx += GAP
                c += body(rx, ry, name, FS, fill=ON if core else ON_MUTE,
                          op=1.0 if core else 0.6, weight=700 if core else 400)
                rx += iw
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
def glyph_arm(x, y):
    k = 0.44
    pts = [(x + px * k, y + py * k + 30) for px, py in fk(0.4)]
    d = " ".join(f"{'M' if i == 0 else 'L'}{px:.1f},{py:.1f}" for i, (px, py) in enumerate(pts))
    s = f'<path d="{d}" fill="none" stroke="{ON}" stroke-width="2.2" stroke-linecap="round"/>'
    for i, (px, py) in enumerate(pts[:3]):
        s += (f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{2.8 if i else 3.4}" fill="{NIGHT}" '
              f'stroke="{ON}" stroke-width="1.5"/>')
    return s + (f'<rect x="{x - 12:.0f}" y="{y + 28:.0f}" width="25" height="4" rx="1" '
                f'fill="{ON}" fill-opacity="0.5"/>')


def glyph_net(x, y):
    left = [(x, y - 16), (x, y), (x, y + 16)]
    mid = [(x + 24, y - 9), (x + 24, y + 9)]
    right = [(x + 48, y)]
    s = ""
    for a in left:
        for b in mid:
            s += (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{ON}" '
                  f'stroke-opacity="0.35" stroke-width="1"/>')
    for a in mid:
        for b in right:
            s += (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{ON}" '
                  f'stroke-opacity="0.35" stroke-width="1"/>')
    for cx, cy in left + mid + right:
        s += f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="{ON}"/>'
    return s


def glyph_tree(x, y):
    s = (f'<path d="M{x},{y - 14} l14,-7 l14,7 l0,16 l-14,7 l-14,-7 Z M{x},{y - 14} l14,7 '
         f'l14,-7 M{x + 14},{y - 7} l0,16" fill="none" stroke="{ON}" stroke-opacity="0.55" '
         f'stroke-width="1.3"/>')
    s += (f'<path d="M{x + 34},{y + 2} l10,0 M{x + 40},{y - 2} l4,4 l-4,4" fill="none" '
          f'stroke="{ON}" stroke-width="1.5"/>')
    rx = x + 52
    s += (f'<path d="M{rx},{y + 2} l10,0 M{rx + 10},{y + 2} l0,-12 l8,0 M{rx + 10},{y + 2} '
          f'l0,12 l8,0" fill="none" stroke="{ON}" stroke-width="1.4"/>')
    for cx, cy in ((rx, y + 2), (rx + 18, y - 10), (rx + 18, y + 14)):
        s += f'<circle cx="{cx}" cy="{cy}" r="2.8" fill="{ON}"/>'
    return s


def glyph_agents(x, y):
    s = ""
    for i in range(3):
        ax = x + i * 22
        s += (f'<circle cx="{ax}" cy="{y - 14}" r="4" fill="none" stroke="{ON}" '
              f'stroke-width="1.7"/>'
              f'<line x1="{ax}" y1="{y - 9}" x2="{x + 22}" y2="{y + 12}" stroke="{ON}" '
              f'stroke-opacity="0.35" stroke-width="1"/>')
    return s + (f'<circle cx="{x + 22}" cy="{y + 17}" r="7" fill="none" stroke="{ON}" '
                f'stroke-width="1.9"/>')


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
    c += f'\n  <g>{glyph(W - 104, 46)}</g>'
    for i, ln in enumerate(desc):
        c += body(24, 122 + i * 21, ln, 14, op=0.66)
    c += hairline(24, H - 44, W - 24)
    x = 24.0
    for i, t in enumerate(meta):
        if i:
            c += micro(x, H - 20, "/", op=0.3)
            x += w("/", 12, ls=0.96) + 12
        c += micro(x, H - 20, t, op=0.62)
        x += w(t.upper(), 12, ls=0.96) + 12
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
