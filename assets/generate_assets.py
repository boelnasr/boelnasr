#!/usr/bin/env python3
"""Generate the profile README's SVG assets.

Everything the README shows is built here and committed to the repo, so the
profile never depends on a third-party badge or stats service staying up.

    python3 assets/generate_assets.py
"""

from pathlib import Path

OUT = Path(__file__).parent

BG0, BG1 = "#0b1220", "#122036"
BORDER = "#1e3a5f"
CYAN, BLUE, VIOLET = "#00d3d8", "#3b82f6", "#a855f7"
TEXT, MUTED, DIM = "#e6edf3", "#9fb3c8", "#6b8199"

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def w_mono(s, size):
    return len(s) * size * 0.601


def w_sans(s, size, bold=False):
    return len(s) * size * (0.575 if bold else 0.535)


def write(name, body):
    (OUT / name).write_text(body.strip() + "\n", encoding="utf-8")
    print(f"  wrote {name}")



def wave_path(y, amp, period, total, close_y):
    """A seamless wave: `total` must be a multiple of `period` so translating the
    path by exactly one period loops without a visible seam."""
    half, x, sign, d = period / 2, 0.0, -1, f"M0,{y}"
    while x < total:
        d += f" Q{x + half / 2:.0f},{y + sign * amp:.0f} {x + half:.0f},{y}"
        x += half
        sign = -sign
    return d + f" L{total},{close_y} L0,{close_y} Z"


# --------------------------------------------------------------------------
# header.svg — animated banner with waves and a moving 3-link arm
# --------------------------------------------------------------------------
def header():
    W, H = 1200, 250
    wave = wave_path(y=60, amp=26, period=400, total=1600, close_y=210)
    waves = ""
    for i, (op, col, dur, dy) in enumerate(
        [(0.16, BLUE, "14s", 118), (0.22, CYAN, "10s", 132), (0.30, CYAN, "7s", 146)]
    ):
        waves += f"""
  <g opacity="{op}" transform="translate(0,{dy})">
    <path d="{wave}" fill="{col}">
      <animateTransform attributeName="transform" type="translate"
        values="0,0; -400,0" dur="{dur}" repeatCount="indefinite"/>
    </path>
  </g>"""

    # 3-link arm, base on the right, joints easing back and forth
    arm = f"""
  <g transform="translate(1042,196) scale(1.18)" stroke="{CYAN}" stroke-width="6.5"
     stroke-linecap="round" fill="none" opacity="0.92">
    <rect x="-30" y="4" width="60" height="10" rx="5" fill="{BLUE}" stroke="none" opacity="0.75"/>
    <g>
      <animateTransform attributeName="transform" type="rotate"
        values="-18;16;-18" dur="6s" repeatCount="indefinite" calcMode="spline"
        keyTimes="0;0.5;1" keySplines="0.4 0 0.6 1;0.4 0 0.6 1"/>
      <line x1="0" y1="0" x2="0" y2="-62"/>
      <circle cx="0" cy="0" r="8" fill="{BG0}" stroke="{CYAN}" stroke-width="4"/>
      <g transform="translate(0,-62)">
        <animateTransform attributeName="transform" type="rotate"
          values="34;-30;34" dur="6s" repeatCount="indefinite" calcMode="spline"
          keyTimes="0;0.5;1" keySplines="0.4 0 0.6 1;0.4 0 0.6 1"
          additive="sum"/>
        <line x1="0" y1="0" x2="0" y2="-50"/>
        <circle cx="0" cy="0" r="7" fill="{BG0}" stroke="{CYAN}" stroke-width="4"/>
        <g transform="translate(0,-50)">
          <animateTransform attributeName="transform" type="rotate"
            values="-26;30;-26" dur="6s" repeatCount="indefinite" calcMode="spline"
            keyTimes="0;0.5;1" keySplines="0.4 0 0.6 1;0.4 0 0.6 1" additive="sum"/>
          <line x1="0" y1="0" x2="0" y2="-30"/>
          <circle cx="0" cy="0" r="6" fill="{BG0}" stroke="{CYAN}" stroke-width="4"/>
          <path d="M-9,-30 L-9,-42 M9,-30 L9,-42" stroke-width="6"/>
        </g>
      </g>
    </g>
  </g>"""

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"
     role="img" aria-label="boelnasr — robotics, manipulator dynamics, differentiable simulation">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG0}"/>
      <stop offset="55%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="#0d2a44"/>
    </linearGradient>
    <linearGradient id="ttl" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="60%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{BLUE}"/>
    </linearGradient>
    <clipPath id="round"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  </defs>

  <g clip-path="url(#round)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <g opacity="0.5">
      <circle cx="120" cy="52" r="1.6" fill="{CYAN}">
        <animate attributeName="opacity" values="0.2;1;0.2" dur="3.5s" repeatCount="indefinite"/>
      </circle>
      <circle cx="330" cy="34" r="1.4" fill="{BLUE}">
        <animate attributeName="opacity" values="1;0.2;1" dur="4.2s" repeatCount="indefinite"/>
      </circle>
      <circle cx="880" cy="46" r="1.5" fill="{VIOLET}">
        <animate attributeName="opacity" values="0.3;1;0.3" dur="5s" repeatCount="indefinite"/>
      </circle>
    </g>
{waves}
{arm}
    <text x="64" y="112" font-family="{SANS}" font-size="62" font-weight="800"
          fill="url(#ttl)" letter-spacing="-1.5">boelnasr</text>
    <text x="66" y="146" font-family="{MONO}" font-size="16" fill="{MUTED}"
          letter-spacing="1.4">ROBOTICS &#183; MANIPULATOR DYNAMICS &#183; DIFFERENTIABLE SIMULATION</text>
    <rect x="66" y="164" width="300" height="3" rx="1.5" fill="url(#ttl)" opacity="0.9">
      <animate attributeName="opacity" values="0.45;1;0.45" dur="4s" repeatCount="indefinite"/>
    </rect>
  </g>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{BORDER}"/>
</svg>"""


# --------------------------------------------------------------------------
# typing.svg — cycling typewriter lines
# --------------------------------------------------------------------------
def typing():
    lines = [
        "Screw theory, from first principles.",
        "Kinematics → Dynamics → Planning → Control.",
        "Differentiable robotics: NumPy · CuPy · PyTorch · JAX.",
        "Physics-informed networks for robot motion.",
        "CAD → URDF → ROS 2, end to end.",
    ]
    W, H, FS = 1100, 58, 21
    n = len(lines)
    per = 3.4
    T = per * n
    body = ""
    for i, ln in enumerate(lines):
        tw = w_mono(ln, FS)
        x0 = (W - tw) / 2
        s, e = i / n, (i + 1) / n
        type_end = s + 0.42 * (e - s)
        hold_end = e - 0.03 / n
        kt = f"0;{s:.4f};{type_end:.4f};{hold_end:.4f};{e:.4f};1"
        body += f"""
  <defs>
    <clipPath id="c{i}">
      <rect x="{x0:.1f}" y="0" width="0" height="{H}">
        <animate attributeName="width" dur="{T}s" repeatCount="indefinite"
          keyTimes="{kt}" values="0;0;{tw:.1f};{tw:.1f};{tw:.1f};{tw:.1f}"/>
      </rect>
    </clipPath>
  </defs>
  <g clip-path="url(#c{i})" opacity="0">
    <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite"
      keyTimes="{kt}" values="0;1;1;1;0;0"/>
    <text x="{x0:.1f}" y="37" font-family="{MONO}" font-size="{FS}" font-weight="600"
          fill="{CYAN}">{esc(ln)}</text>
  </g>
  <rect y="18" width="2.5" height="24" fill="{CYAN}" opacity="0">
    <animate attributeName="x" dur="{T}s" repeatCount="indefinite"
      keyTimes="{kt}" values="{x0:.1f};{x0:.1f};{x0+tw:.1f};{x0+tw:.1f};{x0+tw:.1f};{x0+tw:.1f}"/>
    <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite"
      keyTimes="{kt}" values="0;1;1;1;0;0"/>
  </rect>"""
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"
     role="img" aria-label="{esc(' '.join(lines))}">
{body}
</svg>"""


# --------------------------------------------------------------------------
# divider.svg
# --------------------------------------------------------------------------
def divider():
    W = 1200
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="4" viewBox="0 0 {W} 4" role="presentation">
  <defs>
    <linearGradient id="d" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{BG0}" stop-opacity="0"/>
      <stop offset="25%" stop-color="{BLUE}"/>
      <stop offset="55%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sh" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="{W}" height="4" rx="2" fill="url(#d)"/>
  <rect y="0" width="220" height="4" rx="2" fill="url(#sh)" opacity="0.7">
    <animate attributeName="x" values="-220;{W}" dur="6s" repeatCount="indefinite"/>
  </rect>
</svg>"""


# --------------------------------------------------------------------------
# stack.svg — grouped technology chips
# --------------------------------------------------------------------------
def stack():
    groups = [
        ("Languages", [("Python", "#3776AB"), ("C", "#00599C"), ("C++", "#00599C"),
                       ("MATLAB", "#FF6F00"), ("CMake", "#0f9d58")]),
        ("Robotics", [("ROS 2 Humble", "#22A6F2"), ("MoveIt 2", "#0A6EBD"),
                      ("PyBullet", "#EE4C2C"), ("URDF / xacro", "#a855f7"),
                      ("CoppeliaSim", "#1B7F3B"), ("Screw theory / SE(3)", "#00d3d8")]),
        ("ML &amp; numerical", [("PyTorch", "#EE4C2C"), ("JAX", "#B24BF3"),
                                ("CUDA / Numba", "#76B900"), ("CuPy", "#26a69a"),
                                ("NumPy", "#4d77cf"), ("SciPy", "#8CAAE6"),
                                ("scikit-learn", "#F7931E"), ("OpenCV + YOLO", "#5C3EE8")]),
        ("Engineering", [("pytest", "#0A9EDC"), ("GitHub Actions", "#2088FF"),
                         ("Sphinx / RTD", "#8CA1AF"), ("Docker", "#2496ED"),
                         ("Linux", "#e3b341"), ("PyPI releases", "#3775A9")]),
    ]
    W, PAD, LABEL_W = 1200, 26, 168
    FS, CH, GAP, VGAP = 14, 32, 9, 12
    x_start = PAD + LABEL_W
    avail = W - x_start - PAD

    body, y = "", 26
    for label, chips in groups:
        rows, cur, cw = [], [], 0.0
        for name, col in chips:
            width = 16 + 8 + 9 + w_sans(name, FS, True) + 16
            if cur and cw + width + GAP > avail:
                rows.append(cur)
                cur, cw = [], 0.0
            cur.append((name, col, width))
            cw += width + GAP
        if cur:
            rows.append(cur)

        block_h = len(rows) * CH + (len(rows) - 1) * 6
        body += (f'\n  <text x="{PAD}" y="{y + block_h / 2 + 5:.0f}" font-family="{SANS}" '
                 f'font-size="14" font-weight="700" fill="{MUTED}" '
                 f'letter-spacing="0.6">{label}</text>')
        body += (f'\n  <rect x="{PAD + LABEL_W - 22}" y="{y}" width="3" height="{block_h}" '
                 f'rx="1.5" fill="{CYAN}" opacity="0.55"/>')

        ry = y
        for row in rows:
            rx = x_start
            for name, col, width in row:
                body += f"""
  <g transform="translate({rx:.0f},{ry})">
    <rect width="{width:.0f}" height="{CH}" rx="{CH/2}" fill="{col}" fill-opacity="0.14"
          stroke="{col}" stroke-opacity="0.55"/>
    <circle cx="16" cy="{CH/2}" r="4.5" fill="{col}"/>
    <text x="{16 + 4.5 + 9:.0f}" y="{CH/2 + 5:.0f}" font-family="{SANS}" font-size="{FS}"
          font-weight="600" fill="{TEXT}">{name}</text>
  </g>"""
                rx += width + GAP
            ry += CH + 6
        y += block_h + VGAP + 10

    H = y + 8
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H:.0f}" viewBox="0 0 {W} {H:.0f}"
     role="img" aria-label="Technology stack">
  <defs>
    <linearGradient id="pbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG0}"/><stop offset="100%" stop-color="{BG1}"/>
    </linearGradient>
  </defs>
  <rect width="{W}" height="{H:.0f}" rx="14" fill="url(#pbg)" stroke="{BORDER}"/>
{body}
</svg>"""


# --------------------------------------------------------------------------
# highlights.svg — project facts that do not go stale
# --------------------------------------------------------------------------
def highlights():
    tiles = [
        ("25", "robot models bundled", "UR &#183; KUKA &#183; Franka &#183; ABB &#8230;", CYAN),
        ("4", "array backends", "NumPy &#183; CuPy &#183; PyTorch &#183; JAX", BLUE),
        ("100&#215;", "faster inverse dynamics", "CUDA kernels, auto-engaged", VIOLET),
        ("4", "IK solver strategies", "DLS &#183; SQP &#183; TRAC-IK &#183; multi-start", CYAN),
        ("385", "tests green in cad2urdf", "CLI &#183; GUI &#183; MCP server", BLUE),
        ("3", "PINN tasks, one physics source", "dynamics &#183; IK &#183; trajectory", VIOLET),
    ]
    W, cols = 1200, 3
    PAD, GAP = 20, 16
    tw = (W - 2 * PAD - (cols - 1) * GAP) / cols
    th, rows = 118, 2
    H = 2 * PAD + rows * th + (rows - 1) * GAP

    body = ""
    for i, (num, label, sub, col) in enumerate(tiles):
        cx, cy = PAD + (i % cols) * (tw + GAP), PAD + (i // cols) * (th + GAP)
        body += f"""
  <g transform="translate({cx:.0f},{cy:.0f})">
    <rect width="{tw:.0f}" height="{th}" rx="12" fill="{col}" fill-opacity="0.07"
          stroke="{col}" stroke-opacity="0.35"/>
    <rect width="4" height="{th}" rx="2" fill="{col}"/>
    <text x="26" y="55" font-family="{SANS}" font-size="40" font-weight="800" fill="{col}">{num}</text>
    <text x="26" y="82" font-family="{SANS}" font-size="15" font-weight="700" fill="{TEXT}">{label}</text>
    <text x="26" y="102" font-family="{MONO}" font-size="12" fill="{DIM}">{sub}</text>
  </g>"""

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H:.0f}" viewBox="0 0 {W} {H:.0f}"
     role="img" aria-label="Project highlights">
  <defs>
    <linearGradient id="hbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG0}"/><stop offset="100%" stop-color="{BG1}"/>
    </linearGradient>
  </defs>
  <rect width="{W}" height="{H:.0f}" rx="14" fill="url(#hbg)" stroke="{BORDER}"/>
{body}
</svg>"""


# --------------------------------------------------------------------------
# card-*.svg — one clickable card per featured repo
# --------------------------------------------------------------------------
CARDS = [
    ("manipulapy", "ManipulaPy", "Python", "#3776AB", CYAN,
     ["The full manipulator stack behind one API — kinematics,",
      "dynamics, control, planning, simulation, perception.",
      "GPU kernels auto-engage; 25 robots bundled."],
     ["PyPI", "docs", "JOSS review"]),
    ("pinn", "manipulapy-pinn", "PyTorch", "#EE4C2C", VIOLET,
     ["Physics-informed networks for manipulators, with every",
      "residual differentiated live through real kinematics",
      "and dynamics — no hand-derived approximations."],
     ["forward dynamics", "IK", "trajectory"]),
    ("cad2urdf", "cad2urdf", "Python", "#3776AB", BLUE,
     ["CAD assemblies → ROS 2-ready URDF packages. STEP/IGES",
      "import, geometry-based joint inference, inertia from",
      "meshes. CLI + PyQt6/VTK GUI + MCP server."],
     ["v1.0.0", "385 tests"]),
    ("ikrl", "IK_RL", "PyTorch", "#EE4C2C", "#f59e0b",
     ["Multi-agent PPO for inverse kinematics — one actor per",
      "joint, centralized critic, GAE, per-joint clip params and",
      "dynamic difficulty, trained on a KUKA IIWA in PyBullet."],
     ["MAPPO", "PyBullet"]),
]


def card(key, title, lang, lang_col, accent, desc, tags):
    W, H = 588, 206
    body = ""
    for i, ln in enumerate(desc):
        body += (f'\n  <text x="26" y="{92 + i * 20}" font-family="{SANS}" font-size="13.5" '
                 f'fill="{MUTED}">{esc(ln)}</text>')

    # bottom row: language marker first, then the tag pills, all on one baseline
    row_y = 160
    lang_w = 12 + 10 + w_sans(lang, 12.5, True)
    meta = f"""
  <g transform="translate(26,{row_y})">
    <circle cx="5" cy="11" r="5" fill="{lang_col}"/>
    <text x="17" y="15" font-family="{SANS}" font-size="12.5" font-weight="600"
          fill="{DIM}">{esc(lang)}</text>
  </g>"""

    tx = 26 + lang_w + 16
    for t in tags:
        tw = w_sans(t, 11, True) + 22
        meta += f"""
  <g transform="translate({tx:.0f},{row_y})">
    <rect width="{tw:.0f}" height="22" rx="11" fill="{accent}" fill-opacity="0.13"
          stroke="{accent}" stroke-opacity="0.4"/>
    <text x="{tw/2:.0f}" y="15" text-anchor="middle" font-family="{SANS}" font-size="11"
          font-weight="700" fill="{accent}">{esc(t)}</text>
  </g>"""
        tx += tw + 7

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"
     role="img" aria-label="{esc(title)}">
  <defs>
    <linearGradient id="b{key}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG0}"/><stop offset="100%" stop-color="{BG1}"/>
    </linearGradient>
    <linearGradient id="a{key}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="url(#b{key})" stroke="{BORDER}"/>
  <rect x="1" y="1" width="{W-2}" height="4" rx="2" fill="url(#a{key})"/>
  <circle cx="34" cy="47" r="7" fill="{accent}" opacity="0.9">
    <animate attributeName="opacity" values="0.35;1;0.35" dur="3s" repeatCount="indefinite"/>
  </circle>
  <text x="52" y="54" font-family="{SANS}" font-size="21" font-weight="800"
        fill="{TEXT}">{esc(title)}</text>
{body}
{meta}
</svg>"""


# --------------------------------------------------------------------------
# footer.svg
# --------------------------------------------------------------------------
def footer():
    W, H = 1200, 130
    wave = wave_path(y=72, amp=24, period=400, total=1600, close_y=0)
    layers = ""
    for op, col, dur in [(0.30, CYAN, "8s"), (0.20, BLUE, "11s"), (0.14, VIOLET, "15s")]:
        layers += f"""
  <g opacity="{op}">
    <path d="{wave}" fill="{col}">
      <animateTransform attributeName="transform" type="translate"
        values="-400,0; 0,0" dur="{dur}" repeatCount="indefinite"/>
    </path>
  </g>"""
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"
     role="presentation">
  <defs>
    <linearGradient id="fbg" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0%" stop-color="{BG0}"/><stop offset="100%" stop-color="#0d2a44"/>
    </linearGradient>
    <clipPath id="fr"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#fr)">
    <rect width="{W}" height="{H}" fill="url(#fbg)"/>
{layers}
    <text x="{W/2}" y="108" text-anchor="middle" font-family="{MONO}" font-size="13"
          fill="{MUTED}" letter-spacing="1.2">thanks for scrolling &#183; aboelnasr1997@gmail.com</text>
  </g>
</svg>"""


if __name__ == "__main__":
    print("generating assets:")
    write("header.svg", header())
    write("typing.svg", typing())
    write("divider.svg", divider())
    write("stack.svg", stack())
    write("highlights.svg", highlights())
    write("footer.svg", footer())
    for key, title, lang, lang_col, accent, desc, tags in CARDS:
        write(f"card-{key}.svg", card(key, title, lang, lang_col, accent, desc, tags))
