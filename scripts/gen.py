"""Genera los SVG del perfil de GitHub (tema claro y oscuro).

Uso:  python3 scripts/gen.py
Edita los textos en las funciones de cada sección y vuelve a ejecutar.
"""
import os
from xml.sax.saxutils import escape as esc

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- tokens
THEMES = {
    "dark": dict(bg1="#0a0f1e", bg2="#0f1730", surface="#111a2e", surface2="#0c1426",
                 border="#1f2a44", border2="#2a3a5c", text="#f1f5f9", sub="#cbd5e1",
                 muted="#94a3b8", faint="#64748b", chip="#16213a", skel="#1e293b",
                 dot="#ffffff", dot_op=".05", shadow=".45"),
    "light": dict(bg1="#ffffff", bg2="#f4f6ff", surface="#ffffff", surface2="#f8fafc",
                  border="#e2e8f0", border2="#cbd5e1", text="#0b1220", sub="#334155",
                  muted="#475569", faint="#64748b", chip="#f1f5f9", skel="#e2e8f0",
                  dot="#0f172a", dot_op=".07", shadow=".10"),
}
TEAL, INDIGO, AMBER, GREEN = "#14b8a6", "#6366f1", "#f59e0b", "#22c55e"
SANS = '-apple-system, BlinkMacSystemFont, "Segoe UI", "Inter", Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace'
W = 1200


def tw(s, size, k=0.56):
    return len(s) * size * k


def base_css(t):
    return f"""
      .display {{ font: 800 64px {SANS}; fill: {t['text']}; letter-spacing: -1.5px; }}
      .lead {{ font: 700 28px {SANS}; fill: {t['text']}; letter-spacing: -.4px; }}
      .h2 {{ font: 700 26px {SANS}; fill: {t['text']}; letter-spacing: -.3px; }}
      .h3 {{ font: 650 19px {SANS}; fill: {t['text']}; }}
      .p {{ font: 400 16px {SANS}; fill: {t['muted']}; }}
      .s {{ font: 400 14.5px {SANS}; fill: {t['muted']}; }}
      .eyebrow {{ font: 600 12px {MONO}; fill: {t['faint']}; letter-spacing: 1.6px; }}
      .num {{ font: 700 13px {MONO}; fill: {TEAL}; letter-spacing: 1px; }}
      .stat {{ font: 800 34px {SANS}; fill: url(#gradU); letter-spacing: -.5px; }}
      .chip {{ fill: {t['chip']}; stroke: {t['border2']}; stroke-width: 1; }}
      .chipt {{ font: 500 13.5px {SANS}; fill: {t['sub']}; }}
      .surface {{ fill: {t['surface']}; stroke: {t['border']}; stroke-width: 1; }}
      .flow {{ stroke: url(#gradU); stroke-width: 2; fill: none; stroke-dasharray: 6 8; animation: dash 2.4s linear infinite; }}
      @keyframes dash {{ to {{ stroke-dashoffset: -28; }} }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}"""


def doc(h, label, body, t, css="", panel=True):
    bg = ""
    if panel:
        bg = (f'<rect width="{W}" height="{h}" rx="20" fill="url(#bg)"/>'
              f'<rect width="{W}" height="{h}" rx="20" fill="url(#dots)"/>'
              f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="20" fill="none" stroke="{t["border"]}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{esc(label)}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
    <linearGradient id="grad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{INDIGO}"/></linearGradient>
    <linearGradient id="gradU" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0"><stop offset="0" stop-color="{TEAL}"/><stop offset=".55" stop-color="{INDIGO}"/></linearGradient>
    <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{INDIGO}" stop-opacity=".28"/><stop offset="1" stop-color="{INDIGO}" stop-opacity="0"/></radialGradient>
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{t['dot']}" opacity="{t['dot_op']}"/></pattern>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#000" flood-opacity="{t['shadow']}"/></filter>
    <style>{base_css(t)}{css}
    </style>
  </defs>
  {bg}
{body}
</svg>
"""


def header(n, title, x=56, y=64, t=None, right=None):
    out = [f'<text class="num" x="{x}" y="{y}">{n}</text>',
           f'<text class="h2" x="{x + 36}" y="{y + 2}">{esc(title)}</text>']
    lx = x + 36 + tw(title, 26, .58) + 20
    out.append(f'<line x1="{lx:.0f}" y1="{y - 7}" x2="{W - x}" y2="{y - 7}" stroke="{t["border2"]}" stroke-width="1"/>')
    return "\n  ".join(out)


def chips(items, x, y, h=30, size=13.5, gap=8, maxx=W - 56):
    out, cx, cy = [], x, y
    for it in items:
        w = tw(it, size) + 26
        if cx + w > maxx:
            cx, cy = x, cy + h + gap
        out.append(f'<rect class="chip" x="{cx:.0f}" y="{cy}" width="{w:.0f}" height="{h}" rx="{h/2}"/>'
                   f'<text class="chipt" x="{cx + w/2:.0f}" y="{cy + h/2 + 4.5}" text-anchor="middle">{esc(it)}</text>')
        cx += w + gap
    return "\n  ".join(out), cy + h


def para(lines_, x, y, cls="p", lh=24, anchor="start"):
    return "\n  ".join(f'<text class="{cls}" x="{x}" y="{y + i*lh}" text-anchor="{anchor}">{esc(l)}</text>'
                       for i, l in enumerate(lines_))


# ---------------------------------------------------------------- hero
def hero(t):
    H = 460
    # ventana ilustrativa
    wx, wy, ww, wh = 664, 56, 480, 348
    colw, gap = 144, 12
    cols = ["NUEVO", "EN PROCESO", "RESUELTO"]
    cx0 = wx + 16
    css = f"""
      .win {{ fill: {t['surface']}; stroke: {t['border2']}; stroke-width: 1; }}
      .bar {{ fill: {t['surface2']}; }}
      .col {{ fill: {t['surface2']}; }}
      .colh {{ font: 600 10.5px {MONO}; fill: {t['faint']}; letter-spacing: 1.2px; }}
      .skel {{ fill: {t['skel']}; }}
      .slot {{ fill: none; stroke: {t['border2']}; stroke-dasharray: 4 4; }}
      .tcard {{ fill: {t['surface']}; stroke: {t['border2']}; }}
      .ttitle {{ font: 600 12.5px {SANS}; fill: {t['text']}; }}
      .tmeta {{ font: 500 10.5px {MONO}; fill: {t['faint']}; }}
      .mover {{ animation: move 9s cubic-bezier(.65,0,.35,1) infinite, fade 9s linear infinite; }}
      .status {{ animation: status 9s steps(1) infinite; }}
      .toast {{ animation: toast 9s ease-in-out infinite; opacity: 0; }}
      .toastt {{ font: 500 12px {SANS}; fill: {t['bg1']}; }}
      .count {{ animation: count 9s steps(1) infinite; }}
      @keyframes move {{ 0%,22% {{ transform: translateX(0); }} 30%,55% {{ transform: translateX({colw + gap}px); }} 63%,100% {{ transform: translateX({2*(colw + gap)}px); }} }}
      @keyframes fade {{ 0% {{ opacity: 0; }} 4%,94% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
      @keyframes status {{ 0% {{ fill: {INDIGO}; }} 30% {{ fill: {AMBER}; }} 63% {{ fill: {GREEN}; }} }}
      @keyframes toast {{ 0%,64% {{ opacity: 0; transform: translateY(8px); }} 68%,90% {{ opacity: 1; transform: translateY(0); }} 95%,100% {{ opacity: 0; transform: translateY(8px); }} }}"""
    b = []
    b.append(f'<circle cx="930" cy="230" r="260" fill="url(#glow)"/>')
    # texto
    b.append(f'<text class="eyebrow" x="56" y="84">FULL STACK DEVELOPER · CEO DE ZERO DIGITS</text>')
    b.append(f'<text class="display" x="52" y="156">Juan Vences</text>')
    b.append(f'<text class="lead" x="56" y="208">Convierto operaciones manuales</text>')
    b.append(f'<text class="lead" x="56" y="244" style="fill:url(#gradU)">en sistemas que funcionan.</text>')
    b.append(para(["Tickets, puntos de venta, logística y permisos:",
                   "de la hoja de cálculo a producción."], 56, 286, "p", 24))
    stats = [("~6", "años construyendo", "software"), ("3", "sectores: retail,", "telecom y gobierno"),
             ("1", "empresa fundada:", "Zero Digits")]
    for i, (n, a, c) in enumerate(stats):
        x = 56 + i * 190
        b.append(f'<line x1="{x}" y1="346" x2="{x + 160}" y2="346" stroke="{t["border2"]}"/>')
        b.append(f'<text class="stat" x="{x}" y="390">{n}</text>')
        b.append(para([a, c], x, 414, "s", 19))
    # ventana
    b.append(f'<g filter="url(#shadow)"><rect class="win" x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></g>')
    b.append(f'<path class="bar" d="M{wx+1} {wy+36} V{wy+14} a13 13 0 0 1 13 -13 H{wx+ww-14} a13 13 0 0 1 13 13 V{wy+36} Z"/>')
    b.append(f'<line x1="{wx}" y1="{wy+36}" x2="{wx+ww}" y2="{wy+36}" stroke="{t["border"]}"/>')
    for i, c in enumerate(["#ef4444", AMBER, GREEN]):
        b.append(f'<circle cx="{wx + 20 + i*16}" cy="{wy + 18}" r="5" fill="{c}" opacity=".85"/>')
    b.append(f'<text class="tmeta" x="{wx + ww/2}" y="{wy + 22}" text-anchor="middle">mesa-de-servicio · vista ilustrativa</text>')
    ty = wy + 52
    for i, name in enumerate(cols):
        x = cx0 + i * (colw + gap)
        b.append(f'<rect class="col" x="{x}" y="{ty}" width="{colw}" height="{wh - 68}" rx="10"/>')
        b.append(f'<text class="colh" x="{x + 12}" y="{ty + 22}">{name}</text>')
        b.append(f'<rect class="slot" x="{x + 8}" y="{ty + 34}" width="{colw - 16}" height="76" rx="8"/>')
        nskel = [2, 1, 2][i]
        for k in range(nskel):
            sy = ty + 122 + k * 70
            b.append(f'<rect class="tcard" x="{x + 8}" y="{sy}" width="{colw - 16}" height="60" rx="8"/>'
                     f'<rect class="skel" x="{x + 18}" y="{sy + 14}" width="{colw - 50}" height="8" rx="4"/>'
                     f'<rect class="skel" x="{x + 18}" y="{sy + 30}" width="{colw - 76}" height="8" rx="4"/>'
                     f'<circle class="skel" cx="{x + colw - 24}" cy="{sy + 44}" r="7"/>')
    # ticket animado
    mx, my = cx0 + 8, ty + 34
    b.append(f'<g class="mover">'
             f'<rect x="{mx}" y="{my}" width="{colw - 16}" height="76" rx="8" fill="{t["surface"]}" stroke="url(#grad)" stroke-width="1.5"/>'
             f'<rect x="{mx}" y="{my + 10}" width="3" height="56" rx="1.5" fill="url(#grad)"/>'
             f'<text class="tmeta" x="{mx + 14}" y="{my + 20}">#1042 · ALTA</text>'
             f'<text class="ttitle" x="{mx + 14}" y="{my + 40}">Falla en caja 3</text>'
             f'<circle class="status" cx="{mx + 18}" cy="{my + 59}" r="4" fill="{INDIGO}"/>'
             f'<text class="tmeta" x="{mx + 28}" y="{my + 63}">Sucursal 3</text>'
             f'</g>')
    # toast
    tx, ty2 = wx + ww - 252, wy + wh - 54
    b.append(f'<g class="toast"><rect x="{tx}" y="{ty2}" width="236" height="40" rx="10" fill="{t["text"]}"/>'
             f'<circle cx="{tx + 20}" cy="{ty2 + 20}" r="8" fill="{GREEN}"/>'
             f'<path d="M{tx+16} {ty2+20} l3 3 l5 -6" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/>'
             f'<text x="{tx + 36}" y="{ty2 + 24}" class="toastt">#1042 resuelto · aviso enviado</text></g>')
    return doc(H, "Juan Vences, Full Stack Developer y CEO de Zero Digits. Convierto operaciones manuales en sistemas que funcionan.",
               "  " + "\n  ".join(b), t, css)


# ---------------------------------------------------------------- 01 proceso
def process(t):
    H = 270
    steps = [("Entender", ["Observo cómo se trabaja hoy:", "hojas, papel y pasos a mano."]),
             ("Diseñar", ["Modelo datos, roles y flujos", "antes de escribir código."]),
             ("Construir", ["Frontend, backend y base de", "datos, de punta a punta."]),
             ("Operar", ["Despliego, doy soporte y", "mejoro con el uso real."])]
    css = f""".step {{ fill: url(#grad); animation: pop 4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
      .stepn {{ font: 700 14px {SANS}; fill: #fff; }}
      @keyframes pop {{ 0%,100% {{ transform: scale(1); }} 10% {{ transform: scale(1.15); }} 20% {{ transform: scale(1); }} }}"""
    b = [header("01", "Cómo trabajo", t=t)]
    xs = [180 + i * 280 for i in range(4)]
    b.append(f'<path class="flow" d="M{xs[0]} 132 L {xs[-1]} 132"/>')
    for i, ((ttl, d), x) in enumerate(zip(steps, xs)):
        b.append(f'<circle cx="{x}" cy="132" r="27" fill="{t["bg1"]}"/>'
                 f'<circle class="step" cx="{x}" cy="132" r="22" style="animation-delay:{i}s"/>'
                 f'<text class="stepn" x="{x}" y="137" text-anchor="middle">{i+1:02d}</text>')
        b.append(f'<text class="h3" x="{x}" y="190" text-anchor="middle">{ttl}</text>')
        b.append(para(d, x, 216, "s", 21, "middle"))
    return doc(H, "Cómo trabajo: entender, diseñar, construir y operar.", "  " + "\n  ".join(b), t, css)


# ---------------------------------------------------------------- 02 casos
def case_featured(t):
    H = 400
    css = f""".tag {{ font: 600 11px {MONO}; letter-spacing: 1.3px; fill: {TEAL}; }}
      .lbl {{ font: 600 11px {MONO}; letter-spacing: 1.3px; fill: {t['faint']}; }}
      .xcell {{ fill: {t['skel']}; }}
      .mod {{ fill: {t['surface']}; stroke: {t['border2']}; }}
      .modt {{ font: 500 13.5px {SANS}; fill: {t['sub']}; }}
      .tick {{ fill: url(#grad); }}"""
    b = [header("02", "Casos", t=t)]
    b.append(f'<text class="tag" x="56" y="116">GOBIERNO DE MICHOACÁN · CONFIDENCIAL</text>')
    b.append(f'<text class="h2" x="56" y="152">Mesa de Servicio SFA</text>')
    # problema
    b.append(f'<text class="lbl" x="56" y="196">PROBLEMA</text>')
    b.append(para(["Las solicitudes de soporte de toda la", "Secretaría se llevaban en hojas de cálculo:",
                   "sin historial, sin responsables claros", "y sin reportes confiables."], 56, 222, "s", 22))
    # flecha
    b.append(f'<path class="flow" d="M432 230 L 500 230"/>')
    b.append(f'<path d="M496 224 l8 6 l-8 6" fill="none" stroke="{INDIGO}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    # solución
    b.append(f'<text class="lbl" x="532" y="196">SOLUCIÓN · PLATAFORMA CENTRALIZADA DE TICKETS</text>')
    mods = ["Autenticación y roles (RBAC)", "Catálogos organizacionales", "Tickets con historial",
            "Bitácora de actividad", "Notificaciones por correo", "Reportes en Excel y PDF",
            "Prioridades y categorías", "Auditoría"]
    for i, m in enumerate(mods):
        x = 532 + (i % 2) * 306
        y = 212 + (i // 2) * 30
        b.append(f'<circle class="tick" cx="{x + 6}" cy="{y + 9}" r="4"/>'
                 f'<text class="modt" x="{x + 20}" y="{y + 14}">{esc(m)}</text>')
    b.append(f'<line x1="56" y1="{H - 56}" x2="{W - 56}" y2="{H - 56}" stroke="{t["border"]}"/>')
    b.append(f'<text class="lbl" x="56" y="{H - 26}">STACK</text>')
    b.append(f'<text class="s" x="120" y="{H - 25}">Laravel · PHP · Vue.js · MySQL · Bootstrap · DataTables</text>')
    b.append(f'<text class="s" x="{W - 56}" y="{H - 25}" text-anchor="end" style="font-style:italic">Proyecto gubernamental: sin capturas ni datos internos.</text>')
    return doc(H, "Caso: Mesa de Servicio SFA. Reemplazó hojas de cálculo con una plataforma de tickets con roles, historial, bitácora, notificaciones, reportes y auditoría.",
               "  " + "\n  ".join(b), t, css)


def case_pair(t):
    H = 300
    css = f""".tag {{ font: 600 11px {MONO}; letter-spacing: 1.3px; fill: {TEAL}; }}
      .lbl {{ font: 600 11px {MONO}; letter-spacing: 1.3px; fill: {t['faint']}; }}"""
    cards = [
        ("MI EMPRESA · CEO", "Zero Digits",
         ["Consultoría tecnológica y productos propios.", "Llevo estrategia, arquitectura de software,",
          "desarrollo full stack y la relación con", "clientes y equipo."],
         ["Next.js", "TypeScript", "Laravel", "PostgreSQL"]),
        ("SAAS · ZERO DIGITS", "Momentum",
         ["Plataforma para gimnasios, nutriólogos y", "entrenadores personales: gestión de",
          "miembros, rutinas y seguimiento del", "progreso de cada persona."],
         ["Next.js", "React", "PostgreSQL"]),
    ]
    b = []
    cw, gap = 584, 32
    for i, (tag, title, desc, st) in enumerate(cards):
        x = i * (cw + gap)
        b.append(f'<rect x="{x + .5}" y=".5" width="{cw - 1}" height="{H - 1}" rx="20" fill="url(#bg)" stroke="{t["border"]}"/>')
        b.append(f'<rect x="{x + .5}" y=".5" width="{cw - 1}" height="{H - 1}" rx="20" fill="url(#dots)"/>')
        b.append(f'<rect x="{x + 40}" y="40" width="40" height="4" rx="2" fill="url(#grad)"/>')
        b.append(f'<text class="tag" x="{x + 40}" y="76">{tag}</text>')
        b.append(f'<text class="h2" x="{x + 40}" y="112">{title}</text>')
        b.append(para(desc, x + 40, 146, "s", 22))
        c, _ = chips(st, x + 40, H - 66, h=28, maxx=x + cw - 40)
        b.append(c)
    return doc(H, "Zero Digits, mi empresa de consultoría y productos, y Momentum, SaaS para gimnasios, nutriólogos y entrenadores.",
               "  " + "\n  ".join(b), t, css, panel=False)


# ---------------------------------------------------------------- 03 stack
def stack(t):
    rows = [("FRONTEND", ["Next.js", "React", "Vue.js", "TypeScript", "JavaScript", "Tailwind CSS", "shadcn/ui", "Bootstrap", "Motion"]),
            ("BACKEND", ["Laravel", "PHP", "Sanctum", "Spatie Permission", "APIs REST", "WebPush"]),
            ("DATOS", ["PostgreSQL", "MySQL", "Supabase"]),
            ("INFRA", ["Vercel", "AWS"])]
    b = [header("03", "Stack", t=t)]
    y = 100
    for lbl, items in rows:
        b.append(f'<text class="eyebrow" x="56" y="{y + 20}">{lbl}</text>')
        c, bottom = chips(items, 196, y)
        b.append(c)
        y = bottom + 14
    H = y + 30
    return doc(H, "Stack: " + ", ".join(i for _, its in rows for i in its) + ".", "  " + "\n  ".join(b), t)


# ---------------------------------------------------------------- 04 trayectoria
def timeline(t):
    H = 300
    items = [("2020 – 2022", "Mega Dulces de los Altos", ["Rutas de reparto con vehículos", "y choferes; cajas y folios POS."]),
             ("2022 – 2023", "Telecable", ["Rediseño del POS “Perseo”,", "permisos, planes y facturación."]),
             ("2023 – hoy", "Gobierno de Michoacán", ["Full Stack de la Mesa de", "Servicio de la SFA."]),
             ("Hoy", "Zero Digits", ["Fundador y CEO: consultoría", "y productos propios."])]
    css = f""".now {{ fill: none; stroke: {TEAL}; stroke-width: 2; animation: ring 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes ring {{ 0% {{ opacity: .8; transform: scale(1); }} 100% {{ opacity: 0; transform: scale(2.4); }} }}"""
    b = [header("04", "Trayectoria", t=t)]
    b.append(f'<line x1="56" y1="122" x2="{W-56}" y2="122" stroke="url(#gradU)" stroke-width="2" opacity=".8"/>')
    step = (W - 112) / 4
    for i, (when, where, d) in enumerate(items):
        x = 56 + i * step
        b.append(f'<circle cx="{x + 7:.0f}" cy="122" r="7" fill="url(#grad)"/>')
        if i == 3:
            b.append(f'<circle class="now" cx="{x + 7:.0f}" cy="122" r="7"/>')
        b.append(f'<text class="eyebrow" x="{x:.0f}" y="160">{when.upper()}</text>')
        b.append(f'<text class="h3" x="{x:.0f}" y="188">{esc(where)}</text>')
        b.append(para(d, int(x), 214, "s", 21))
    b.append(f'<text class="s" x="56" y="{H - 30}">Ingeniería en Desarrollo y Gestión de Software · Universidad Tecnológica de Morelia</text>')
    return doc(H, "Trayectoria: Mega Dulces de los Altos 2020 a 2022, Telecable 2022 a 2023, Gobierno de Michoacán desde 2023 y Zero Digits hoy.",
               "  " + "\n  ".join(b), t, css)


# ---------------------------------------------------------------- 05 CTA
def cta(t):
    H = 240
    css = f""".btn {{ fill: url(#grad); }}
      .btnt {{ font: 700 16px {SANS}; fill: #fff; }}
      .arrow {{ animation: nudge 1.8s ease-in-out infinite; }}
      @keyframes nudge {{ 0%,100% {{ transform: translateX(0); }} 50% {{ transform: translateX(4px); }} }}"""
    b = [f'<circle cx="{W - 180}" cy="120" r="220" fill="url(#glow)"/>',
         f'<text class="num" x="56" y="72">05</text>',
         f'<text class="lead" x="56" y="118">¿Tienes un proceso que vive en Excel?</text>',
         para(["Cuéntame cómo trabajan hoy y lo convertimos en un sistema."], 56, 154, "p"),
         f'<text class="eyebrow" x="56" y="196">JUANJESUS9090@GMAIL.COM</text>']
    bx, by, bw, bh = W - 56 - 220, 96, 220, 56
    b.append(f'<rect class="btn" x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="28"/>'
             f'<text class="btnt" x="{bx + 32}" y="{by + 34}">Escríbeme</text>'
             f'<g class="arrow"><path d="M{bx + bw - 64} {by + 28} h22 m-8 -8 l8 8 l-8 8" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return doc(H, "¿Tienes un proceso que vive en Excel? Escríbeme a juanjesus9090@gmail.com.", "  " + "\n  ".join(b), t, css)


SECTIONS = [("hero", hero), ("process", process), ("case-featured", case_featured),
            ("case-pair", case_pair), ("stack", stack), ("timeline", timeline), ("cta", cta)]

if __name__ == "__main__":
    for f in os.listdir(OUT):
        if f.endswith(".svg"):
            os.remove(os.path.join(OUT, f))
    for name, fn in SECTIONS:
        for theme, pal in THEMES.items():
            with open(os.path.join(OUT, f"{name}-{theme}.svg"), "w") as fh:
                fh.write(fn(pal))
    print("ok")
