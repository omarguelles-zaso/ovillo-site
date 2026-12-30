#!/usr/bin/env python3
"""Builds the Spanish pages (under /es/) of the Ovillo website. Run after build.py:
   python3 build_es.py /path/to/ovillo-site
It borrows the page frame and the drawings from build.py and gives them Spanish words."""
import sys, pathlib
HERE = pathlib.Path(__file__).parent
_src = (HERE / "build.py").read_text()
exec(_src.split("urls = []")[0])          # page(), the drawings, fig(), shot(), crumbs()…
HERE = pathlib.Path(__file__).parent

LANG = "es"
NAV = [("/es/funciones", "Funciones"), ("/es/usos", "Usos"), ("/es/aprender", "Aprender"), ("/es/soporte", "Soporte")]
FOOT = [("/es/acerca", "Acerca de"), ("/es/funciones", "Funciones"), ("/es/usos", "Usos"), ("/es/aprender", "Aprender"), ("/es/soporte", "Soporte"), ("/es/privacidad", "Privacidad")]
T = {"skip": "Ir al contenido", "made": "lo hace una sola persona.", "other": "English", "other_lang": "en"}
L.update({"aria": "Ilustración de dos Story Streams, el cristianismo y Roma, en una misma escala de tiempo del año 300 al 480: los papas y los emperadores como líneas de sucesión, los escritores como barras, y tres concilios como eventos clave que cruzan ambos",
          "Christianity": "Cristianismo", "Rome": "Roma", "Popes": "Papas", "Emperors": "Emperadores",
          "Nicaea": "Nicea", "Constantinople": "Constantinopla", "Chalcedon": "Calcedonia", "Athanasius": "Atanasio",
          "Ambrose": "Ambrosio", "Jerome": "Jerónimo", "Augustine": "Agustín", "Constantine I": "Constantino I",
          "Theodosius I": "Teodosio I", "Theodosius II": "Teodosio II"})

SHOT_CHART = shot("chart-exploration.jpg", "El gráfico de Ovillo: el ejemplo de la Era de los Descubrimientos, con los reyes de Portugal, los monarcas de España y los exploradores arriba, y viajes y tratados como barras entre 1385 y 1598",
                  "La Era de los Descubrimientos, uno de los ejemplos que vienen con Ovillo (la app está en inglés por ahora)", 1280, 800)
SHOT_STUDY = shot("study-stage.jpg", "Un estudio de la controversia arriana, etapa 1 de 4, 318 a 325: Arrio y Eusebio de Nicomedia en el origen, Alejandro de Alejandría en la respuesta, y el Concilio de Nicea y Constantino I en la resolución",
                  "Un estudio, paso a paso: la controversia arriana, de una línea de tiempo de la historia del cristianismo", 1600, 567)
SHOT_PRINT = shot("print-window.jpg", "La ventana de impresión: hojas, planos o un rollo de plóter, escala real de un siglo por tres pulgadas, y la vista previa del mural",
                  "La ventana de impresión, con un mural a escala real", 1192, 764)
SHOT_LEARN = shot("learn-tours.jpg", "La ventana Learn Ovillo: recorridos para una primera línea de tiempo, lugares e imágenes, carriles y tipos, un estudio, el mapa y un mural",
                  "Learn Ovillo: recorridos cortos en una línea de tiempo de práctica", 676, 660)

COMING = '<span class="status">Muy pronto en la Mac App Store · iPad más adelante</span>'
EN_NOTE = '<p class="note">La app está en inglés por ahora: sus menús y su guía. La lectura en voz alta sí lee en español, y tus líneas de tiempo pueden estar en el idioma que quieras.</p>'

SOFTWARE = dict(SOFTWARE, description="Una app de líneas de tiempo para la historia, una vida, una familia o una empresa. Lee muchas historias lado a lado en una sola escala de tiempo, estudia cualquier evento a fondo y velo en el mapa. Las líneas de tiempo son archivos en tu propia Mac.",
                url=SITE + "/es/", inLanguage="en")

def article_ld(path, title, desc):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": "es",
            "datePublished": TODAY, "dateModified": TODAY, "mainEntityOfPage": SITE + path,
            "author": {"@type": "Person", "name": "Omar Arguelles"}, "publisher": {"@type": "Organization", "name": APP}}

urls = []

# ───────────── Inicio ─────────────
home = f"""
<section class="hero"><div class="wrap">
  <div>
    <p class="eyebrow">Una app de líneas de tiempo para Mac</p>
    <h1>Mira la historia lado a lado, en el mapa y a fondo.</h1>
    <p class="lede">{APP} dibuja personas, eventos, lugares y libros en una sola escala de tiempo, para que veas lo que pasaba en todas partes a la vez. Cada línea de tiempo es un archivo en tu propia Mac.</p>
    <div class="cta"><a class="btn" href="/es/funciones">Ver lo que hace</a>{COMING}</div>
  </div>
  {SHOT_CHART}
</div></section>

<section class="band"><div class="wrap">
  <h2 style="margin-top:0">Tres maneras de leer una línea de tiempo</h2>
  <div class="cards">
    <a class="card" href="/es/funciones#story-streams"><h3>Lado a lado</h3><p>Los Story Streams ponen pueblos, lugares e instituciones en una sola escala de tiempo. Recorre el gráfico de arriba abajo y verás qué pasaba al mismo tiempo.</p></a>
    <a class="card" href="/es/funciones#studies"><h3>A fondo</h3><p>Haz un estudio de cualquier evento: quién y qué había a su alrededor, por etapas, como un mapa de sus vínculos y paso a paso.</p></a>
    <a class="card" href="/es/funciones#maps"><h3>En el mapa</h3><p>Mira dónde ocurrieron las cosas en los años que tienes en pantalla, y pulsa Play para ver moverse la historia.</p></a>
  </div>
</div></section>

<section><div class="wrap">
  <h2>Hecho para</h2>
  <div class="cards">
    <a class="card" href="/es/usos/historia-de-la-iglesia"><h3>Historia de la Iglesia</h3><p>Papas, emperadores, concilios y Padres de la Iglesia en una sola escala de tiempo.</p></a>
    <a class="card" href="/es/usos/historia-universal"><h3>Historia universal</h3><p>Reinos e imperios lado a lado, de la Era de los Descubrimientos a hoy.</p></a>
    <a class="card" href="/es/usos/ensenanza"><h3>Enseñar y estudiar</h3><p>Cuenta un periodo como presentación, imprímelo como mural y escúchalo en voz alta.</p></a>
  </div>
  <p style="margin-top:20px"><strong>La historia familiar llega después del lanzamiento:</strong> las personas y generaciones de tu familia junto a la historia que vivieron. <a href="/es/usos/historia-familiar">Lo que viene</a></p>
</div></section>

<section class="band"><div class="wrap read">
  <h2 style="margin-top:0">Tus líneas de tiempo son tuyas</h2>
  <p>No hay cuentas ni ningún servidor nuestro. Cada línea de tiempo es un archivo <code>.tmln</code> en tu Mac, que puedes respaldar, copiar y enviar como cualquier documento. La <a href="/es/privacidad">política de privacidad</a> enumera cada caso en que {APP} se conecta a internet y qué envía.</p>
</div></section>

<section><div class="wrap read">
  <h2>Fácil para empezar</h2>
  <p>{APP} trae ejemplos terminados para explorar, y recorridos cortos que lo enseñan en una línea de tiempo de práctica. ¿Nuevo en este tipo de líneas de tiempo? Lee <a href="/es/aprender/cuadro-sincronologico">qué es un cuadro sincronológico</a>: la idea del siglo XIX detrás del gráfico de {APP}.</p>
  {EN_NOTE}
</div></section>
"""
urls.append(page("/es", f"{APP} · App de líneas de tiempo para Mac: la historia lado a lado, en el mapa y a fondo",
                 f"{APP} es una app de líneas de tiempo para Mac. Lee muchas historias lado a lado en una sola escala de tiempo, haz un estudio de cualquier evento, velo en el mapa e imprímelo como mural. Tus líneas de tiempo son archivos en tu propia Mac.",
                 home, ld=[SOFTWARE]))

# ───────────── Funciones ─────────────
def feature(fid, title, text, picture):
    wide = " wide" if fid in ("story-streams", "studies") else ""
    return f'<div class="feature{wide}" id="{fid}"><div><h2>{title}</h2>{text}</div>{picture}</div>'

feat = f"""
<section class="page"><div class="wrap">
  <h1>Funciones</h1>
  <p class="lede">Lo que hace {APP}, una parte a la vez. Algunos nombres van en inglés, tal como aparecen en la app.</p>
  <p class="toc scroll"><a href="#story-streams">Story Streams</a><a href="#lanes">Carriles</a><a href="#studies">Estudios</a><a href="#maps">Mapa</a><a href="#organize">Tipos y niveles</a><a href="#key-events">Eventos clave</a><a href="#slideshow">Presentación</a><a href="#books">Libros y fuentes</a><a href="#print">Murales</a><a href="#files">Archivos</a><a href="#start">Para empezar</a></p>
""" + "".join([
feature("story-streams", "Lado a lado: Story Streams",
  "<p>Un <strong>Story Stream</strong> (una corriente de historia) es un pueblo, un lugar o una institución con su propia historia, como el cristianismo, Roma o España. Cada uno se dibuja como una franja en la misma escala de tiempo, así que al recorrer el gráfico ves lo que pasaba al mismo tiempo.</p><p>Cada corriente aparece solo mientras dura su historia. Ábrela para ver todas sus filas, o muestra solo lo más importante. La idea es antigua y probada: <a href=\"/es/aprender/cuadro-sincronologico\">lee la historia</a>.</p>",
  fig(streams_svg(), "Ilustración: el cristianismo y Roma, del 300 al 480, con tres concilios como eventos clave", wide=True)),
feature("lanes", "Carriles para los cargos",
  "<p>Un carril (<strong>lane</strong>) es una fila fija arriba del gráfico. Un carril de <em>sucesión</em> guarda un cargo, como papas, emperadores, reyes o directores generales, como una franja delgada donde cada titular es una pieza. Los huecos muestran cuándo el cargo estuvo vacante, y los titulares simultáneos comparten la franja.</p><p>Otros carriles guardan obras de arte con sus imágenes, o las entradas que tú elijas.</p>",
  fig(lanes_svg(), "Ilustración")),
feature("studies", "A fondo: los estudios",
  "<p>Un estudio (<strong>study</strong>) mira de cerca una entrada y todo lo que la rodea: quién y qué, cómo y cuándo. Míralo como un mapa de sus vínculos, como una línea de tiempo, o por <strong>etapas</strong>, el curso del tema en columnas, que {APP} propone a partir de tus fechas.</p><p>Síguelo como un <strong>río</strong> dibujado en sus fechas reales o como un <strong>camino</strong>, una estación por entrada. Después recórrelo <strong>paso a paso</strong> y termina con cómo acabó todo.</p>".replace("{APP}", APP),
  SHOT_STUDY),
feature("maps", "En el mapa",
  "<p>El mapa sigue al gráfico: muestra dónde ocurrieron las cosas en los años que tienes en pantalla, como manchas de calor o como puntos, con las fronteras de la época. Pulsa <strong>▶ Play</strong> y el gráfico avanza en el tiempo mientras el mapa lo sigue.</p><p>Reproduce un viaje lugar por lugar. Dibuja las calles de hoy bajo los lugares, agrega tu propia clave de Esri para ver imágenes satelitales, o guarda una zona para cuando no tengas conexión.</p>",
  fig(map_svg(), "Ilustración")),
feature("organize", "Tipos, etiquetas y niveles",
  "<p>Cada entrada es un <strong>tipo</strong> de cosa, como una persona, un viaje o una obra de arte, con su propio dibujo. Los <strong>conjuntos</strong> mantienen juntas las entradas, como los papas o los exploradores. Las <strong>etiquetas</strong> agregan función, región y tradición, y una de ellas puede elegir los colores.</p><p>Un <strong>nivel</strong>, de la A a la E, dice cuánto importa una entrada, para mostrar solo las más importantes cuando miras siglos enteros.</p>",
  '<div class="note">Colecciones de tipos ya hechas, para historia, el mundo moderno, familia y vida, o religión, dan un buen comienzo a una línea de tiempo nueva.</div>'),
feature("key-events", "Eventos clave y periodos",
  "<p>Un <strong>evento clave</strong>, como un concilio o un tratado, se dibuja como una línea que cruza todo el gráfico, para que veas todo lo que atravesó. Los <strong>periodos</strong> con nombre, como la época patrística, se sombrean detrás de todo.</p>",
  '<div class="note">Vincula dos entradas con un papel, como maestro y alumno o mecenas y obra, y los vínculos se dibujan en el gráfico con el color de su papel.</div>'),
feature("slideshow", "Una presentación desde el gráfico",
  "<p><strong>▶ Slideshow</strong> cuenta la línea de tiempo en orden, una diapositiva por entrada, con su imagen, sus fechas, su historia y aquello con lo que está vinculada. Elige los niveles, los años y las secciones, por siglo, por periodo o por Story Stream. Una diapositiva se puede leer en voz alta.</p>",
  '<div class="note">Hecha para una clase, una charla o una noche en familia: la historia de un periodo, contada desde tu propia línea de tiempo.</div>'),
feature("books", "Libros, fuentes y lectura en voz alta",
  "<p>Guarda las referencias de cada entrada, escritas o pegadas desde Zotero y catálogos de bibliotecas, y sus medios: imágenes, libros, PDF, audio y videos, cada uno con su crédito. Lee libros EPUB y PDF junto a las entradas a las que pertenecen.</p><p>Escucha en voz alta las notas, los libros y los PDF, una oración a la vez, con las voces de tu propia Mac. Las voces naturales opcionales leen en inglés y en español.</p>",
  '<div class="note">Tu lugar se guarda: deja de leer y retoma más tarde.</div>'),
feature("print", "Murales y PDF",
  "<p>Imprime una línea de tiempo como <strong>mural</strong> a escala real, por ejemplo un siglo por tres pulgadas, en hojas para unir, en planos o en un rollo de plóter. O ajústala a una página, imprime solo una parte, o guárdala como PDF.</p>",
  SHOT_PRINT),
feature("files", "Archivos, versiones y compartir",
  "<p>Cada línea de tiempo es un archivo <code>.tmln</code> que es tuyo. Se guarda mientras trabajas. Guarda una versión antes de un cambio grande y vuelve a ella cuando quieras. Tenla en iCloud Drive para abrirla en otra Mac.</p><p><strong>Share a Copy</strong> envía una línea de tiempo completa en un solo archivo, y <strong>Share Entries</strong> envía solo algunas entradas a otra persona que use Ovillo. Tú eliges qué dejar fuera. También exporta e importa CSV.</p>",
  '<div class="note">Sin cuenta, sin suscripción para mantener vivos tus datos, sin servidor nuestro. <a href="/es/privacidad">Política de privacidad</a></div>'),
feature("start", "Fácil para empezar",
  f"<p>La pantalla de inicio trae ejemplos terminados para explorar, como la Era de los Descubrimientos: ábrelo y obtienes una copia tuya para cambiar. Recorridos cortos enseñan {APP} en una línea de tiempo de práctica, y plantillas, como gobernantes, una vida o una empresa, comienzan una nueva.</p>{EN_NOTE}",
  SHOT_LEARN),
]) + "</div></section>"
urls.append(page("/es/funciones", f"Funciones · {APP}: Story Streams, estudios, mapas y murales",
                 f"Las funciones de {APP}: Story Streams en una sola escala de tiempo, carriles de sucesión, estudios por etapas, mapas que avanzan en el tiempo, presentaciones, murales, libros y fuentes, y líneas de tiempo guardadas como archivos.",
                 feat, current="/es/funciones"))

# ───────────── Usos ─────────────
uses_cards = """
<div class="cards">
  <a class="card" href="/es/usos/historia-de-la-iglesia"><h3>Historia de la Iglesia</h3><p>Papas, emperadores, concilios y Padres, en una sola escala de tiempo.</p></a>
  <a class="card" href="/es/usos/historia-universal"><h3>Historia universal</h3><p>Reinos e imperios como Story Streams, lado a lado.</p></a>
  <a class="card" href="/es/usos/ensenanza"><h3>Enseñar y estudiar</h3><p>Presentaciones, murales y lectura en voz alta.</p></a>
  <a class="card" href="/es/usos/historia-familiar"><h3>Historia familiar <span class="tag">Pronto</span></h3><p>Las generaciones de tu familia junto a la historia que vivieron.</p></a>
</div>"""
urls.append(page("/es/usos", f"Usos · Lo que se hace con {APP}",
                 f"Para qué sirve {APP}: historia de la Iglesia, historia universal, enseñar y estudiar, y, después del lanzamiento, historia familiar.",
                 f'<section class="page"><div class="wrap"><h1>Para qué sirve</h1><p class="lede">{APP} funciona con cualquier historia contada en años. Estas son las que guiaron su diseño.</p>{uses_cards}</div></section>',
                 current="/es/usos"))

def use_page(path, title, desc, h1, lede, sections, crumb):
    cb, cld = crumbs(("/es/", "Inicio"), ("/es/usos", "Usos"), (None, crumb))
    body = f'<section class="page"><div class="wrap read"><article>{cb}<h1>{h1}</h1><p class="lede">{lede}</p>{sections}</article></div></section>'
    urls.append(page(path, title, desc, body, current="/es/usos", ld=[cld]))

use_page("/es/usos/historia-de-la-iglesia", f"Línea de tiempo de la historia de la Iglesia · papas, concilios y Padres · {APP}",
         f"Crea una línea de tiempo de la historia de la Iglesia en {APP}: los papas en un carril de sucesión, los emperadores en su propio Story Stream, los concilios como eventos clave, los Padres con sus fechas de vida, y un estudio de cada controversia.",
         "Una historia de la Iglesia que se lee de un vistazo", "Veinte siglos son mucho para tenerlos en la cabeza. En una sola escala de tiempo, los papas, los emperadores, los concilios y los escritores de cada época se alinean, y ves quién vivía y qué se estaba decidiendo.",
         f"""
<div style="margin:18px 0 8px">{fig(streams_svg(), "Ilustración: la época de los primeros grandes concilios", wide=True)}</div>
<h2>Lo que puedes seguir de un vistazo</h2>
<ul>
  <li><strong>La sucesión:</strong> los papas en un carril propio, con las sedes vacantes entre ellos.</li>
  <li><strong>Los concilios como eventos clave:</strong> una línea que cruza el gráfico, para ver quién reinaba en Roma y en Constantinopla en ese momento.</li>
  <li><strong>Los escritores:</strong> los Padres y Doctores de la Iglesia, con sus fechas de vida, junto a los hechos sobre los que escribieron.</li>
  <li><strong>Los lugares:</strong> las sedes, los concilios y los viajes en el mapa, mientras avanza el tiempo.</li>
</ul>
<h2>Cada controversia, a fondo</h2>
<p>Haz un estudio de una controversia o de un concilio, y {APP} lo ordena por etapas: quién la inició, quién respondió y cómo se resolvió. Guarda los documentos como PDF o libros junto a cada entrada, con sus fuentes.</p>
<div style="margin:18px 0">{SHOT_STUDY}</div>
<div class="note">{APP} nació de una línea de tiempo de la historia del cristianismo, así que se probó desde el principio con una historia grande.</div>
<p>¿Empiezas? Lee <a href="/es/aprender/linea-de-tiempo-historia-de-la-iglesia">cómo hacer una línea de tiempo de la historia de la Iglesia</a>.</p>
{EN_NOTE}
""", "Historia de la Iglesia")

use_page("/es/usos/historia-universal", f"App de línea de tiempo de historia universal · reinos e imperios lado a lado · {APP}",
         f"Compara la historia de distintos pueblos y lugares en {APP}: Story Streams en una sola escala de tiempo, carriles de sucesión para los gobernantes, y un mapa que avanza con los años.",
         "La historia universal, en los mismos años", "Los libros de historia cuentan un país a la vez. Los Story Streams los cuentan juntos, y descubres que dos historias que suelen contarse por separado ocurrieron en el mismo siglo.",
         f"""
<div style="margin:18px 0 8px">{SHOT_CHART}</div>
<h2>Maneras de organizarla</h2>
<ul>
  <li><strong>Un Story Stream por pueblo o lugar:</strong> Portugal, España, Roma. Recorre el gráfico para compararlos.</li>
  <li><strong>Un carril por cargo:</strong> reyes, emperadores, presidentes, con vacantes y reinados compartidos.</li>
  <li><strong>Niveles:</strong> muestra solo los momentos decisivos cuando miras siglos, y todo cuando te acercas.</li>
</ul>
<h2>Dónde ocurrió</h2>
<p>Da a las entradas sus lugares y viajes, pulsa Play y mira cómo el mapa sigue a los años.</p>
<p>La idea es antigua y probada: mira <a href="/es/aprender/cuadro-sincronologico">la historia del cuadro sincronológico</a> y <a href="/es/aprender/quien-vivio-al-mismo-tiempo">cómo mostrar quién vivió al mismo tiempo</a>. O empieza con <a href="/es/aprender/linea-de-tiempo-era-de-los-descubrimientos">la línea de tiempo de la Era de los Descubrimientos</a>.</p>
""", "Historia universal")

use_page("/es/usos/ensenanza", f"Línea de tiempo de historia para maestros y estudiantes · {APP}",
         f"Enseña y estudia historia con {APP}: una presentación desde el gráfico, murales a escala real, compartir en un solo archivo, y lectura en voz alta en inglés o en español.",
         "Líneas de tiempo para enseñar y estudiar", "Los estudiantes recuerdan mejor las fechas cuando las ven unas junto a otras. Una línea de tiempo en una sola escala muestra lo que vino antes, lo que vino después y lo que pasó al mismo tiempo.",
         f"""
<h2>En el aula</h2>
<ul>
  <li><strong>Cuéntalo como presentación:</strong> una diapositiva por entrada, en orden, con su imagen y su historia.</li>
  <li><strong>Ponlo en la pared:</strong> imprime un mural a escala real, en hojas para unir, o guárdalo como PDF.</li>
  <li><strong>Comparte un solo archivo:</strong> Share a Copy envía la línea de tiempo completa, y Share Entries solo una parte.</li>
  <li><strong>Escucha:</strong> las notas, los libros y los PDF se pueden leer en voz alta, en inglés o en español.</li>
</ul>
<h2>Para estudiar</h2>
<ul>
  <li>Haz un estudio de un evento clave: sus personas, sus causas y sus etapas.</li>
  <li>Guarda la lectura, en PDF o EPUB, junto a la entrada a la que pertenece.</li>
  <li>Guarda una versión antes de reorganizar, y vuelve a ella si hace falta.</li>
</ul>
<p>Para preparar una clase: <a href="/es/aprender/cuadro-sincronologico">la historia del cuadro sincronológico</a>, de los cuadros de Priestley del siglo XVIII al cuadro escolar de siete metros de Adams.</p>
{EN_NOTE}
""", "Enseñar y estudiar")

use_page("/es/usos/historia-familiar", f"Línea de tiempo de historia familiar (pronto) · {APP}",
         f"La historia familiar llega a {APP} después del lanzamiento: las personas y generaciones de tu familia en una línea de tiempo, junto a la historia que vivieron.",
         "Historia familiar <span class=\"tag\">Después del lanzamiento</span>", "La historia familiar está planeada para después de la primera versión. Esto es lo que va a hacer, para que sepas lo que viene.",
         f"""
<h2>Lo que va a hacer</h2>
<ul>
  <li>Poner a las personas y generaciones de tu familia en una línea de tiempo: nacimientos, matrimonios, mudanzas y fallecimientos.</li>
  <li>Mostrar en el mapa los lugares donde vivieron.</li>
  <li>Poner la historia de tu familia junto a la historia que les tocó vivir.</li>
</ul>
<div class="note">Esto es un plan, todavía no una función. Hoy ya puedes hacer la línea de tiempo de una vida con su plantilla.</div>
<p>¿Preguntas o deseos para esta función? Escribe a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""", "Historia familiar")

# ───────────── Aprender ─────────────
GUIDES = [
    ("/es/aprender/cuadro-sincronologico", "¿Qué es un cuadro sincronológico?", "La idea de leer varias historias lado a lado en una sola escala de tiempo, de los cuadros de Joseph Priestley de la década de 1760 al cuadro de siete metros de Adams de 1871."),
    ("/es/aprender/linea-de-tiempo-historia-de-la-iglesia", "Cómo hacer una línea de tiempo de la historia de la Iglesia", "Un método paso a paso para ordenar papas, concilios, emperadores y Padres, de modo que los siglos se puedan leer."),
    ("/es/aprender/quien-vivio-al-mismo-tiempo", "Cómo mostrar quién vivió al mismo tiempo", "Las vidas como barras, el método que usó Priestley en 1765, y cómo usarlo para ver quién pudo conocer a quién."),
    ("/es/aprender/linea-de-tiempo-era-de-los-descubrimientos", "Línea de tiempo de la Era de los Descubrimientos", "De Ceuta en 1415 a la primera vuelta al mundo en 1522: las fechas clave, y cómo las historias de Portugal y España corren lado a lado."),
    ("/es/aprender/linea-de-tiempo-de-una-vida", "Cómo hacer la línea de tiempo de una vida", "Nacimiento, cargos, viajes, obras y la historia que los rodea: un método sencillo para una biografía, o para alguien de tu familia."),
]
cards = "".join(f'<a class="card" href="{p}"><h3>{t}</h3><p>{d}</p></a>' for p, t, d in GUIDES)
urls.append(page("/es/aprender", f"Aprender · Guías de líneas de tiempo e historia · {APP}",
                 "Guías para leer y hacer líneas de tiempo de historia: cuadros sincronológicos, líneas de tiempo de la historia de la Iglesia, y cómo mostrar quién vivió al mismo tiempo.",
                 f'<section class="page"><div class="wrap"><h1>Aprender</h1><p class="lede">Guías cortas para leer y hacer líneas de tiempo, con o sin {APP}.</p><div class="cards">{cards}</div></div></section>',
                 current="/es/aprender"))

def guide(path, title, desc, body_html, sources):
    t = next(g[1] for g in GUIDES if g[0] == path)
    cb, cld = crumbs(("/es/", "Inicio"), ("/es/aprender", "Aprender"), (None, t))
    src = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in sources)
    others = "".join(f'<li><a href="{p}">{tt}</a></li>' for p, tt, _ in GUIDES if p != path)
    body = f"""<section class="page"><div class="wrap read"><article>{cb}<h1>{t}</h1>
<p class="small">Actualizado el 29 de diciembre de 2026 · Omar Arguelles</p>
{body_html}
<h2>Fuentes (en inglés)</h2><ul class="sources">{src}</ul>
<h2>Más guías</h2><ul>{others}</ul>
</article></div></section>"""
    urls.append(page(path, title, desc, body, current="/es/aprender", ld=[cld, article_ld(path, t, desc)], og_type="article"))

guide("/es/aprender/cuadro-sincronologico", f"¿Qué es un cuadro sincronológico? Priestley, Adams y la historia lado a lado · {APP}",
      "Un cuadro sincronológico pone varias historias en una sola escala de tiempo, para que los hechos de los mismos años queden alineados. Su historia, de los cuadros de Joseph Priestley (1765, 1769) al cuadro de Adams (1871).",
      f"""
<p class="lede">Un cuadro sincronológico pone varias historias en una sola escala de tiempo, para que los hechos de los mismos años queden alineados. "Sincronológico" quiere decir simplemente "ordenado según lo que ocurrió al mismo tiempo".</p>
{fig(streams_svg(), "Ilustración: dos historias en una sola escala de tiempo, del 300 al 480", wide=True)}
<h2>El problema que resuelve</h2>
<p>Un libro cuenta una historia a la vez. Para cuando llegas a la historia de un segundo reino, ya perdiste de vista lo que hacía el primero en esos mismos años. Un cuadro con ambos en la misma escala los muestra a la vez, y la vista hace la comparación.</p>
<h2>Los cuadros de Priestley: el tiempo dibujado a escala</h2>
<p>En 1765, el científico y maestro inglés Joseph Priestley publicó <em>A Chart of Biography</em>, a menudo llamado la primera línea de tiempo moderna. Dibujó las vidas de unas 2000 personas célebres como barras sobre una escala medida de años, para comparar sus vidas de un vistazo. En 1769, su <em>New Chart of History</em> ordenó el ascenso y la caída de los imperios en una cuadrícula parecida. Ambos cuadros se copiaron mucho y sumaron más de veinte ediciones entre los dos.</p>
<h2>El cuadro de Adams: 6000 años en una sola hoja larga</h2>
<p>En 1871, Sebastian C. Adams, educador y ministro presbiteriano, publicó su <em>Synchronological Chart of Universal History</em>. Iba de la creación bíblica, fechada según la cronología de su tiempo en el 4004 a. C., hasta sus días; desplegado medía unos siete metros (23 pies) y estaba pensado para las escuelas. Los reinos corren como corrientes paralelas a lo largo de los años, con imágenes de gobernantes y hechos en sus fechas. Todavía hoy se reimprime.</p>
<h2>Por qué sigue funcionando</h2>
<ul>
  <li><strong>Comparar sin esfuerzo:</strong> un vistazo responde "¿qué más pasaba?".</li>
  <li><strong>Proporción:</strong> los reinados largos se ven largos, y los cortos, cortos.</li>
  <li><strong>Memoria:</strong> una fecha se vuelve un lugar en la página, junto a sus vecinas.</li>
</ul>
<h2>Hacer uno hoy</h2>
<p>En papel, un cuadro sincronológico es difícil de cambiar: una corriente nueva obliga a dibujarlo todo otra vez. En una app, las corrientes se agregan, se reordenan, se abren o se pliegan, y una entrada puede abrirse en un estudio. Así funcionan los Story Streams de {APP}, que además puede imprimir el resultado como mural. Mira <a href="/es/funciones#story-streams">cómo funciona</a>.</p>
""", [("The time charts of Joseph Priestley, University of Oregon", "https://pages.uoregon.edu/infographics/dev/timeline/pages/index.html"),
      ("Joseph Priestley created revolutionary “maps” of time, National Endowment for the Humanities", "https://www.neh.gov/article/joseph-priestley-created-revolutionary-maps-time"),
      ("Adams' Synchronological Chart, David Rumsey Historical Map Collection", "https://davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~226099~5505934:Composite--Adams--Synchronological"),
      ("Adams Synchronological Chart or Map of History, Wikipedia", "https://en.wikipedia.org/wiki/Adams_Synchronological_Chart_or_Map_of_History")])

guide("/es/aprender/linea-de-tiempo-historia-de-la-iglesia", f"Cómo hacer una línea de tiempo de la historia de la Iglesia: papas, concilios, emperadores · {APP}",
      "Un método paso a paso para hacer una línea de tiempo de la historia de la Iglesia: elige el periodo, da a papas y emperadores su propia línea, marca los concilios, agrega las fechas de vida de los Padres, los lugares y las fuentes.",
      f"""
<p class="lede">Una línea de tiempo de la historia de la Iglesia se llena rápido: más de 260 papas, decenas de concilios, emperadores en dos capitales y los escritores que dieron forma a la doctrina. Para que se pueda leer, cada línea de la historia necesita su propio lugar en una sola escala de tiempo.</p>
<ol class="steps">
  <li><strong>Elige el periodo.</strong> Empieza con una época, por ejemplo la de los primeros grandes concilios (300–500), antes de abarcar veinte siglos.</li>
  <li><strong>Da a cada cargo su propia línea.</strong> Los papas en una línea de sucesión, los emperadores en otra. En {APP} el imperio puede ser un Story Stream propio, y los huecos entre titulares se ven como vacantes.</li>
  <li><strong>Pon primero los puntos fijos.</strong> Son las fechas en que todos coinciden, como los concilios de Nicea (325), Constantinopla (381), Éfeso (431) y Calcedonia (451). Hazlos eventos clave, que cruzan todo el gráfico, y completa alrededor de ellos.</li>
  <li><strong>Agrega las fechas de vida de los escritores.</strong> Ambrosio (c. 339–397) y Agustín (354–430) coincidieron en el tiempo, y verlo cambia la manera de leer sus cartas. Escribe "c." cuando una fecha sea aproximada.</li>
  <li><strong>Pon los lugares en el mapa.</strong> Roma, Constantinopla, Alejandría, Antioquía y Jerusalén fueron las grandes sedes de la época, y los concilios se reunieron en ciudades que puedes mostrar.</li>
  <li><strong>Anota tus fuentes.</strong> Las fechas de los primeros papas cambian según la lista. Anota qué lista o qué libro seguiste, para que el lector pueda comprobarlo.</li>
  <li><strong>Estudia las grandes controversias.</strong> Un estudio ordena una controversia por etapas: quién la inició, quién respondió y cómo se resolvió.</li>
</ol>
{SHOT_STUDY}
<h2>Errores comunes</h2>
<ul>
  <li>Poner todo en una sola fila, que convierte la línea de tiempo en una lista larga.</li>
  <li>Mezclar fechas de reinado y fechas de vida sin decir cuáles son cuáles.</li>
  <li>Tratar como exactas las fechas antiguas que son aproximadas.</li>
</ul>
<p>Mira también: <a href="/es/usos/historia-de-la-iglesia">{APP} para la historia de la Iglesia</a>.</p>
""", [("Adams' Synchronological Chart, un cuadro del siglo XIX que unió la historia bíblica y la universal (David Rumsey Map Collection)", "https://davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~226099~5505934:Composite--Adams--Synchronological")])

guide("/es/aprender/quien-vivio-al-mismo-tiempo", f"Cómo mostrar quién vivió al mismo tiempo (contemporáneos en una línea de tiempo) · {APP}",
      "Dibuja cada vida como una barra sobre la misma escala de años, y los contemporáneos aparecen de inmediato. El método del Chart of Biography de Priestley (1765), y cómo usarlo hoy.",
      f"""
<p class="lede">¿Se cruzaron las vidas de dos personas? ¿Pudieron conocerse? La respuesta más clara es un dibujo: traza cada vida como una barra sobre la misma escala de años, y las coincidencias se ven solas.</p>
<h2>La idea, de 1765</h2>
<p>El <em>Chart of Biography</em> de Joseph Priestley hizo justamente esto con unas 2000 personas a lo largo de tres mil años. Cada vida es una línea del nacimiento a la muerte, y las personas están agrupadas por aquello por lo que se les conoce, como estadistas, poetas o filósofos. Cualquiera que lo mirara veía qué pensadores fueron contemporáneos.</p>
<h2>Cómo hacerlo</h2>
<ol class="steps">
  <li><strong>Reúne los años de nacimiento y de muerte</strong>, y marca con "c." los inciertos.</li>
  <li><strong>Pon a todos en la misma escala de años.</strong> La comparación solo funciona si la escala es la misma para todos.</li>
  <li><strong>Agrupa las vidas</strong> por función, región o tradición.</li>
  <li><strong>Mira a lo largo de un año:</strong> cualquier línea de un año que cruce dos barras marca un momento en que ambas personas vivían.</li>
</ol>
<h2>Un ejemplo</h2>
<p>Ambrosio de Milán (c. 339–397) y Agustín (354–430) vivieron al mismo tiempo durante más de 40 años, y Ambrosio bautizó a Agustín en el 387. Jerónimo (c. 347–420) coincide con los dos. En un cuadro, tres barras juntas hacen fáciles de ver las amistades y las rivalidades de una generación.</p>
<h2>En {APP}</h2>
<p>La entrada de cada persona guarda su vida y sus cargos. Sus barras están en una sola escala de tiempo, y las etiquetas las agrupan por función, región o tradición. Mira <a href="/es/funciones#story-streams">el gráfico</a>.</p>
""", [("A Chart of Biography, sobre el cuadro de Priestley de 1765 (History of Information)", "https://historyofinformation.com/detail.php?entryid=2932"),
      ("Priestley's Chart of Biography, University of Oregon", "https://pages.uoregon.edu/infographics/dev/timelineV2/pages/chartofBiography.html")])

guide("/es/aprender/linea-de-tiempo-era-de-los-descubrimientos", f"Línea de tiempo de la Era de los Descubrimientos: fechas clave de 1415 a 1522 · {APP}",
      "Una línea de tiempo de la Era de los Descubrimientos: Ceuta (1415), Dias en el Cabo (1488), Colón (1492), Tordesillas (1494), Vasco da Gama en la India (1498), Cabral en Brasil (1500) y el viaje de Magallanes y Elcano (1519–1522).",
      f"""
<p class="lede">En poco más de un siglo, marinos de Portugal y de España llegaron al extremo sur de África, a América, a la India y al otro lado del mundo. La historia se sigue mejor con los dos reinos lado a lado, en una sola escala de tiempo.</p>
{SHOT_CHART}
<h2>Las fechas clave</h2>
<table>
  <thead><tr><th>Año</th><th>Hecho</th></tr></thead>
  <tbody>
    <tr><td>1394–1460</td><td>El infante Enrique el Navegante, que impulsó los primeros viajes portugueses a lo largo de África.</td></tr>
    <tr><td>1415</td><td>Portugal toma Ceuta, en el norte de África, y comienza su avance hacia el sur por la costa.</td></tr>
    <tr><td>1488</td><td>Bartolomeu Dias dobla el cabo de Buena Esperanza.</td></tr>
    <tr><td>1492</td><td>Colón zarpa de Palos por cuenta de Castilla en agosto, y llega al Caribe en octubre.</td></tr>
    <tr><td>1494</td><td>El Tratado de Tordesillas reparte las tierras recién halladas entre Castilla y Portugal.</td></tr>
    <tr><td>1498</td><td>Vasco da Gama llega a Calicut, en la India, por mar rodeando África.</td></tr>
    <tr><td>1500</td><td>Pedro Álvares Cabral llega a Brasil en abril.</td></tr>
    <tr><td>1507</td><td>El mapamundi de Waldseemüller llama "América" al nuevo continente.</td></tr>
    <tr><td>1519–1522</td><td>La expedición de Magallanes y Elcano da la vuelta al mundo. Magallanes muere en Mactán en 1521; la nao <em>Victoria</em> vuelve a España en septiembre de 1522.</td></tr>
  </tbody>
</table>
<h2>Por qué ayuda verlo lado a lado</h2>
<p>Leídas como dos historias separadas, la ruta de Portugal alrededor de África y la ruta de España hacia el oeste parecen no tener relación. En una sola escala de tiempo se ve la carrera: Dias llega al Cabo cuatro años antes de que zarpe Colón, Tordesillas llega dos años después de Colón, y Vasco da Gama alcanza la India seis años después que él. Los reyes de cada carril muestran quién envió a quién.</p>
<h2>Haz la tuya</h2>
<ol class="steps">
  <li><strong>Da a cada reino su propia línea</strong> de gobernantes: los reyes de Portugal, los monarcas de España.</li>
  <li><strong>Pon a los exploradores en un carril</strong>, para que sus carreras se alineen con los reyes que los enviaron.</li>
  <li><strong>Agrega cada viaje como una entrada</strong> con sus lugares en orden, y reprodúcelo en el mapa.</li>
  <li><strong>Marca los tratados como eventos clave</strong>, que cruzan todo el gráfico.</li>
</ol>
<p>{APP} trae esta línea de tiempo como ejemplo: ábrela desde la pantalla de inicio y obtienes una copia tuya para explorar y cambiar (la app está en inglés por ahora).</p>
""", [("Age of Discovery, Wikipedia", "https://en.wikipedia.org/wiki/Age_of_Discovery"),
      ("Treaty of Tordesillas, Wikipedia", "https://en.wikipedia.org/wiki/Treaty_of_Tordesillas"),
      ("Magellan expedition, Wikipedia", "https://en.wikipedia.org/wiki/Magellan_expedition")])

guide("/es/aprender/linea-de-tiempo-de-una-vida", f"Cómo hacer la línea de tiempo de una vida (línea de tiempo biográfica) · {APP}",
      "Un método sencillo para la línea de tiempo de la vida de una persona: sus fechas, los cargos que tuvo, sus viajes y obras, la gente a su alrededor y la historia de su época.",
      f"""
<p class="lede">Una vida se entiende mejor como dibujo que como lista de fechas. Una línea de tiempo muestra cuánto duró cada parte, qué se superpuso y qué pasaba en el mundo alrededor.</p>
<h2>Qué incluir</h2>
<ul>
  <li><strong>La vida misma:</strong> nacimiento y muerte, con "c." cuando una fecha es incierta.</li>
  <li><strong>Cargos y papeles:</strong> los años en que alguien fue obispo, rey, maestro o director.</li>
  <li><strong>Momentos dentro de la vida:</strong> un libro escrito, un viaje iniciado, un matrimonio. En {APP} son hitos (<strong>milestones</strong>) dentro de la entrada de la persona.</li>
  <li><strong>Lugares:</strong> dónde nació, vivió y viajó, en orden, para poder reproducir el viaje en el mapa.</li>
  <li><strong>La gente a su alrededor:</strong> maestros, alumnos, rivales y mecenas, cada uno vinculado con su papel.</li>
  <li><strong>Fuentes:</strong> de dónde sale cada fecha.</li>
</ul>
<h2>Después, agrega el mundo alrededor</h2>
<p>Una vida tiene sentido frente a su época. Agrega algunos eventos clave del tiempo, como una guerra, un concilio o un invento, y los periodos en que cae. Ver que Agustín escribió <em>La ciudad de Dios</em> después del saqueo de Roma del 410 dice más que cualquiera de las dos fechas por separado.</p>
<h2>En {APP}</h2>
<p>New Timeline ofrece una plantilla para una vida. La entrada de cada persona guarda su vida, sus cargos y sus hitos, y un estudio puede reunir a la gente a su alrededor. Para tu propia familia, mira lo que viene en <a href="/es/usos/historia-familiar">historia familiar</a>.</p>
""", [("Joseph Priestley's Chart of Biography, una de las primeras líneas de tiempo de vidas (University of Oregon)", "https://pages.uoregon.edu/infographics/dev/timelineV2/pages/chartofBiography.html")])

# ───────────── Acerca de (traducción del texto de Omar) ─────────────
about = f"""
<section class="page"><div class="wrap read">
  <h1>Acerca de {APP}</h1>
  <p class="lede">{APP} es una herramienta de líneas de tiempo para estudiar y entender la historia.</p>
  <p>Mira lo que pasaba en distintos lugares en el mismo momento. La vista sincronológica de {APP} pone historias paralelas lado a lado, y así se ven conexiones que en un libro es fácil pasar por alto.</p>
  <div style="margin:22px 0">{fig(streams_svg(), "Ilustración: el cristianismo y Roma, lado a lado del 300 al 480", wide=True)}</div>
  <p>Cada entrada puede guardar la historia completa: texto detallado, fotos, videos, libros, PDF y vínculos a otras entradas. Cuando quieras profundizar, los <a href="/es/funciones#studies">estudios</a> opcionales agregan detalle visual para la investigación y el análisis.</p>
  <p>{APP} está hecho para aficionados a la historia, estudiantes, académicos e investigadores. También sirve para otros trabajos que dependen de la cronología, desde ordenar los hechos y documentos de un caso legal hasta mantener en orden la historia de un guion.</p>
  <h2>Quién lo hace</h2>
  <p>{APP} lo hace una sola persona, Omar Arguelles. Escribe a <a href="mailto:{EMAIL}">{EMAIL}</a> con preguntas, problemas o ideas, en español o en inglés.</p>
  {EN_NOTE}
  <p><a href="/es/funciones">Ver las funciones</a> · <a href="/es/aprender">Leer las guías</a></p>
</div></section>
"""
urls.append(page("/es/acerca", f"Acerca de · {APP}, una herramienta de líneas de tiempo para estudiar la historia",
                 f"{APP} es una herramienta de líneas de tiempo para estudiar y entender la historia: historias paralelas lado a lado, entradas que guardan la historia completa y estudios para la investigación.",
                 about, ld=[SOFTWARE]))

# ───────────── Soporte ─────────────
support = f"""
<section class="page"><div class="wrap read">
  <h1>Soporte</h1>
  <p class="lede">¿Una pregunta, un problema o una idea? Escríbeme. Yo soy quien hace {APP}.</p>
  <div class="contact">
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <p class="small" style="margin:6px 0 0">Dime qué versión tienes y qué estabas haciendo cuando ocurrió. Suelo responder en pocos días, en español o en inglés.</p>
  </div>
  <p>{APP} tiene su propia guía, en inglés: pulsa <strong>?</strong> arriba en la ventana, o abre <strong>Learn {APP}</strong> para ver recorridos cortos.</p>
  <h2>Preguntas frecuentes</h2>
  <details><summary>¿Está Ovillo en español?</summary><p>Por ahora sus menús y su guía están en inglés. La lectura en voz alta sí lee en español, y tus líneas de tiempo pueden estar en el idioma que quieras.</p></details>
  <details><summary>¿Dónde se guardan mis líneas de tiempo?</summary><p>Cada línea de tiempo es un archivo <code>.tmln</code>, guardado donde tú elijas, como cualquier documento. File › Open Recent muestra las que usaste por última vez, y la pantalla de inicio también.</p></details>
  <details><summary>¿Tengo que guardar?</summary><p>No. La línea de tiempo se guarda mientras trabajas. La línea bajo el gráfico dice cuándo se guardó por última vez.</p></details>
  <details><summary>¿Cómo respaldo una línea de tiempo?</summary><p>Copia el archivo <code>.tmln</code> como cualquier otro documento; Time Machine también lo respalda. Dentro de {APP}, guarda una versión antes de un cambio grande y podrás volver a ella.</p></details>
  <details><summary>¿Puedo usar la misma línea de tiempo en dos Mac?</summary><p>Sí. Tenla en iCloud Drive y ábrela en cualquiera de las dos. Si cambió en ambas, {APP} te pregunta cuál conservar.</p></details>
  <details><summary>¿Cómo comparto una línea de tiempo?</summary><p>File › Share a Copy crea un archivo con toda la línea de tiempo. File › Share Entries envía solo algunas entradas. Tú eliges qué dejar fuera. La otra persona necesita {APP} para abrirlos.</p></details>
  <details><summary>¿Funciona sin internet?</summary><p>Sí. Las líneas de tiempo, los libros, los PDF y la lectura en voz alta funcionan sin conexión. Los mapas necesitan conexión, a menos que antes guardes una zona para usarla sin conexión, y también las búsquedas de lugares y en internet.</p></details>
  <details><summary>¿Cómo activo las imágenes satelitales?</summary><p>Las imágenes satelitales vienen de Esri y necesitan tu propia clave de ArcGIS, creada en una cuenta de desarrollador de Esri y pegada en los ajustes del mapa de {APP}. La clave se queda en tu Mac y nunca se guarda dentro de una línea de tiempo.</p></details>
  <details><summary>¿Qué son las voces naturales?</summary><p>Diez voces de lectura opcionales, cinco femeninas y cinco masculinas, que leen en inglés y en español. Son una descarga única de unos 400 MB, después funcionan en tu Mac, y necesitan macOS 13 o posterior. Sin ellas, {APP} lee con las voces de tu propia Mac.</p></details>
  <details><summary>¿Qué necesito para usar {APP}?</summary><p>Una Mac con macOS 11 Big Sur o posterior. Hay una versión para iPad en camino.</p></details>
</div></section>
"""
urls.append(page("/es/soporte", f"Soporte · {APP}", f"Ayuda con {APP}: contacto, idioma, guardar y respaldar, dos Mac, compartir, uso sin internet, mapas satelitales y voces de lectura.", support, current="/es/soporte"))

pbody = (HERE / "privacy-body-es.html").read_text()
urls.append(page("/es/privacidad", f"Política de privacidad · {APP}", f"{APP} no recopila datos personales. Tus líneas de tiempo se quedan en tu Mac. Aquí está cada servicio con el que se conecta la app y qué envía.",
                 f'<section class="page">{pbody}</section>'))

# add the Spanish pages to the sitemap that build.py wrote
sm_path = OUT / "sitemap.xml"
sm = sm_path.read_text()
extra = "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls)
sm_path.write_text(sm.replace("</urlset>", extra + "</urlset>"))
print(len(urls), "Spanish pages")
