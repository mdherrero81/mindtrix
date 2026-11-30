from pathlib import Path
from html import escape

DIST = Path(__file__).resolve().parent / "dist"
RUBROS = [
    ("robotica", "Robótica", "Mecanismos e inventos para construir en casa.", "✳", True),
    ("jardineria", "Jardinería", "Cultivo, plantas y cuidado del jardín.", "❋", False),
    ("mecanica", "Mecánica", "Guías sobre herramientas y mantenimiento.", "⚙", False),
    ("carpinteria", "Carpintería", "Proyectos y técnicas para trabajar la madera.", "▨", False),
    ("prompts-ia", "Prompts de IA", "Ideas y ejemplos para trabajar con inteligencia artificial.", "⌘", False),
    ("ciencia", "Ciencia", "Experimentos para explorar cómo funcionan las cosas.", "◉", True),
    ("arte", "Arte", "Manualidades y proyectos para experimentar con color.", "✦", True),
]


def enlace(slug, nombre, actual=None):
    selected = ' aria-current="page"' if slug == actual else ''
    return f'<a href="/{slug}/"{selected}>{nombre}</a>'


def pagina(titulo, descripcion, contenido, actual=None, script=False):
    menu = "".join(enlace(slug, nombre, actual) for slug, nombre, *_ in RUBROS)
    es_portada = actual is None
    clase_portada = " mx-home" if es_portada else ""
    navegacion = ('<nav class="mx-home-nav" aria-label="Navegación principal">'
                  '<a href="#guias">Guías</a><a href="#rubros">Rubros</a>'
                  '<a href="#packs">Packs</a><a href="#compra">Cómo comprar</a></nav>') if es_portada else ''
    enlace_coleccion = '' if es_portada else '<a class="mx-collection" href="/taller-curioso/">Taller Curioso</a>'
    menu_rubros = '' if es_portada else f'<nav class="mx-nav mx-wrap" aria-label="Rubros"><a href="/" >Inicio</a>{menu}</nav>'
    javascript = '<script defer src="/catalogo.js"></script>' if script else ''
    return f"""<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(descripcion, quote=True)}">
<title>{titulo}</title>
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/mindtrix.css">
{javascript}
</head>
<body class="mindtrix{clase_portada}">
<header class="mx-header"><div class="mx-wrap mx-top">
<a class="mx-brand" href="/" aria-label="Mindtrix, inicio"><span aria-hidden="true">✳</span>mindtrix</a>
{navegacion}{enlace_coleccion}
</div>
{menu_rubros}
</header>
<main>{contenido}</main>
<footer class="mx-footer"><div class="mx-wrap"><a class="mx-brand" href="/"><span aria-hidden="true">✳</span>mindtrix</a><a href="/#rubros">Explorar rubros</a></div></footer>
</body>
</html>
"""


def tarjeta(rubro):
    slug, nombre, descripcion, icono, disponible = rubro
    estado = "1 guía disponible" if disponible else "Próximamente"
    return f"""<a class="mx-category {slug}" href="/{slug}/">
<span class="mx-icon" aria-hidden="true">{icono}</span>
<h3>{nombre}</h3><p>{descripcion}</p><span class="mx-status">{estado}</span>
</a>"""


portada = f"""
<section class="mx-home-hero" aria-labelledby="mx-home-titulo">
  <div class="mx-wrap mx-home-hero-grid">
    <div class="mx-home-intro">
      <h1 id="mx-home-titulo">Aprendé algo distinto.<br><em>Hacé algo nuevo.</em></h1>
      <p>Inventos, experimentos y manualidades para hacer en casa. Elegí una guía en PDF, juntá los materiales y creá paso a paso.</p>
      <div class="mx-actions">
        <a class="mx-button" href="#guias">Ver guías disponibles</a>
        <a class="mx-text-link" href="#rubros">Explorar rubros</a>
      </div>
    </div>
    <a class="mx-home-showcase" href="/taller-curioso/" aria-label="Explorá Taller Curioso">
      <div class="mx-home-books">
        <img src="/robotica.jpg" alt="" width="711" height="920" fetchpriority="high">
        <img src="/ciencia.jpg" alt="" width="650" height="920">
      </div>
      <span>Taller Curioso</span>
    </a>
  </div>
</section>
<section class="mx-wrap mx-rubros mx-home-guides" id="guias" aria-labelledby="mx-guias-titulo">
  <div class="mx-section-heading">
    <div><h2 id="mx-guias-titulo">Guías para empezar</h2>
    <p>Proyectos con lista de materiales e instrucciones paso a paso.</p></div>
    <a class="mx-text-link" href="/taller-curioso/#catalogo">Ver colección completa</a>
  </div>
  <div class="mx-guide-grid">
    <article class="mx-guide">
      <div class="mx-guide-art mx-guide-art-robotica"><img src="/robotica.jpg" alt="Portada de Robótica Casera" width="711" height="920" loading="lazy"></div>
      <div class="mx-guide-body">
        <p class="mx-guide-meta">PDF · 11 páginas · 4 proyectos</p>
        <h3>Robótica Casera</h3>
        <p>Construí una mano robótica, un puente levadizo hidráulico y otros mecanismos con cartón, palitos y componentes simples.</p>
        <div class="mx-guide-footer"><strong>$900 <small>ARS</small></strong><a class="mx-collection" href="/robotica/?guia=robotica">Ver guía de robótica</a></div>
      </div>
    </article>
    <article class="mx-guide">
      <div class="mx-guide-art mx-guide-art-ciencia"><img src="/ciencia.jpg" alt="Portada de Ciencia y arte en casa" width="650" height="920" loading="lazy"></div>
      <div class="mx-guide-body">
        <p class="mx-guide-meta">PDF · 9 páginas · 6 actividades</p>
        <h3>Ciencia y arte en casa</h3>
        <p>Hacé un arcoíris caminante, una lámpara de lava casera y una pintura con sal usando materiales cotidianos.</p>
        <div class="mx-guide-footer"><strong>$900 <small>ARS</small></strong><a class="mx-collection" href="/ciencia/?guia=ciencia">Ver guía de ciencia y arte</a></div>
      </div>
    </article>
  </div>
</section>
<section class="mx-home-topics" id="rubros" aria-labelledby="mx-rubros-titulo">
  <div class="mx-wrap mx-rubros">
    <h2 id="mx-rubros-titulo">Explorá por rubro</h2>
    <div class="mx-list">{''.join(map(tarjeta, RUBROS))}</div>
  </div>
</section>
<section class="mx-wrap mx-rubros" id="packs" aria-labelledby="titulo-packs">
  <div class="mx-section-heading">
    <div><h2 id="titulo-packs">Packs educativos</h2>
    <p>Próximamente · $4.500 ARS por pack</p></div>
  </div>
  <ul class="mx-pack-list">
    <li><h3>Guía de Robótica</h3><p>Más de 190 proyectos prácticos.</p></li>
    <li><h3>Kit de Estimulación Inteligente</h3><p>Más de 500 actividades y manualidades.</p></li>
    <li><h3>Experimentos Científicos para Niños</h3><p>Más de 100 experimentos para explorar ciencia en casa.</p></li>
    <li><h3>Gimnasia Cerebral e Inteligencia Emocional</h3><p>Ejercicios de atención y concentración.</p></li>
    <li><h3>Curso Completo de Inglés para Niños</h3><p>Vocabulario, juegos y fichas ilustradas.</p></li>
    <li><h3>Mega Pack de Plantillas Imprimibles</h3><p>Figuras de papel 3D, recortables y tableros para registrar logros.</p></li>
  </ul>
</section>
<section class="mx-home-help" id="compra" aria-labelledby="mx-compra-titulo">
  <div class="mx-wrap mx-rubros mx-help-grid">
    <div><h2 id="mx-compra-titulo">Cómo comprar</h2>
    <p>Pagá con Mercado Pago y descargá la guía desde Mindtrix.</p>
    <a class="mx-text-link" href="/mi-compra/">Recuperar una compra</a></div>
    <div class="mx-help-details">
      <details open><summary>¿Dónde encuentro mi PDF?</summary><p>Al volver de Mercado Pago, verificá el pedido en Mindtrix. Cuando se confirme el pago, vas a ver el enlace de descarga en el carrito. Tenés 48 horas desde esa confirmación para descargarlo.</p></details>
      <details><summary>¿Necesito una cuenta para comprar?</summary><p>Podés comprar como invitado. Guardá el enlace privado de tu pedido para volver a consultarlo desde otro dispositivo.</p></details>
      <details><summary>¿Qué recibo y qué materiales necesito?</summary><p>Recibís una guía digital que podés leer o imprimir. Antes de empezar, revisá la lista de materiales y los pasos que requieren acompañamiento de un adulto.</p></details>
    </div>
  </div>
</section>
"""


FICHA = """<dialog id="ficha" aria-labelledby="titulo-ficha"><div class="dialog-inner">
<form method="dialog"><button class="close" aria-label="Cerrar ficha">×</button></form>
<img id="portada" alt="">
<div><p class="eyebrow" id="detalle"></p><h2 id="titulo-ficha"></h2><p id="descripcion"></p>
<h3>Actividades incluidas</h3><ul id="actividades"></ul>
<p id="estado"></p><a hidden class="button" id="pagar">Comprar PDF</a></div>
</div></dialog>"""


def contenido_rubro(rubro):
    slug, nombre, descripcion, icono, disponible = rubro
    if slug == "jardineria":
        catalogo = """<div class="mx-section-heading">
<div><h2>Jardinería en casa</h2>
<p>Próximamente · Guías y fichas para armar tu primera huerta en macetas.</p></div>
</div>
<div class="mx-list">
<article class="mx-category jardineria">
<h3>Huerta en macetas</h3>
<p>Elegí un lugar, prepará una jardinera con drenaje y sembrá rúcula, lechuga o rabanito.</p>
<span class="mx-status">PDF · 7 páginas</span>
</article>
<article class="mx-category jardineria">
<h3>Riego y cuidados</h3>
<p>Revisá la humedad, adaptá el riego al clima y registrá los cambios en tus plantas.</p>
<span class="mx-status">PDF · 6 páginas</span>
</article>
<article class="mx-category jardineria">
<h3>Pack Mi primera huerta</h3>
<p>Dos guías y cuatro fichas imprimibles de siembra, riego, crecimiento y cosecha.</p>
<span class="mx-status">PDF · 19 páginas</span>
</article>
</div>
<p class="mx-collection-link">Mientras tanto, explorá <a href="/#guias">las guías disponibles</a>.</p>"""
    elif disponible:
        catalogo = f"""<h2>Guías de {nombre}</h2>
<div class="cards" id="productos" data-tema="{slug}" aria-live="polite"></div>
<noscript>Activá JavaScript para ver las guías.</noscript>
<p class="mx-collection-link">También podés ver <a href="/taller-curioso/">la colección completa de Taller Curioso</a>.</p>
{FICHA}"""
    else:
        catalogo = """<div class="mx-empty"><h2>Todavía no hay guías en este rubro</h2>
<p>Podés consultar las guías de los demás rubros en el catálogo.</p>
<a class="mx-button" href="/#rubros">Explorar otros rubros</a></div>"""
    return f"""<section class="mx-subhero"><div class="mx-wrap">
<a class="mx-back" href="/#rubros">Todos los rubros</a>
<div class="mx-subtitle"><span aria-hidden="true">{icono}</span><h1>{nombre}</h1></div>
<p class="mx-intro">{descripcion}</p></div></section>
<section class="mx-wrap mx-rubros">{catalogo}</section>"""


(DIST / "index.html").write_text(
    pagina("Mindtrix · Guías en PDF para hacer en casa", "Guías en PDF de robótica, ciencia y arte para hacer en casa. Explorá proyectos, materiales y actividades.", portada),
    encoding="utf-8",
)
for rubro in RUBROS:
    slug, nombre, descripcion, _, disponible = rubro
    directorio = DIST / slug
    directorio.mkdir(exist_ok=True)
    (directorio / "index.html").write_text(
        pagina(f"{nombre} · Mindtrix", descripcion, contenido_rubro(rubro), slug, disponible),
        encoding="utf-8",
    )
