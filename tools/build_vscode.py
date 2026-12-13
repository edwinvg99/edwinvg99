"""Visor de proyectos estilo VS Code para el README del perfil.

Genera:
  assets/vs/side-*.svg      filas del explorador (normal y activa)
  assets/vs/editor-*.svg    el editor con cada proyecto abierto (y la bienvenida)
  proyectos/<slug>.md       una página por proyecto con su fila activa
  y devuelve el bloque HTML del visor para el README.

GitHub no ejecuta JavaScript: cada fila del explorador es una imagen enlazada
que abre la página del proyecto, donde el editor ya lo muestra abierto.
"""
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
VS = ROOT / 'assets' / 'vs'
VS.mkdir(parents=True, exist_ok=True)
(ROOT / 'proyectos').mkdir(exist_ok=True)
LOGOS = json.loads((Path(__file__).parent / 'logos.json').read_text())

BG, PANEL, LINE = '#0d1117', '#161b22', '#30363d'
TEXT, MUTED, DIM = '#e6edf3', '#8b949e', '#484f58'
GREEN = '#39d353'
KW, KEY, STR, PUN, COM = '#ff7b72', '#79c0ff', '#7ee787', '#c9d1d9', '#8b949e'
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'SFMono-Regular',Menlo,monospace"
SANS = "'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Arial,sans-serif"
CW = 8.0          # ancho de un carácter monoespaciado a 14 px
SW, EW = 260, 740  # ancho de la barra lateral y del editor
REPO = 'https://github.com/edwinvg99/edwinvg99/blob/main/proyectos'
PORTAFOLIO = 'https://edwin-portafolio.up.railway.app/'

PROJECTS = [
    dict(slug='elearning', file='e-learning.ts', lang='ts', color='#1fb5b5', name='Plataformas de e-learning',
         tipo='Plataforma de cursos', hace=['Tres plataformas de cursos con pagos y aula virtual',
                                            '2.000+ usuarios y 3.000+ matrículas',
                                            'Migración masiva sin perder datos (Python)'],
         stack=['nextdotjs', 'typescript', 'postgresql', 'prisma', 'redis'], repo=None),
    dict(slug='cammetrics', file='cammetrics.ts', lang='ts', color='#3ddc3d', name='CamMetrics',
         tipo='SaaS de analítica', hace=['Analítica en tiempo real para creadores de contenido',
                                         'Worker 24/7 que guarda cada evento sin duplicados',
                                         'Convierte eventos en ingresos, horarios y fans clave'],
         stack=['nextdotjs', 'nodedotjs', 'postgresql', 'prisma'], repo=None),
    dict(slug='delcampo', file='del-campo-pos.ts', lang='ts', color='#f0c000', name='Del Campo POS',
         tipo='Punto de venta · cliente', hace=['Punto de venta para un restaurante',
                                                'Inventario, cierres de caja, domicilios y tienda en línea',
                                                '17 módulos · PWA instalable'],
         stack=['nextdotjs', 'drizzle', 'postgresql', 'betterauth', 'pwa'], repo=None),
    dict(slug='trujillo', file='trujillo-studio.tsx', lang='tsx', color='#e0954a', name='TRUJILLO Studio',
         tipo='Editor de video', hace=['Editor de video con 300+ plantillas animadas',
                                       'Exportación a MP4',
                                       'Transcripción y procesamiento de audio y video con Python'],
         stack=['react', 'python', 'Remotion'], repo=None),
    dict(slug='englishlab', file='english-lab.tsx', lang='tsx', color='#3fbf7f', name='English Lab',
         tipo='PWA para aprender inglés', hace=['Repetición espaciada con FSRS',
                                                'Dictado y práctica oral con reconocimiento de voz',
                                                'Funciona sin conexión'],
         stack=['react', 'typescript', 'pwa', 'Dexie'], repo='https://github.com/edwinvg99/english-lab'),
    dict(slug='energiaclara', file='energia-clara.js', lang='js', color='#00c08b', name='Energía Clara',
         tipo='Tesis de grado', hace=['Indicadores del mercado eléctrico colombiano',
                                      'Chatbot con Gemini',
                                      'Bloqueo geográfico resuelto con Cloudflare Workers'],
         stack=['react', 'nodedotjs', 'mongodb', 'cloudflareworkers', 'googlegemini'],
         repo='https://github.com/edwinvg99/energia-clara'),
]


def tint(hexc, t):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(round(c * t + k * (1 - t)) for c, k in zip((r, g, b), (13, 17, 23)))


def file_icon(lang, x, y):
    """Ícono de archivo como los de VS Code (x, y = esquina superior izquierda, 16 px)."""
    if lang == 'ts':
        return f'<rect x="{x}" y="{y}" width="16" height="16" rx="3" fill="#3178c6"/><text x="{x + 8}" y="{y + 12}" text-anchor="middle" font-family="{SANS}" font-size="8.5" font-weight="800" fill="#fff">TS</text>'
    if lang == 'js':
        return f'<rect x="{x}" y="{y}" width="16" height="16" rx="3" fill="#f7df1e"/><text x="{x + 8}" y="{y + 12}" text-anchor="middle" font-family="{SANS}" font-size="8.5" font-weight="800" fill="#1b1b1b">JS</text>'
    if lang == 'tsx':
        return f'<g transform="translate({x} {y}) scale(.667)"><path fill="#61dafb" d="{LOGOS["react"]["path"]}"/></g>'
    if lang == 'md':
        return f'<rect x="{x}" y="{y + 2}" width="16" height="12" rx="2" fill="none" stroke="#519aba" stroke-width="1.4"/><path d="M{x + 3} {y + 11}v-6l2.5 3 2.5-3v6M{x + 10.5} {y + 5}v6m-2-2l2 2 2-2" fill="none" stroke="#519aba" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
    return ''


# ---------------------------------------------------------------- barra lateral
def side_header():
    H = 92
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{SW}" height="{H}" viewBox="0 0 {SW} {H}" role="img" aria-label="Explorador de proyectos">
  <rect width="{SW}" height="{H}" fill="{BG}"/>
  <circle cx="18" cy="18" r="5.5" fill="#ff5f57"/><circle cx="36" cy="18" r="5.5" fill="#febc2e"/><circle cx="54" cy="18" r="5.5" fill="#28c840"/>
  <text x="16" y="56" font-family="{SANS}" font-size="11" font-weight="600" letter-spacing="1.2" fill="{MUTED}">EXPLORADOR</text>
  <path d="M16 74l4 4 4-4" fill="none" stroke="{TEXT}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="32" y="81" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing=".6" fill="{TEXT}">PROYECTOS</text>
</svg>'''


def side_row(label, lang, active=False, color=GREEN, indent=30):
    H = 30
    bg = f'<rect width="{SW}" height="{H}" fill="{tint(color, .22)}"/><rect width="2" height="{H}" fill="{color}"/>' if active else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{SW}" height="{H}" viewBox="0 0 {SW} {H}" role="img" aria-label="{escape(label)}">
  <rect width="{SW}" height="{H}" fill="{BG}"/>{bg}
  {file_icon(lang, indent, 7)}
  <text x="{indent + 24}" y="19.5" font-family="{SANS}" font-size="13.5" fill="{TEXT if active else '#c9d1d9'}">{escape(label)}</text>
</svg>'''


def side_footer():
    H = 96
    rows = ''.join(f'<path d="M16 {y - 4}l4 4-4 4" transform="translate(0 0)" fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<text x="30" y="{y + 4}" font-family="{SANS}" font-size="11" font-weight="600" letter-spacing="1" fill="{MUTED}">{t}</text>'
                   for y, t in [(52, 'ESQUEMA'), (78, 'LÍNEA DE TIEMPO')])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{SW}" height="{H}" viewBox="0 0 {SW} {H}">
  <rect width="{SW}" height="{H}" fill="{BG}"/>
  <text x="30" y="20" font-family="{SANS}" font-size="11.5" fill="{DIM}">Haz clic en un archivo ↑</text>
  <line x1="0" y1="34" x2="{SW}" y2="34" stroke="{LINE}"/>
  {rows}
</svg>'''


# ---------------------------------------------------------------- editor
def logos_inline(stack, x, y):
    """Logos de tecnologías en una fila; las que no tienen logo van como texto."""
    out = []
    for s in stack:
        if s in LOGOS:
            c = LOGOS[s]['hex'] or TEXT
            r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
            if (0.299 * r + 0.587 * g + 0.114 * b) < 70:  # logos oscuros se pierden en el fondo
                c = TEXT
            out.append(f'<rect x="{x}" y="{y - 21}" width="30" height="30" rx="7" fill="{PANEL}" stroke="{LINE}"/>'
                       f'<g transform="translate({x + 5} {y - 16}) scale(.833)"><path fill="{c}" d="{LOGOS[s]["path"]}"/></g>')
            x += 38
        else:
            w = len(s) * CW + 16
            out.append(f'<rect x="{x}" y="{y - 21}" width="{w}" height="30" rx="7" fill="{PANEL}" stroke="{LINE}"/>'
                       f'<text x="{x + w / 2}" y="{y}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{TEXT}">{escape(s)}</text>')
            x += w + 8
    return ''.join(out), x


def editor(tab, lang, color, lines, status_lang):
    """lines: lista de listas de segmentos (texto, color) o ('LOGOS', stack)."""
    top, lh, gut = 70, 28, 56
    H = top + len(lines) * lh + 46
    H = max(H, 470)
    body = []
    for i, segs in enumerate(lines):
        y = top + 20 + i * lh
        x = gut + 10
        parts, spans = [], []
        def flush():
            if spans:
                parts.append(f'<text x="{x0:.1f}" y="{y}" font-family="{MONO}" font-size="14" xml:space="preserve">{"".join(spans)}</text>')
                spans.clear()
        x0 = x
        for seg in segs:
            if seg[0] == 'LOGOS':
                flush()
                svg, x = logos_inline(seg[1], x + 4, y)
                parts.append(svg)
                x += 4; x0 = x
            else:
                t, c = seg
                spans.append(f'<tspan fill="{c}">{escape(t)}</tspan>')
                x += len(t) * CW
        flush()
        d = 0.25 + i * 0.07
        body.append(f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{d:.2f}s" dur=".25s" fill="freeze"/>'
                    f'<text x="{gut - 14}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{DIM}">{i + 1}</text>{"".join(parts)}</g>')
    end = 0.25 + len(lines) * 0.07
    cy = top + 20 + (len(lines) - 1) * lh
    tw = len(tab) * 7.6 + 70
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{EW}" height="{H}" viewBox="0 0 {EW} {H}" role="img" aria-label="{escape(tab)}">
  <rect width="{EW}" height="{H}" fill="{BG}"/>
  <rect width="{EW}" height="38" fill="#010409"/>
  <rect x="0" y="0" width="{tw}" height="38" fill="{BG}"/><rect x="0" y="0" width="{tw}" height="2" fill="{color}"/>
  {file_icon(lang, 14, 11)}
  <text x="38" y="24" font-family="{SANS}" font-size="13" fill="{TEXT}">{escape(tab)}</text>
  <text x="{tw - 18}" y="24" font-family="{SANS}" font-size="13" fill="{MUTED}">×</text>
  <text x="16" y="58" font-family="{SANS}" font-size="12" fill="{MUTED}">proyectos  ›  {escape(tab)}</text>
  {''.join(body)}
  <rect x="{gut + 10}" y="{cy + 8}" width="8" height="2.5" fill="{TEXT}" opacity="0">
    <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.01;.5;.51" dur="1s" begin="{end:.2f}s" repeatCount="indefinite"/>
  </rect>
  <rect x="0" y="{H - 26}" width="{EW}" height="26" fill="#1a7f37"/>
  <text x="14" y="{H - 8.5}" font-family="{SANS}" font-size="12" fill="#fff">⎇ main</text>
  <text x="84" y="{H - 8.5}" font-family="{SANS}" font-size="12" fill="#fff">✓ 0 problemas</text>
  <text x="{EW - 14}" y="{H - 8.5}" text-anchor="end" font-family="{SANS}" font-size="12" fill="#fff">UTF-8    {escape(status_lang)}</text>
</svg>'''


def project_lines(p):
    S = lambda t: (f'"{t}"', STR)
    L = [[(f'// {p["file"]}', COM)],
         [('export const ', KW), ('proyecto', KEY), (' = {', PUN)],
         [('  nombre', KEY), (': ', PUN), S(p['name']), (',', PUN)],
         [('  tipo', KEY), (': ', PUN), S(p['tipo']), (',', PUN)],
         [('  hace', KEY), (': [', PUN)]]
    L += [[('    ', PUN), S(h), (',', PUN)] for h in p['hace']]
    L += [[('  ],', PUN)],
          [('  stack', KEY), (': [ ', PUN), ('LOGOS', p['stack']), (' ],', PUN)]]
    if p['repo']:
        L.append([('  codigo', KEY), (': ', PUN), S(p['repo'].replace('https://', '')), (',', PUN)])
    else:
        L.append([('  codigo', KEY), (': ', PUN), S('privado · capturas en el portafolio'), (',', PUN)])
    L.append([('};', PUN)])
    return L


def welcome_lines():
    H1, P = '#e6edf3', '#c9d1d9'
    return [[('# Edwin Velásquez', H1)],
            [('', P)],
            [('Ingeniero de Software · Full Stack · Medellín, Colombia', P)],
            [('', P)],
            [('## Proyectos', H1)],
            [('', P)],
            [('Seis proyectos reales, de plataformas con miles de usuarios', P)],
            [('a herramientas propias. Ábrelos desde el explorador ', P), ('←', GREEN)],
            [('', P)],
            [('- ', MUTED), ('Públicos:', KEY), (' English Lab y Energía Clara', P)],
            [('- ', MUTED), ('Privados:', KEY), (' capturas en el portafolio', P)]]


LANG_NAME = {'ts': 'TypeScript', 'tsx': 'TypeScript JSX', 'js': 'JavaScript', 'md': 'Markdown'}


def viewer(active=None, prefix='assets/vs/'):
    """Tabla HTML del visor. active = slug abierto, o None para la bienvenida."""
    rows = []
    for p in PROJECTS:
        st = 'on' if p['slug'] == active else 'off'
        rows.append(f'<a href="{REPO}/{p["slug"]}.md"><img src="{prefix}side-{p["slug"]}-{st}.svg" width="100%" alt="{escape(p["file"])}"></a>')
    st = 'on' if active is None else 'off'
    rows.append(f'<a href="https://github.com/edwinvg99"><img src="{prefix}side-readme-{st}.svg" width="100%" alt="README.md"></a>')
    ed = f'editor-{active or "readme"}.svg'
    side = '\n'.join([f'<img src="{prefix}side-header.svg" width="100%" alt="Explorador">'] + rows + [f'<img src="{prefix}side-footer.svg" width="100%" alt="">'])
    return f'''<table>
  <tr>
    <td width="26%" valign="top">
{side}
    </td>
    <td width="74%" valign="top"><img src="{prefix}{ed}" width="100%" alt="Editor"></td>
  </tr>
</table>'''


def build():
    w = lambda n, s: (VS / n).write_text(s.strip() + '\n', encoding='utf-8')
    w('side-header.svg', side_header())
    w('side-footer.svg', side_footer())
    for p in PROJECTS:
        w(f'side-{p["slug"]}-off.svg', side_row(p['file'], p['lang']))
        w(f'side-{p["slug"]}-on.svg', side_row(p['file'], p['lang'], True, p['color']))
        w(f'editor-{p["slug"]}.svg', editor(p['file'], p['lang'], p['color'], project_lines(p), LANG_NAME[p['lang']]))
    w('side-readme-off.svg', side_row('README.md', 'md', indent=16))
    w('side-readme-on.svg', side_row('README.md', 'md', True, GREEN, indent=16))
    w('editor-readme.svg', editor('README.md', 'md', GREEN, welcome_lines(), 'Markdown'))

    for p in PROJECTS:
        links = []
        if p['repo']:
            links.append(f'<a href="{p["repo"]}">Ver el código</a>')
        links.append(f'<a href="{PORTAFOLIO}">Ver capturas en el portafolio</a>')
        links.append('<a href="https://github.com/edwinvg99">← Volver al perfil</a>')
        page = f'''<!-- Generado por tools/build_vscode.py -->
### {p["name"]}

{viewer(p["slug"], "../assets/vs/")}

<p>{" · ".join(links)}</p>
'''
        (ROOT / 'proyectos' / f'{p["slug"]}.md').write_text(page, encoding='utf-8')
    return viewer(None)


if __name__ == '__main__':
    html = build()
    (ROOT / 'tools' / 'viewer-snippet.html').write_text(html, encoding='utf-8')
    print(html)
