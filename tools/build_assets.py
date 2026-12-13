"""Genera los SVG del README del perfil (negro + verde, estilo GitHub).

Uso: python tools/build_assets.py  -> escribe en assets/
Los SVG usan animaciones SMIL/CSS, que GitHub muestra dentro de <img>.
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / 'assets'
OUT.mkdir(exist_ok=True)

BG, CARD, LINE = '#0d1117', '#161b22', '#30363d'
TEXT, MUTED = '#e6edf3', '#8b949e'
G = ['#0e4429', '#006d32', '#26a641', '#39d353']  # verdes del gráfico de contribuciones
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'SFMono-Regular',Menlo,monospace"
SANS = "'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"


def w(name, svg):
    (OUT / name).write_text(svg.strip() + '\n', encoding='utf-8')


def typing(x, y, text, begin, size=20, color=TEXT, weight=400, cps=26, cid='c'):
    """Línea que se 'escribe' carácter por carácter (recorte que crece por pasos)."""
    n = len(text)
    cw = size * 0.62  # ancho aproximado de un carácter monoespaciado
    full = n * cw + 8
    dur = max(n / cps, 0.3)
    vals = ';'.join(f'{min(i * cw, full):.1f}' for i in range(n + 1)) + f';{full:.1f}'
    return f'''
  <clipPath id="{cid}"><rect x="{x}" y="{y - size}" height="{size + 10}" width="0">
    <animate attributeName="width" values="{vals}" calcMode="discrete" begin="{begin}s" dur="{dur:.2f}s" fill="freeze"/>
  </rect></clipPath>
  <text x="{x}" y="{y}" clip-path="url(#{cid})" font-family="{MONO}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(text)}</text>''', begin + dur


# ---------------------------------------------------------------- banner
def header():
    W, H = 1000, 330
    random.seed(7)
    # bloque tipo gráfico de contribuciones a la derecha
    cells = []
    cols, rows, s, gap = 17, 7, 16, 4
    gx0, gy0 = W - 40 - cols * (s + gap) + gap, 104
    for c in range(cols):
        for r in range(rows):
            lvl = random.choices([None, 0, 1, 2, 3], weights=[3, 3, 3, 2, 2])[0]
            fill = '#161b22' if lvl is None else G[lvl]
            x, y = gx0 + c * (s + gap), gy0 + r * (s + gap)
            anim = ''
            if lvl is not None and random.random() < 0.45:
                d = random.uniform(2.5, 5.5); b = random.uniform(0, 4)
                anim = f'<animate attributeName="opacity" values="1;.35;1" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/>'
            cells.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="3" fill="{fill}">{anim}</rect>')

    lines, t = [], 0.6
    x0 = 44
    def prompt(y, cmd, out, out_color, out_weight=600, out_size=22):
        nonlocal t
        p = f'<text x="{x0}" y="{y}" font-family="{MONO}" font-size="16" fill="{G[3]}" opacity="0">$<animate attributeName="opacity" to="1" begin="{t:.2f}s" dur="0.01s" fill="freeze"/></text>'
        a, t2 = typing(x0 + 18, y, cmd, t, size=16, color=MUTED, cid=f'c{len(lines)}a')
        b, t3 = typing(x0, y + 32, out, t2 + 0.25, size=out_size, color=out_color, weight=out_weight, cps=30, cid=f'c{len(lines)}b')
        lines.append(p + a + b)
        t = t3 + 0.35
    prompt(104, 'whoami', 'Edwin Velásquez', TEXT, 700, 30)
    prompt(184, 'cat rol.txt', 'Ingeniero de Software · Full Stack', G[3], 600, 21)
    prompt(260, 'ls ~/stack', 'TypeScript · React · Next.js · Node.js · Python', TEXT, 400, 18)

    return f'''
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Edwin Velásquez · Ingeniero de Software · Full Stack">
  <defs>
    <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{BG}" stop-opacity="1"/><stop offset=".35" stop-color="{BG}" stop-opacity="0"/></linearGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#1f2a1f"/></pattern>
  </defs>
  <rect width="{W}" height="{H}" rx="16" fill="{BG}"/>
  <rect width="{W}" height="{H}" rx="16" fill="url(#dots)"/>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{LINE}"/>
  <!-- barra de terminal -->
  <circle cx="30" cy="30" r="6" fill="#ff5f57"/><circle cx="50" cy="30" r="6" fill="#febc2e"/><circle cx="70" cy="30" r="6" fill="#28c840"/>
  <text x="{W / 2}" y="35" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">edwin@github: ~</text>
  <line x1="0" y1="56" x2="{W}" y2="56" stroke="{LINE}"/>
  {''.join(cells)}
  <rect x="{gx0 - 60}" y="90" width="140" height="160" fill="url(#fade)"/>
  {''.join(lines)}
  <!-- cursor -->
  <rect x="{x0}" y="304" width="11" height="3" fill="{G[3]}" opacity="0">
    <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.01;.5;.51" dur="1s" begin="{t:.2f}s" repeatCount="indefinite"/>
  </rect>
  <!-- línea de escaneo -->
  <rect x="0" y="56" width="{W}" height="2" fill="{G[3]}" opacity=".18">
    <animate attributeName="y" values="58;{H - 4};58" dur="7s" repeatCount="indefinite"/>
  </rect>
</svg>'''


# ---------------------------------------------------------------- cifras
def metrics():
    items = [('4', 'años construyendo', 'software para clientes'), ('2.000+', 'usuarios en la plataforma', 'que mantengo'),
             ('3', 'plataformas en', 'producción'), ('24/7', 'workers que capturan', 'eventos sin duplicados')]
    W, H, cw = 1000, 130, 235
    out = []
    for i, (n, a, b) in enumerate(items):
        x = 10 + i * (cw + 15)
        d = 0.25 * i
        out.append(f'''
  <g opacity="0"><animate attributeName="opacity" to="1" begin="{d}s" dur=".6s" fill="freeze"/>
    <animateTransform attributeName="transform" type="translate" values="0 12;0 0" begin="{d}s" dur=".6s" fill="freeze"/>
    <rect x="{x}" y="10" width="{cw}" height="{H - 20}" rx="12" fill="{CARD}" stroke="{LINE}"/>
    <rect x="{x}" y="10" width="4" height="{H - 20}" rx="2" fill="{G[3]}"/>
    <text x="{x + 24}" y="62" font-family="{SANS}" font-size="38" font-weight="700" fill="{G[3]}">{escape(n)}</text>
    <text x="{x + 24}" y="88" font-family="{SANS}" font-size="14" fill="{TEXT}">{escape(a)}</text>
    <text x="{x + 24}" y="106" font-family="{SANS}" font-size="14" fill="{MUTED}">{escape(b)}</text>
  </g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="4 años · 2.000+ usuarios · 3 plataformas en producción · workers 24/7">{''.join(out)}
</svg>'''


# ---------------------------------------------------------------- tarjetas de proyecto
ICONS = {  # íconos de línea propios (cuadrícula 24x24), trazo verde
    'cap':    '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/><path d="M22 9v6"/>',
    'chart':  '<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>',
    'receipt':'<path d="M6 2h12v20l-3-2-3 2-3-2-3 2z"/><path d="M9 7h6M9 11h6M9 15h4"/>',
    'film':   '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M10 9l5 3-5 3z"/>',
    'chat':   '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    'bolt':   '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
}


def shades(hexc):
    """Desde un color de acento: [fondo oscuro, borde, medio, acento]."""
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    bg = (13, 17, 23)
    mix = lambda t: '#%02x%02x%02x' % tuple(round(c * t + k * (1 - t)) for c, k in zip((r, g, b), bg))
    return [mix(.16), mix(.45), mix(.8), hexc]


def card(icon, title, tag, lines, stack, private, color):
    C = shades(color)
    W, H = 490, 190
    chips, cx = [], 22
    for s in stack:
        cwid = int(len(s) * 7.4 + 20)
        chips.append(f'<rect x="{cx}" y="146" width="{cwid}" height="24" rx="12" fill="{C[0]}" stroke="{C[1]}"/>'
                     f'<text x="{cx + cwid / 2}" y="162.5" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{C[3]}">{escape(s)}</text>')
        cx += cwid + 8
    desc = ''.join(f'<text x="22" y="{92 + i * 21}" font-family="{SANS}" font-size="14.5" fill="{MUTED}">{escape(l)}</text>' for i, l in enumerate(lines))
    badge = 'privado · ver en el portafolio' if private else 'código público ↗'
    tw = len(tag) * 7.6 + 22
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}: {escape(' '.join(lines))}">
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{BG}" stroke="{LINE}"/>
  <rect x="0" y="0" width="{W}" height="3" rx="1.5" fill="{C[3]}" opacity=".9">
    <animate attributeName="opacity" values=".9;.35;.9" dur="4s" repeatCount="indefinite"/>
  </rect>
  <rect x="18" y="24" width="34" height="34" rx="9" fill="{C[0]}" stroke="{C[1]}"/>
  <g transform="translate(24 30) scale(.92)" fill="none" stroke="{C[3]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>
  <text x="64" y="48" font-family="{SANS}" font-size="20" font-weight="700" fill="{TEXT}">{escape(title)}</text>
  <rect x="{W - 22 - tw}" y="31" width="{tw}" height="24" rx="12" fill="none" stroke="{C[2]}"/>
  <text x="{W - 22 - tw / 2}" y="47.5" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{C[3]}">{escape(tag)}</text>
  {desc}
  {''.join(chips)}
  <text x="64" y="{68}" font-family="{MONO}" font-size="11.5" fill="{C[2] if not private else MUTED}">{badge}</text>
</svg>'''


PROJECTS = [
    ('elearning', 'cap', 'Plataformas de e-learning', 'plataforma',
     ['Tres plataformas de cursos con pagos y aula virtual:', '2.000+ usuarios, 3.000+ matrículas. Migración', 'masiva sin perder datos (automatización en Python).'],
     ['Next.js', 'TypeScript', 'PostgreSQL', 'Redis'], True, '#58a6ff'),
    ('cammetrics', 'chart', 'CamMetrics', 'SaaS',
     ['Analítica en tiempo real para creadores de contenido.', 'Un worker 24/7 guarda cada evento sin duplicados y', 'lo convierte en ingresos, horarios y fans clave.'],
     ['Next.js', 'Node.js', 'PostgreSQL', 'Prisma'], True, '#bc8cff'),
    ('delcampo', 'receipt', 'Del Campo POS', 'cliente',
     ['Punto de venta para un restaurante: inventario,', 'cierres de caja, domicilios y tienda en línea.', '17 módulos · PWA instalable.'],
     ['Next.js', 'Drizzle', 'PostgreSQL', 'Better Auth'], True, '#f0883e'),
    ('trujillo', 'film', 'TRUJILLO Studio', 'editor',
     ['Editor de video con 300+ plantillas animadas y', 'exportación a MP4. Transcripción y procesamiento', 'de audio y video automatizados con Python.'],
     ['React', 'Remotion', 'Python'], True, '#ff7b72'),
    ('englishlab', 'chat', 'English Lab', 'PWA',
     ['App para aprender inglés con repetición espaciada', '(FSRS), dictado y práctica oral con reconocimiento', 'de voz. Funciona sin conexión.'],
     ['React 19', 'TypeScript', 'Dexie', 'PWA'], False, '#39c5cf'),
    ('energiaclara', 'bolt', 'Energía Clara', 'tesis',
     ['Indicadores del mercado eléctrico colombiano y un', 'chatbot con Gemini. Esquivé el bloqueo geográfico', 'de las APIs oficiales con Cloudflare Workers.'],
     ['React', 'Node.js', 'MongoDB', 'Workers'], False, '#e3b341'),
]


BTN_ICONS = {
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9s1.3-6.3 3.8-9z"/>',
    'in':    '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V16M8 7.8v.1M11.5 16v-5.5M11.5 13c0-1.6 1-2.6 2.4-2.6s2.1 1 2.1 2.6V16"/>',
    'mail':  '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5L12 13l8.5-6.5"/>',
}


def button(icon, label):
    W, H = 178, 44
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">
  <rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="10" fill="{BG}" stroke="{G[1]}" stroke-width="1.5"/>
  <g transform="translate(18 11)" fill="none" stroke="{G[3]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{BTN_ICONS[icon]}</g>
  <text x="54" y="27.5" font-family="{SANS}" font-size="15" font-weight="600" fill="{TEXT}">{escape(label)}</text>
</svg>'''


def divider():
    W, H = 1000, 24
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{G[3]}" stop-opacity="0"/><stop offset=".5" stop-color="{G[3]}"/><stop offset="1" stop-color="{G[3]}" stop-opacity="0"/></linearGradient></defs>
  <rect x="0" y="11" width="{W}" height="1" fill="{LINE}"/>
  <rect x="-300" y="10" width="300" height="3" rx="1.5" fill="url(#g)">
    <animate attributeName="x" values="-300;{W}" dur="3.5s" repeatCount="indefinite"/>
  </rect>
</svg>'''


if __name__ == '__main__':
    w('header.svg', header())
    w('divider.svg', divider())
    for k, ic, lb in [('portafolio','globe','Portafolio'),('linkedin','in','LinkedIn'),('correo','mail','Correo')]:
        w(f'btn-{k}.svg', button(ic, lb))
    print('ok:', sorted(p.name for p in OUT.iterdir()))
