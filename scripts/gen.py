"""Genera los SVG del perfil de GitHub en versión oscura y clara."""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "dark": dict(bg1="#0b1020", bg2="#121a33", card="#111a2e", card_stroke="#1f2a44",
                 text="#f8fafc", sub="#cbd5e1", muted="#94a3b8", faint="#64748b",
                 chip="#16213a", chip_stroke="#2a3a5c", chip_text="#cbd5e1",
                 cell="#1e293b", cell_stroke="#334155", cell_on="#134e4a",
                 dot_op="0.06", dot="#ffffff", line="#334155", node_fill="#0f172a"),
    "light": dict(bg1="#ffffff", bg2="#f1f5ff", card="#ffffff", card_stroke="#d0d7de",
                  text="#0f172a", sub="#334155", muted="#475569", faint="#64748b",
                  chip="#f1f5f9", chip_stroke="#cbd5e1", chip_text="#1e293b",
                  cell="#e2e8f0", cell_stroke="#cbd5e1", cell_on="#99f6e4",
                  dot_op="0.10", dot="#0f172a", line="#cbd5e1", node_fill="#ffffff"),
}

SANS = '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'


def defs(t, extra_css=""):
    return f"""<defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#14b8a6"/><stop offset="1" stop-color="#6366f1"/>
    </linearGradient>
    <linearGradient id="accentU" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1200" y2="0">
      <stop offset="0" stop-color="#14b8a6"/><stop offset="1" stop-color="#6366f1"/>
    </linearGradient>
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{t['dot']}" opacity="{t['dot_op']}"/>
    </pattern>
    <style>
      .h1 {{ font: 700 52px {SANS}; fill: {t['text']}; }}
      .h2 {{ font: 700 24px {SANS}; fill: {t['text']}; }}
      .h3 {{ font: 650 19px {SANS}; fill: {t['text']}; }}
      .sub {{ font: 500 22px {SANS}; fill: {t['sub']}; }}
      .body {{ font: 400 15px {SANS}; fill: {t['muted']}; }}
      .tag {{ font: 400 18px {SANS}; fill: {t['muted']}; }}
      .lbl {{ font: 600 12px {MONO}; fill: {t['faint']}; letter-spacing: 1.5px; }}
      .chip {{ fill: {t['chip']}; stroke: {t['chip_stroke']}; stroke-width: 1; }}
      .chipt {{ font: 500 14px {SANS}; fill: {t['chip_text']}; }}
      .card {{ fill: {t['card']}; stroke: {t['card_stroke']}; stroke-width: 1; }}
      .flow {{ stroke: url(#accentU); stroke-width: 2; fill: none; stroke-dasharray: 6 8; animation: dash 2.4s linear infinite; }}
      @keyframes dash {{ to {{ stroke-dashoffset: -28; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
      {extra_css}
    </style>
  </defs>"""


def svg(w, h, label, body, t, extra_css="", frame=True):
    bgrect = (f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>'
              f'<rect width="{w}" height="{h}" rx="16" fill="url(#dots)"/>'
              f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="none" stroke="{t['card_stroke']}" stroke-opacity=".6"/>') if frame else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n  {defs(t, extra_css)}\n  {bgrect}\n{body}\n</svg>\n')


def text_w(s, size, weight=500):
    k = 0.56 if weight < 600 else 0.6
    return len(s) * size * k


def chips(items, x, y, t, gap=8, h=30, size=14, maxx=None):
    out, cx, cy = [], x, y
    for it in items:
        w = text_w(it, size) + 26
        if maxx and cx + w > maxx:
            cx, cy = x, cy + h + gap
        out.append(f'<rect class="chip" x="{cx:.0f}" y="{cy}" width="{w:.0f}" height="{h}" rx="{h/2}"/>'
                   f'<text class="chipt" x="{cx + w/2:.0f}" y="{cy + h/2 + 5}" text-anchor="middle">{escape(it)}</text>')
        cx += w + gap
    return "\n".join(out), cy + h


def lines(txt_lines, x, y, cls="body", lh=22):
    return "\n".join(f'<text class="{cls}" x="{x}" y="{y + i*lh}">{escape(l)}</text>' for i, l in enumerate(txt_lines))


# ---------- 1. Banner ----------
def banner(t):
    css = f"""
      .cell {{ fill: {t['cell']}; stroke: {t['cell_stroke']}; stroke-width: 1; }}
      .on {{ animation: blink 4s ease-in-out infinite; }}
      .d2 {{ animation-delay: .6s; }} .d3 {{ animation-delay: 1.2s; }} .d4 {{ animation-delay: 1.8s; }}
      .node {{ fill: {t['node_fill']}; stroke: url(#accent); stroke-width: 2; }}
      .core {{ fill: url(#accent); animation: pulse 3s ease-in-out infinite; transform-origin: 1030px 150px; }}
      .ring {{ fill: none; stroke: #6366f1; stroke-width: 1.5; opacity: 0; animation: ring 3s ease-out infinite; transform-origin: 1030px 150px; }}
      .caret {{ fill: #14b8a6; animation: caret 1s steps(1) infinite; }}
      @keyframes blink {{ 0%,100% {{ fill: {t['cell']}; }} 50% {{ fill: {t['cell_on']}; }} }}
      @keyframes pulse {{ 0%,100% {{ transform: scale(1); }} 50% {{ transform: scale(1.08); }} }}
      @keyframes ring {{ 0% {{ opacity: .6; transform: scale(1); }} 100% {{ opacity: 0; transform: scale(2.2); }} }}
      @keyframes caret {{ 50% {{ opacity: 0; }} }}"""
    cells = []
    on = {(0, 1): "", (1, 0): " d2", (1, 2): " d3", (2, 1): " d4", (3, 0): "", (3, 2): " d2"}
    for r in range(4):
        for c in range(3):
            cls = "cell" + ((" on" + on[(r, c)]) if (r, c) in on else "")
            cells.append(f'<rect class="{cls}" x="{742 + c*38}" y="{100 + r*24}" width="34" height="20" rx="3"/>')
    tag = "Convierto operaciones manuales en sistemas que funcionan."
    body = f"""
  <rect x="60" y="64" width="56" height="4" rx="2" fill="url(#accent)"/>
  <text class="h1" x="60" y="128">Juan Vences</text>
  <text class="sub" x="60" y="170">Full Stack Developer · CEO de Zero Digits</text>
  <text class="tag" x="60" y="210">{tag}</text>
  <text class="lbl" x="60" y="250">MORELIA, MICHOACÁN · MX · ~6 AÑOS DE EXPERIENCIA</text>
  <text class="lbl" x="742" y="88">ANTES</text>
  {''.join(cells)}
  <path class="flow" d="M864 110 C 920 110, 940 150, 1000 150"/>
  <path class="flow" d="M864 146 L 1000 150"/>
  <path class="flow" d="M864 182 C 920 182, 940 150, 1000 150"/>
  <text class="lbl" x="1060" y="88" text-anchor="middle">SISTEMA</text>
  <line x1="1030" y1="150" x2="1100" y2="104" stroke="{t['line']}" stroke-width="1.5"/>
  <line x1="1030" y1="150" x2="1116" y2="150" stroke="{t['line']}" stroke-width="1.5"/>
  <line x1="1030" y1="150" x2="1100" y2="196" stroke="{t['line']}" stroke-width="1.5"/>
  <circle class="ring" cx="1030" cy="150" r="22"/>
  <circle class="ring" cx="1030" cy="150" r="22" style="animation-delay:1.5s"/>
  <circle class="core" cx="1030" cy="150" r="14"/>
  <circle class="node" cx="1100" cy="104" r="9"/>
  <circle class="node" cx="1116" cy="150" r="9"/>
  <circle class="node" cx="1100" cy="196" r="9"/>
  <text class="lbl" x="1060" y="236" text-anchor="middle">TICKETS · POS · RBAC</text>"""
    return svg(1200, 300, "Juan Vences — Full Stack Developer · CEO de Zero Digits", body, t, css)


# ---------- 2. Proceso ----------
def process(t):
    steps = [
        ("01", "Entender", ["Mapeo cómo se trabaja hoy:", "hojas, papel, pasos a mano."]),
        ("02", "Diseñar", ["Modelo datos, roles y flujos", "antes de escribir código."]),
        ("03", "Construir", ["Frontend, backend y base de", "datos, de punta a punta."]),
        ("04", "Operar", ["Despliego, doy soporte y", "mejoro con el uso real."]),
    ]
    css = """.num { font: 700 15px %s; fill: #ffffff; }
      .dot { fill: url(#accent); animation: pop 4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
      @keyframes pop { 0%%,100%% { transform: scale(1); } 12%% { transform: scale(1.18); } 24%% { transform: scale(1); } }""" % SANS
    body = ['  <text class="lbl" x="60" y="52">CÓMO TRABAJO</text>',
            '  <path class="flow" d="M170 104 L 1030 104"/>']
    for i, (n, title, desc) in enumerate(steps):
        cx = 170 + i * (860 / 3)
        body.append(f'  <circle cx="{cx:.0f}" cy="104" r="26" fill="{t["bg1"]}"/>'
                    f'<circle class="dot" cx="{cx:.0f}" cy="104" r="22" style="animation-delay:{i}s"/>'
                    f'<text class="num" x="{cx:.0f}" y="109" text-anchor="middle">{n}</text>')
        body.append(f'  <text class="h3" x="{cx:.0f}" y="160" text-anchor="middle">{title}</text>')
        for j, l in enumerate(desc):
            body.append(f'  <text class="body" x="{cx:.0f}" y="{186 + j*20}" text-anchor="middle">{escape(l)}</text>')
    return svg(1200, 240, "Cómo trabajo: entender, diseñar, construir, operar", "\n".join(body), t, css)


# ---------- 3. Proyectos ----------
def projects(t):
    cards = [
        ("EMPRESA · CEO", "Zero Digits",
         ["Consultoría tecnológica y", "productos propios. Estrategia,", "arquitectura, desarrollo y", "coordinación de equipo."],
         ["Next.js", "Laravel", "PostgreSQL"]),
        ("SAAS · ZERO DIGITS", "Momentum",
         ["Gestión para gimnasios,", "nutriólogos y entrenadores:", "miembros, rutinas y", "seguimiento de progreso."],
         ["Next.js", "React", "PostgreSQL"]),
        ("GOBIERNO · CONFIDENCIAL", "Mesa de Servicio SFA",
         ["Tickets centralizados que", "reemplazaron hojas de cálculo:", "RBAC, historial, auditoría y", "reportes en Excel/PDF."],
         ["Laravel", "Vue.js", "MySQL"]),
    ]
    css = """.bar { fill: url(#accent); }
      .glow { fill: url(#accent); opacity: .10; }"""
    body = ['  <text class="lbl" x="0" y="20">EN QUÉ ESTOY AHORA</text>']
    w, gap, y0, h = 384, 24, 40, 300
    for i, (tag, title, desc, stack) in enumerate(cards):
        x = i * (w + gap)
        body.append(f'  <rect class="card" x="{x + .5}" y="{y0 + .5}" width="{w - 1}" height="{h - 1}" rx="14"/>')
        body.append(f'  <rect class="bar" x="{x + 24}" y="{y0 + 24}" width="36" height="4" rx="2"/>')
        body.append(f'  <circle class="glow" cx="{x + w - 40}" cy="{y0 + 44}" r="22"/>'
                    f'<circle cx="{x + w - 40}" cy="{y0 + 44}" r="6" fill="url(#accent)"/>')
        body.append(f'  <text class="lbl" x="{x + 24}" y="{y0 + 56}">{tag}</text>')
        body.append(f'  <text class="h2" x="{x + 24}" y="{y0 + 96}">{escape(title)}</text>')
        body.append(lines(desc, x + 24, y0 + 130))
        c, _ = chips(stack, x + 24, y0 + h - 54, t, size=13, h=28)
        body.append(c)
    return svg(1200, 345, "Proyectos: Zero Digits, Momentum, Mesa de Servicio SFA", "\n".join(body), t, css, frame=False)


# ---------- 4. Stack ----------
def stack(t):
    rows = [
        ("FRONTEND", ["Next.js", "React", "Vue.js", "TypeScript", "JavaScript", "Tailwind CSS", "shadcn/ui", "Bootstrap", "Motion"]),
        ("BACKEND", ["Laravel", "PHP", "Sanctum", "Spatie Permission", "APIs REST", "WebPush"]),
        ("DATOS", ["PostgreSQL", "MySQL", "Supabase"]),
        ("INFRA", ["Vercel", "AWS"]),
    ]
    body = ['  <text class="lbl" x="60" y="52">STACK</text>']
    y = 80
    for label, items in rows:
        body.append(f'  <text class="lbl" x="60" y="{y + 20}">{label}</text>')
        c, bottom = chips(items, 190, y, t, maxx=1140)
        body.append(c)
        y = bottom + 18
    h = y + 6
    return svg(1200, h, "Stack: " + ", ".join(i for _, its in rows for i in its), "\n".join(body), t)


# ---------- 5. Trayectoria ----------
def timeline(t):
    items = [
        ("2020 – 2022", "Mega Dulces de los Altos", ["Rutas de reparto con vehículos", "y choferes; cajas y folios POS."]),
        ("2022 – 2023", "Telecable", ["Rediseño del POS “Perseo”,", "permisos, planes y facturación."]),
        ("2023 – hoy", "Gobierno de Michoacán", ["Full Stack de la Mesa de", "Servicio de la SFA."]),
        ("Hoy", "Zero Digits", ["Fundador y CEO: consultoría", "y productos propios."]),
    ]
    css = """.tick { fill: url(#accent); }
      .now { fill: none; stroke: #14b8a6; stroke-width: 2; animation: ring 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }
      @keyframes ring { 0% { opacity: .8; transform: scale(1); } 100% { opacity: 0; transform: scale(2.4); } }"""
    body = ['  <text class="lbl" x="60" y="52">TRAYECTORIA</text>',
            f'  <line x1="60" y1="96" x2="1140" y2="96" stroke="{t["line"]}" stroke-width="2"/>',
            '  <line x1="60" y1="96" x2="1140" y2="96" stroke="url(#accentU)" stroke-width="2" opacity=".7"/>']
    step = 1080 / 4
    for i, (when, where, desc) in enumerate(items):
        x = 60 + i * step
        body.append(f'  <circle class="tick" cx="{x + 8:.0f}" cy="96" r="7"/>')
        if i == len(items) - 1:
            body.append(f'  <circle class="now" cx="{x + 8:.0f}" cy="96" r="7"/>')
        body.append(f'  <text class="lbl" x="{x:.0f}" y="132">{when.upper()}</text>')
        body.append(f'  <text class="h3" x="{x:.0f}" y="160">{escape(where)}</text>')
        body.append(lines(desc, int(x), 186, lh=20))
    body.append(f'  <text class="body" x="60" y="250">🎓 Ingeniería en Desarrollo y Gestión de Software · Universidad Tecnológica de Morelia</text>')
    return svg(1200, 280, "Trayectoria: Mega Dulces de los Altos, Telecable, Gobierno de Michoacán, Zero Digits", "\n".join(body), t, css)


for name, fn in [("banner", banner), ("process", process), ("projects", projects), ("stack", stack), ("timeline", timeline)]:
    for theme, pal in THEMES.items():
        with open(os.path.join(OUT, f"{name}-{theme}.svg"), "w") as f:
            f.write(fn(pal))
print("ok")
