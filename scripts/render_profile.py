"""Pure-Python SVG generator for vaibhavshinde8265's 2050 Java GitHub profile."""

from __future__ import annotations

import datetime as dt
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

from land_points import generate_land_points

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

BG = "#0d1117"
PANEL = "#090d13"
CARD = "#11161f"
BORDER = "#30363d"
TEXT = "#e6edf3"
MUTED = "#8b949e"
DIM = "#484f58"
JAVA_AMBER = "#f89820"
JAVA_CORAL = "#ff7b72"
CYAN = "#00f5d4"
GREEN = "#39d353"
BLUE = "#58a6ff"
PURPLE = "#bc8cff"

FONT_MONO = "'JetBrains Mono', 'Fira Code', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def _esc(val: object) -> str:
    return escape(str(val), {'"': "&quot;", "'": "&apos;"})


def _window_chrome(
    width: int,
    height: int,
    title: str,
    grad_id: str,
    extra_defs: str = "",
) -> tuple[str, str]:
    header = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none">
  <defs>
    <linearGradient id="{grad_id}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{JAVA_AMBER}"/>
      <stop offset="50%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{BLUE}"/>
    </linearGradient>
    <filter id="{grad_id}_glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    {extra_defs}
  </defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
  <rect x="1" y="1" width="{width - 2}" height="3" rx="1.5" fill="url(#{grad_id})"/>
  <rect x="1" y="4" width="{width - 2}" height="32" fill="{BG}"/>
  <line x1="1" y1="36" x2="{width - 1}" y2="36" stroke="{BORDER}" stroke-width="1"/>
  <circle cx="22" cy="20" r="5.5" fill="#ff5f56"/>
  <circle cx="40" cy="20" r="5.5" fill="#ffbd2e"/>
  <circle cx="58" cy="20" r="5.5" fill="#27c93f"/>
  <text x="{width / 2}" y="24" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12">{_esc(title)}</text>
"""
    return header, "</svg>\n"


def render_header(profile: dict) -> str:
    w, h = 860, 210
    head, tail = _window_chrome(
        w,
        h,
        f"~/{profile['username']}: zsh",
        "hdr_grad",
        extra_defs="""
    <linearGradient id="name_grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f89820"/>
      <stop offset="45%" stop-color="#00f5d4"/>
      <stop offset="100%" stop-color="#58a6ff"/>
    </linearGradient>
    <clipPath id="role_clip_0"><rect x="34" y="128" width="0" height="28">
      <animate attributeName="width" values="0;520;520;0;0" keyTimes="0;0.1;0.30;0.33;1" dur="12s" repeatCount="indefinite"/>
    </rect></clipPath>
    <clipPath id="role_clip_1"><rect x="34" y="128" width="0" height="28">
      <animate attributeName="width" values="0;0;520;520;0;0" keyTimes="0;0.33;0.43;0.63;0.66;1" dur="12s" repeatCount="indefinite"/>
    </rect></clipPath>
    <clipPath id="role_clip_2"><rect x="34" y="128" width="0" height="28">
      <animate attributeName="width" values="0;0;520;520;0" keyTimes="0;0.66;0.76;0.96;1" dur="12s" repeatCount="indefinite"/>
    </rect></clipPath>
""",
    )
    roles = (profile.get("roles") or [profile["title"], "Java & Backend Developer", "JVM Systems Builder"])[:3]
    while len(roles) < 3:
        roles.append(roles[-1])

    body = f"""
  <text x="34" y="66" fill="{GREEN}" font-family="{FONT_MONO}" font-size="13">{_esc(profile['username'])}@jvm-2050:~$ <tspan fill="{MUTED}">{_esc(profile['terminal_cmd'])}</tspan></text>
  <text x="34" y="114" fill="url(#name_grad)" filter="url(#hdr_grad_glow)" font-family="{FONT_MONO}" font-size="36" font-weight="700" letter-spacing="2">{_esc(profile['name'].upper())}</text>
  <g clip-path="url(#role_clip_0)">
    <text x="34" y="148" fill="{TEXT}" font-family="{FONT_MONO}" font-size="17" font-weight="600">&gt; {_esc(roles[0])}</text>
  </g>
  <g clip-path="url(#role_clip_1)">
    <text x="34" y="148" fill="{TEXT}" font-family="{FONT_MONO}" font-size="17" font-weight="600">&gt; {_esc(roles[1])}</text>
  </g>
  <g clip-path="url(#role_clip_2)">
    <text x="34" y="148" fill="{TEXT}" font-family="{FONT_MONO}" font-size="17" font-weight="600">&gt; {_esc(roles[2])}</text>
  </g>
  <rect x="34" y="133" width="9" height="18" rx="1.5" fill="{CYAN}">
    <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.49;0.5;1" dur="1s" repeatCount="indefinite"/>
    <animate attributeName="x" values="34;420;420;34;34;440;440;34;34;410;410;34" keyTimes="0;0.1;0.30;0.33;0.34;0.43;0.63;0.66;0.67;0.76;0.96;1" dur="12s" repeatCount="indefinite"/>
  </rect>
  <text x="34" y="184" fill="{MUTED}" font-family="{FONT_MONO}" font-size="12.5">{_esc(profile['subtitle'])}</text>
  <rect x="692" y="60" width="136" height="24" rx="12" fill="{CARD}" stroke="{JAVA_AMBER}" stroke-opacity="0.6"/>
  <circle cx="708" cy="72" r="4" fill="{GREEN}">
    <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="720" y="76" fill="{JAVA_AMBER}" font-family="{FONT_MONO}" font-size="11" font-weight="600">JAVA · 2050 AI</text>
"""
    return head + body + tail


def render_ascii_portrait(profile: dict) -> str:
    w, h = 370, 420
    # Custom cyber-terminal Java coffee cup + VS monogram
    steam_lines = [
        "            (  (     )   )            ",
        "             )   )  (   (             ",
        "            (   (    )   )            ",
    ]
    cup_lines = [
        "        .==========================.        ",
        "       |  ~~~~~~~~~~~~~~~~~~~~~~~~  |       ",
        "       |   ::   V A I B H A V   ::  |----.  ",
        "       |  ########################  |    |  ",
        "       |  ######  [ J A V A ]  ###  |    |  ",
        "       |  ########################  |    |  ",
        "       |  ###   ___    ______  ###  |----'  ",
        "       |  ###  | V |  |  S   | ###  |       ",
        "       |  ###  |___|  |______| ###  |       ",
        "        \\  ######################  /        ",
        "         \\   ##################   /         ",
        "          '======================'          ",
        "      .==============================.      ",
        "     /   JVM :: HIBERNATE :: SPRING   \\     ",
        "    '=================================='    ",
    ]
    badge_lines = [
        "    +----------------------------------+    ",
        "    |  CLASS: VaibhavShinde.java       |    ",
        "    |  BUILD: SUCCESS · JDK 21+ LTS    |    ",
        "    +----------------------------------+    ",
    ]

    clips = []
    rows_svg = []
    all_lines = [(line, "steam", idx) for idx, line in enumerate(steam_lines)]
    all_lines += [(line, "cup", idx + len(steam_lines)) for idx, line in enumerate(cup_lines)]
    all_lines += [(line, "badge", idx + len(steam_lines) + len(cup_lines)) for idx, line in enumerate(badge_lines)]

    y0 = 84
    dy = 13.5
    for idx, (text_line, kind, _) in enumerate(all_lines):
        y = y0 + idx * dy
        delay = round(idx * 0.045, 3)
        clip_id = f"asc_c_{idx}"
        clips.append(
            f'<clipPath id="{clip_id}"><rect x="18" y="{y - 11:.1f}" width="0" height="14">'
            f'<animate attributeName="width" from="0" to="340" dur="0.35s" begin="{delay}s" fill="freeze"/>'
            f"</rect></clipPath>"
        )
        color = CYAN if kind == "steam" else (JAVA_AMBER if kind == "cup" else GREEN)
        extra_anim = ""
        if kind == "steam":
            extra_anim = f'<animate attributeName="opacity" values="0.35;0.95;0.35" dur="{2.2 + idx * 0.4:.1f}s" repeatCount="indefinite"/>'
        rows_svg.append(
            f'<g clip-path="url(#{clip_id})">'
            f'<text x="185" y="{y:.1f}" text-anchor="middle" fill="{color}" font-family="{FONT_MONO}" font-size="11.2" xml:space="preserve">{_esc(text_line)}{extra_anim}</text>'
            f"</g>"
        )

    head, tail = _window_chrome(w, h, "jvm-avatar.txt", "asc_grad", extra_defs="\n    ".join(clips))
    prompt = f'<text x="20" y="60" fill="{GREEN}" font-family="{FONT_MONO}" font-size="12">$ cat ~/ascii/java_emblem.txt</text>\n'
    return head + prompt + "\n  ".join(rows_svg) + "\n" + tail


def render_info_card(profile: dict, github: dict, contrib: dict) -> str:
    w, h = 490, 420
    head, tail = _window_chrome(w, h, f"{profile['username']}@github: ~", "inf_grad")

    rows = profile.get("neofetch", [])
    rows_svg = []
    y = 92
    for key, val in rows:
        rows_svg.append(
            f'<text x="24" y="{y}" fill="{JAVA_AMBER}" font-family="{FONT_MONO}" font-size="12.5" font-weight="600">{_esc(key):<11}</text>'
            f'<text x="122" y="{y}" fill="{DIM}" font-family="{FONT_MONO}" font-size="12.5">::</text>'
            f'<text x="144" y="{y}" fill="{TEXT}" font-family="{FONT_MONO}" font-size="12.5">{_esc(val)}</text>'
        )
        y += 28

    repos = github.get("public_repos", 0)
    stars = github.get("total_stars", 0)
    followers = github.get("followers", 0)
    following = github.get("following", 0)
    cur_streak = contrib.get("current_streak", 0)
    best_streak = contrib.get("longest_streak", 0)

    footer = f"""
  <text x="24" y="60" fill="{GREEN}" font-family="{FONT_MONO}" font-size="12.5">$ neofetch <tspan fill="{CYAN}">--profile java</tspan></text>
  {"".join(rows_svg)}
  <line x1="24" y1="326" x2="{w - 24}" y2="326" stroke="{BORDER}" stroke-width="1"/>
  <rect x="24" y="340" width="142" height="54" rx="8" fill="{CARD}" stroke="{BORDER}"/>
  <text x="36" y="361" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">REPOS &amp; STARS</text>
  <text x="36" y="382" fill="{CYAN}" font-family="{FONT_MONO}" font-size="13" font-weight="700">{repos} public · {stars} ★</text>

  <rect x="174" y="340" width="142" height="54" rx="8" fill="{CARD}" stroke="{BORDER}"/>
  <text x="186" y="361" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">NETWORK</text>
  <text x="186" y="382" fill="{BLUE}" font-family="{FONT_MONO}" font-size="13" font-weight="700">{followers} fol · {following} ing</text>

  <rect x="324" y="340" width="142" height="54" rx="8" fill="{CARD}" stroke="{BORDER}"/>
  <text x="336" y="361" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">STREAK</text>
  <text x="336" y="382" fill="{JAVA_AMBER}" font-family="{FONT_MONO}" font-size="13" font-weight="700">{cur_streak}d now · {best_streak}d best</text>
"""
    return head + footer + tail


def render_globe(profile: dict) -> str:
    w, h = 430, 400
    cx, cy, r = 215.0, 212.0, 126.0
    tilt = math.radians(16.0)
    points = generate_land_points(lat_step=5.0, lon_step=6.5)

    # Group by latitude ring for shared CSS keyframes
    lat_groups: dict[float, list[float]] = {}
    for lat, lon in points:
        lat_groups.setdefault(lat, []).append(lon)

    keyframes_css = []
    front_dots = []
    back_dots = []
    dur_sec = 28.0
    steps = 36

    for idx, (lat, lons) in enumerate(sorted(lat_groups.items())):
        phi = math.radians(lat)
        cls = f"ring_{idx}"
        frames = []
        for s in range(steps + 1):
            pct = round(s * 100 / steps, 2)
            lam = math.radians(s * 360.0 / steps)
            x3 = math.cos(phi) * math.sin(lam)
            y3 = math.sin(phi)
            z3 = math.cos(phi) * math.cos(lam)
            # Tilt around X axis
            y_t = y3 * math.cos(tilt) - z3 * math.sin(tilt)
            z_t = y3 * math.sin(tilt) + z3 * math.cos(tilt)
            sx = x3 * r
            sy = -y_t * r
            op = 0.92 if z_t >= 0 else 0.22
            frames.append(f"{pct}%{{transform:translate({sx:.1f}px,{sy:.1f}px);opacity:{op}}}")
        keyframes_css.append(f"@keyframes {cls}{{{''.join(frames)}}}")
        keyframes_css.append(
            f".{cls}{{animation:{cls} {dur_sec}s linear infinite;}}"
        )
        for lon in lons:
            # Negative delay places each dot at its longitude offset
            delay = -((lon % 360.0) / 360.0) * dur_sec
            dot = f'<circle cx="{cx}" cy="{cy}" r="1.8" class="{cls}" style="animation-delay:{delay:.2f}s" fill="{CYAN}"/>'
            front_dots.append(dot)

    # Home marker (Pune, IN) static pin + great-circle pulse arcs
    home_x, home_y = cx + 22, cy - 18
    hubs = [
        (cx - 58, cy - 36, "US"),
        (cx - 26, cy - 52, "EU"),
        (cx + 68, cy - 22, "JP"),
        (cx + 46, cy + 28, "SG"),
    ]
    arcs = []
    for hx, hy, _ in hubs:
        mx = (home_x + hx) / 2
        my = min(home_y, hy) - 24
        arcs.append(
            f'<path d="M{home_x},{home_y} Q{mx:.1f},{my:.1f} {hx},{hy}" stroke="{JAVA_AMBER}" stroke-width="1.2" stroke-dasharray="4 4" fill="none" opacity="0.7">'
            f'<animate attributeName="stroke-dashoffset" from="16" to="0" dur="1.8s" repeatCount="indefinite"/></path>'
            f'<circle cx="{hx}" cy="{hy}" r="2.5" fill="{BLUE}"/>'
        )

    style_block = f"<style>{''.join(keyframes_css)}</style>"
    extra_defs = f"""
    <radialGradient id="globe_bg" cx="40%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#162235"/>
      <stop offset="100%" stop-color="#070a10"/>
    </radialGradient>
    <clipPath id="globe_clip"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
    {style_block}
"""
    head, tail = _window_chrome(w, h, "globe.sh", "glb_grad", extra_defs=extra_defs)
    body = f"""
  <text x="22" y="60" fill="{GREEN}" font-family="{FONT_MONO}" font-size="12">$ ./globe --center pune --lang java</text>
  <circle cx="{cx}" cy="{cy}" r="{r + 2}" fill="url(#globe_bg)" stroke="{CYAN}" stroke-opacity="0.35" stroke-width="1.2"/>
  <ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="34" stroke="{BORDER}" stroke-dasharray="3 4" fill="none"/>
  <ellipse cx="{cx}" cy="{cy}" rx="44" ry="{r}" stroke="{BORDER}" stroke-dasharray="3 4" fill="none"/>
  <g clip-path="url(#globe_clip)">
    {"".join(front_dots)}
  </g>
  {"".join(arcs)}
  <circle cx="{home_x}" cy="{home_y}" r="4.5" fill="{JAVA_AMBER}"/>
  <circle cx="{home_x}" cy="{home_y}" r="4.5" stroke="{JAVA_AMBER}" stroke-width="1.5" fill="none">
    <animate attributeName="r" values="4.5;14;4.5" dur="2.2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.9;0;0.9" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <rect x="{home_x + 8}" y="{home_y - 11}" width="64" height="18" rx="4" fill="{CARD}" stroke="{JAVA_AMBER}" stroke-opacity="0.7"/>
  <text x="{home_x + 40}" y="{home_y + 2}" text-anchor="middle" fill="{JAVA_AMBER}" font-family="{FONT_MONO}" font-size="10" font-weight="600">{_esc(profile['location'])}</text>
  <text x="{cx}" y="378" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">JVM Node · 18.52°N, 73.86°E · Global Open Source</text>
"""
    return head + body + tail


def render_tech_sphere(profile: dict) -> str:
    w, h = 430, 400
    cx, cy, radius = 215.0, 206.0, 122.0
    cat_colors = {
        "core": JAVA_AMBER,
        "backend": CYAN,
        "database": GREEN,
        "frontend": BLUE,
        "tools": PURPLE,
    }
    stack = profile.get("tech_stack", [])
    n = max(1, len(stack))
    golden_angle = math.pi * (3.0 - math.sqrt(5.0))
    tilt = math.radians(18.0)
    frames = 24
    dur = "18s"

    nodes_svg = []
    for i, item in enumerate(stack):
        y0 = 1.0 - (i / float(max(1, n - 1))) * 2.0
        rad_at_y = math.sqrt(max(0.0, 1.0 - y0 * y0))
        theta0 = golden_angle * i

        xs, ys, sizes, ops = [], [], [], []
        for f in range(frames + 1):
            ang = theta0 + (2.0 * math.pi * f / frames)
            x = math.cos(ang) * rad_at_y
            z = math.sin(ang) * rad_at_y
            # Tilt around X
            yt = y0 * math.cos(tilt) - z * math.sin(tilt)
            zt = y0 * math.sin(tilt) + z * math.cos(tilt)
            px = cx + x * radius
            py = cy - yt * radius
            depth = (zt + 1.0) / 2.0  # 0..1
            fs = 9.5 + depth * 6.5
            op = 0.25 + depth * 0.75
            xs.append(f"{px:.1f}")
            ys.append(f"{py:.1f}")
            sizes.append(f"{fs:.1f}")
            ops.append(f"{op:.2f}")

        color = cat_colors.get(item["category"], TEXT)
        nodes_svg.append(
            f'<text x="{xs[0]}" y="{ys[0]}" text-anchor="middle" fill="{color}" font-family="{FONT_MONO}" font-weight="600" font-size="{sizes[0]}" opacity="{ops[0]}">{_esc(item["name"])}'
            f'<animate attributeName="x" values="{";".join(xs)}" dur="{dur}" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{";".join(ys)}" dur="{dur}" repeatCount="indefinite"/>'
            f'<animate attributeName="font-size" values="{";".join(sizes)}" dur="{dur}" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="{";".join(ops)}" dur="{dur}" repeatCount="indefinite"/>'
            f"</text>"
        )

    head, tail = _window_chrome(w, h, "stack.sh", "sph_grad")
    legend = [
        ("core java", JAVA_AMBER, 44),
        ("backend", CYAN, 134),
        ("db", GREEN, 212),
        ("web", BLUE, 258),
        ("tools", PURPLE, 310),
    ]
    leg_svg = "".join(
        f'<circle cx="{lx}" cy="373" r="4" fill="{col}"/><text x="{lx + 9}" y="377" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">{lbl}</text>'
        for lbl, col, lx in legend
    )
    body = f"""
  <text x="22" y="60" fill="{GREEN}" font-family="{FONT_MONO}" font-size="12">$ ls ~/java-stack --3d</text>
  <circle cx="{cx}" cy="{cy}" r="{radius + 8}" stroke="{BORDER}" stroke-dasharray="4 5" fill="none"/>
  <ellipse cx="{cx}" cy="{cy}" rx="{radius + 8}" ry="38" stroke="{BORDER}" stroke-opacity="0.5" fill="none"/>
  {"".join(nodes_svg)}
  {leg_svg}
"""
    return head + body + tail


def render_featured_projects(profile: dict) -> str:
    w, h = 860, 225
    head, tail = _window_chrome(w, h, "projects.sh", "prj_grad")
    repos = profile.get("featured_repos", [])[:3]
    cards = []
    card_w = 254
    gap = 18
    start_x = 31
    for i, r in enumerate(repos):
        x = start_x + i * (card_w + gap)
        desc = r["desc"]
        line1 = desc[:34]
        line2 = desc[34:68].strip()
        if len(desc) > 68:
            line2 = line2[:31] + "..."
        cards.append(f"""
  <rect x="{x}" y="78" width="{card_w}" height="120" rx="8" fill="{CARD}" stroke="{BORDER}"/>
  <rect x="{x}" y="78" width="{card_w}" height="2" rx="1" fill="{JAVA_AMBER}"/>
  <text x="{x + 14}" y="104" fill="{BLUE}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">{_esc(r['name'][:28])}</text>
  <text x="{x + 14}" y="128" fill="{MUTED}" font-family="{FONT_SANS}" font-size="11.5">{_esc(line1)}</text>
  <text x="{x + 14}" y="145" fill="{MUTED}" font-family="{FONT_SANS}" font-size="11.5">{_esc(line2)}</text>
  <circle cx="{x + 20}" cy="178" r="4.5" fill="{JAVA_AMBER}"/>
  <text x="{x + 31}" y="182" fill="{TEXT}" font-family="{FONT_MONO}" font-size="11">{_esc(r['lang'])}</text>
  <rect x="{x + 178}" y="167" width="62" height="20" rx="10" fill="{BG}" stroke="{CYAN}" stroke-opacity="0.45"/>
  <text x="{x + 209}" y="180" text-anchor="middle" fill="{CYAN}" font-family="{FONT_MONO}" font-size="10">ACTIVE</text>
""")
    body = f"""
  <text x="31" y="60" fill="{GREEN}" font-family="{FONT_MONO}" font-size="12.5">$ ls -la ~/repos --featured --lang=java</text>
  {"".join(cards)}
"""
    return head + body + tail


def render_github_activity(profile: dict, github: dict, contrib: dict) -> str:
    w, h = 860, 400
    head, tail = _window_chrome(w, h, "github.sh", "act_grad")

    total = max(0, int(contrib.get("total", 0)))
    commits = int(contrib.get("commits", total))
    prs = int(contrib.get("prs", 0))
    ir = int(contrib.get("issues_reviews", 0))
    denom = max(1, commits + prs + ir)

    circ = 2 * math.pi * 58
    ring_pct = min(1.0, total / 365.0) if total else 0.08
    dash = circ * ring_pct

    def _bar(label: str, count: int, y: int, color: str) -> str:
        pct = (count / denom) * 100.0 if (commits + prs + ir) > 0 else 0.0
        fill_w = max(4, round(290 * (pct / 100.0), 1)) if count > 0 else 0
        return f"""
  <text x="270" y="{y}" fill="{color}" font-family="{FONT_MONO}" font-size="13" font-weight="600">{label}</text>
  <text x="456" y="{y}" text-anchor="end" fill="{TEXT}" font-family="{FONT_MONO}" font-size="13" font-weight="700">{count}</text>
  <text x="462" y="{y}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">/ {denom if (commits+prs+ir)>0 else 0}</text>
  <text x="560" y="{y}" text-anchor="end" fill="{color}" font-family="{FONT_MONO}" font-size="11">{pct:.1f}%</text>
  <rect x="270" y="{y + 8}" width="290" height="7" rx="3.5" fill="#1b222c"/>
  <rect x="270" y="{y + 8}" width="{fill_w}" height="7" rx="3.5" fill="{color}"/>
"""

    weekly = contrib.get("weekly_totals", [0] * 52)[-52:]
    while len(weekly) < 52:
        weekly.insert(0, 0)
    max_w = max(1, max(weekly))
    bars_svg = []
    bx0 = 38
    bw = 11.5
    gap = 3.5
    base_y = 342
    max_bh = 74
    peak_idx = weekly.index(max(weekly))

    for i, val in enumerate(weekly):
        x = bx0 + i * (bw + gap)
        bh = max(3, round((val / max_w) * max_bh, 1)) if val > 0 else 3
        col = JAVA_AMBER if val > 0 else "#1c232d"
        bars_svg.append(
            f'<rect x="{x:.1f}" y="{base_y - bh:.1f}" width="{bw}" height="{bh}" rx="2" fill="{col}"/>'
        )
        if i == peak_idx and val > 0:
            bars_svg.append(
                f'<text x="{x + bw / 2:.1f}" y="{base_y - bh - 6:.1f}" text-anchor="middle" fill="{JAVA_AMBER}" font-family="{FONT_MONO}" font-size="10" font-weight="700">{val}</text>'
            )

    # Month labels across 52 weeks
    days = contrib.get("days", [])
    month_labels = []
    if days:
        seen_m = set()
        for w_idx in range(min(52, len(days) // 7)):
            d_str = days[w_idx * 7].get("date", "")
            if not d_str:
                continue
            m_name = dt.date.fromisoformat(d_str).strftime("%b")
            ym = d_str[:7]
            if ym not in seen_m and w_idx % 4 == 0:
                seen_m.add(ym)
                mx = bx0 + w_idx * (bw + gap)
                month_labels.append(
                    f'<text x="{mx:.1f}" y="362" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">{m_name}</text>'
                )

    repos = github.get("public_repos", 0)
    stars = github.get("total_stars", 0)
    followers = github.get("followers", 0)
    cur_s = contrib.get("current_streak", 0)
    best_s = contrib.get("longest_streak", 0)
    act_d = contrib.get("active_days", 0)
    busiest = contrib.get("busiest_weekday", "Monday")

    body = f"""
  <text x="38" y="64" fill="{GREEN}" font-family="{FONT_MONO}" font-size="12.5">$ github --user {_esc(profile['username'])} --stats</text>
  <text x="822" y="64" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11.5">github.com/{_esc(profile['username'])}</text>

  <circle cx="144" cy="148" r="58" stroke="#1b222c" stroke-width="11" fill="none"/>
  <circle cx="144" cy="148" r="58" stroke="{GREEN}" stroke-width="11" stroke-linecap="round"
          stroke-dasharray="{dash:.1f} {circ:.1f}" transform="rotate(-90 144 148)" filter="url(#act_grad_glow)"/>
  <text x="144" y="146" text-anchor="middle" fill="{TEXT}" font-family="{FONT_MONO}" font-size="28" font-weight="700">{total}</text>
  <text x="144" y="168" text-anchor="middle" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">contributions</text>

  {_bar("Commits", commits, 108, GREEN)}
  {_bar("Pull Requests", prs, 152, CYAN)}
  {_bar("Issues + Reviews", ir, 196, PURPLE)}

  <line x1="600" y1="88" x2="600" y2="218" stroke="{BORDER}" stroke-width="1"/>
  <text x="624" y="102" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">public repositories</text>
  <text x="624" y="138" fill="{CYAN}" font-family="{FONT_MONO}" font-size="32" font-weight="700" filter="url(#act_grad_glow)">{repos}</text>
  <text x="624" y="160" fill="{TEXT}" font-family="{FONT_MONO}" font-size="11.5">{stars} stars · {followers} followers</text>
  <text x="624" y="192" fill="{JAVA_AMBER}" font-family="{FONT_MONO}" font-size="20" font-weight="700">{cur_s}d <tspan fill="{MUTED}" font-size="12" font-weight="400">current streak</tspan></text>
  <text x="624" y="212" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">{best_s}d best · {act_d} active days</text>

  <text x="38" y="248" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11.5">contributions per week · {total} in the last year · busiest on {busiest}s</text>
  {"".join(bars_svg)}
  {"".join(month_labels)}
"""
    return head + body + tail


def render_contrib_skyline(profile: dict, contrib: dict) -> str:
    w, h = 860, 470
    head, tail = _window_chrome(w, h, "skyline.sh", "sky_grad")

    days = contrib.get("days", [])[-364:]
    while len(days) < 364:
        days.insert(0, {"date": "", "count": 0})
    max_c = max(1, max(d["count"] for d in days))

    # Deterministic starfield
    stars_svg = []
    for i in range(42):
        sx = 30 + ((i * 173) % 800)
        sy = 54 + ((i * 97) % 150)
        sr = 0.8 + (i % 3) * 0.45
        op = 0.25 + (i % 4) * 0.18
        stars_svg.append(f'<circle cx="{sx}" cy="{sy}" r="{sr:.1f}" fill="{TEXT}" opacity="{op:.2f}"/>')

    # Isometric 52 weeks x 7 days
    origin_x = 128.0
    origin_y = 264.0
    dx_w, dy_w = 11.4, -3.1
    dx_d, dy_d = 5.4, 10.6
    pillars = []

    for week in range(52):
        for day in range(7):
            idx = week * 7 + day
            cnt = days[idx]["count"] if idx < len(days) else 0
            bx = origin_x + week * dx_w + day * dx_d
            by = origin_y + week * dy_w + day * dy_d
            bh = 4.0 if cnt == 0 else min(86.0, 10.0 + (cnt / max_c) * 76.0)

            if cnt == 0:
                top_c, left_c, right_c = "#1a222d", "#121820", "#151c26"
            elif cnt / max_c < 0.35:
                top_c, left_c, right_c = "#2ea043", "#196c2e", "#238636"
            elif cnt / max_c < 0.7:
                top_c, left_c, right_c = "#39d353", "#238636", "#2ea043"
            else:
                top_c, left_c, right_c = CYAN, "#0c8f7d", "#15b8a2"

            # Isometric prism
            p_top = f"{bx:.1f},{by - bh:.1f} {bx + 5.2:.1f},{by - bh - 2.2:.1f} {bx + 10.4:.1f},{by - bh:.1f} {bx + 5.2:.1f},{by - bh + 2.2:.1f}"
            p_left = f"{bx:.1f},{by - bh:.1f} {bx + 5.2:.1f},{by - bh + 2.2:.1f} {bx + 5.2:.1f},{by + 2.2:.1f} {bx:.1f},{by:.1f}"
            p_right = f"{bx + 5.2:.1f},{by - bh + 2.2:.1f} {bx + 10.4:.1f},{by - bh:.1f} {bx + 10.4:.1f},{by:.1f} {bx + 5.2:.1f},{by + 2.2:.1f}"
            pillars.append(
                f'<polygon points="{p_left}" fill="{left_c}"/>'
                f'<polygon points="{p_right}" fill="{right_c}"/>'
                f'<polygon points="{p_top}" fill="{top_c}"/>'
            )

    total = contrib.get("total", 0)
    best = contrib.get("best_day", {"date": "—", "count": 0})
    cur_s = contrib.get("current_streak", 0)
    long_s = contrib.get("longest_streak", 0)
    act_d = contrib.get("active_days", 0)
    tot_d = contrib.get("total_days", 365)
    busiest = contrib.get("busiest_weekday", "Monday")

    body = f"""
  {"".join(stars_svg)}
  <circle cx="792" cy="84" r="16" fill="#f8e3a1" opacity="0.88"/>
  <circle cx="799" cy="79" r="14" fill="{PANEL}"/>
  <text x="38" y="64" fill="{GREEN}" font-family="{FONT_MONO}" font-size="12.5">$ ./skyline --user {_esc(profile['username'])} --3d</text>
  <text x="38" y="84" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11">{total} contributions in the last year · peak {best['count']} ({_esc(best['date'])})</text>
  {"".join(pillars)}
  <line x1="38" y1="414" x2="822" y2="414" stroke="{BORDER}" stroke-width="1"/>
  <text x="38" y="442" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11.5">current streak: <tspan fill="{JAVA_AMBER}" font-weight="700">{cur_s} days</tspan>   ·   longest streak: <tspan fill="{CYAN}" font-weight="700">{long_s} days</tspan>   ·   active days: <tspan fill="{GREEN}" font-weight="700">{act_d} / {tot_d}</tspan>   ·   busiest: <tspan fill="{TEXT}" font-weight="700">{busiest}</tspan></text>
"""
    return head + body + tail


def render_contrib_heatmap(profile: dict, contrib: dict) -> str:
    w, h = 860, 270
    head, tail = _window_chrome(w, h, "contributions.sh", "hm_grad")

    days = contrib.get("days", [])[-364:]
    while len(days) < 364:
        days.insert(0, {"date": "", "count": 0})
    max_c = max(1, max(d["count"] for d in days))

    cells = []
    month_lbls = []
    seen_m = set()
    x0, y0 = 56, 94
    step = 14.3
    size = 11.2

    for week in range(52):
        for day in range(7):
            idx = week * 7 + day
            d = days[idx]
            cnt = d["count"]
            if cnt == 0:
                fill = "#161b22"
            elif cnt / max_c < 0.25:
                fill = "#0e4429"
            elif cnt / max_c < 0.5:
                fill = "#006d32"
            elif cnt / max_c < 0.75:
                fill = "#26a641"
            else:
                fill = "#39d353"
            cx = x0 + week * step
            cy = y0 + day * step
            cells.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{size}" height="{size}" rx="2.5" fill="{fill}"/>')
            if day == 0 and d["date"]:
                ym = d["date"][:7]
                if ym not in seen_m:
                    seen_m.add(ym)
                    m_txt = dt.date.fromisoformat(d["date"]).strftime("%b")
                    month_lbls.append(f'<text x="{cx:.1f}" y="84" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">{m_txt}</text>')

    day_lbls = [("Mon", 1), ("Wed", 3), ("Fri", 5)]
    dl_svg = "".join(
        f'<text x="26" y="{y0 + d_idx * step + 9.5:.1f}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10">{lbl}</text>'
        for lbl, d_idx in day_lbls
    )

    total = contrib.get("total", 0)
    cur_s = contrib.get("current_streak", 0)
    long_s = contrib.get("longest_streak", 0)
    best = contrib.get("best_day", {"date": "—", "count": 0})

    legend_cols = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]
    leg_svg = "".join(
        f'<rect x="{696 + i * 16}" y="220" width="11" height="11" rx="2" fill="{c}"/>'
        for i, c in enumerate(legend_cols)
    )

    body = f"""
  <text x="38" y="62" fill="{GREEN}" font-family="{FONT_MONO}" font-size="12.5">$ git log --since=&quot;1 year ago&quot; | heatmap</text>
  {"".join(month_lbls)}
  {dl_svg}
  {"".join(cells)}
  <text x="38" y="230" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11.5"><tspan fill="{TEXT}" font-weight="700">{total}</tspan> contributions   ·   <tspan fill="{JAVA_AMBER}" font-weight="700">{cur_s}d</tspan> current streak   ·   <tspan fill="{CYAN}" font-weight="700">{long_s}d</tspan> longest streak   ·   <tspan fill="{GREEN}" font-weight="700">{best['count']}</tspan> best day ({_esc(best['date'])})</text>
  <text x="660" y="230" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">Less</text>
  {leg_svg}
  <text x="782" y="230" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">More</text>
"""
    return head + body + tail


def main() -> None:
    profile = json.loads((DATA_DIR / "profile.json").read_text(encoding="utf-8"))
    github = json.loads((DATA_DIR / "github.json").read_text(encoding="utf-8"))
    contrib = json.loads((DATA_DIR / "contributions.json").read_text(encoding="utf-8"))

    outputs = {
        "header.svg": render_header(profile),
        "ascii-portrait.svg": render_ascii_portrait(profile),
        "info-card.svg": render_info_card(profile, github, contrib),
        "globe.svg": render_globe(profile),
        "tech-sphere.svg": render_tech_sphere(profile),
        "featured-projects.svg": render_featured_projects(profile),
        "github-activity.svg": render_github_activity(profile, github, contrib),
        "contrib-skyline.svg": render_contrib_skyline(profile, contrib),
        "contrib-heatmap.svg": render_contrib_heatmap(profile, contrib),
    }

    for fname, svg_text in outputs.items():
        (ROOT / fname).write_text(svg_text, encoding="utf-8")
        print(f"Rendered {fname} ({len(svg_text)} bytes)")


if __name__ == "__main__":
    main()
