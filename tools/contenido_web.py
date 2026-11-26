#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Pitfall!'
EDITOR = ''
ANIO = 1984
REPOSITORIO = 'https://github.com/antxiko/Pitfall-MSX-disassembly'

CODIGO = 9467
DATOS = 6917
ESCALA = 6
ESCENAS = 255
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
MARGEN = 4
TESOROS = 32
UMBRAL = 40

PIE_LEGAL = {'es': '<em>Pitfall!</em> lo publicó Activision en 1984 para MSX. En el cartucho no hay ni una línea de texto, y lo único que firma es el <b>Copyright 1982, 1984</b> dibujado al pie de la pantalla: 1982 es la fecha del original de Atari 2600 y 1984 la de esta conversión. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservación, estudio y documentación.', 'en': "<em>Pitfall!</em> was published by Activision in 1984 for the MSX. There isn't a single line of text in the cartridge, and the only thing it signs is the <b>Copyright 1982, 1984</b> drawn at the foot of the screen: 1982 is the date of the Atari 2600 original and 1984 that of this conversion. All rights in the game remain with their holders. This is preservation, study and documentation work."}

PORTADA = {
    'es': dict(
        titulo='Pitfall! (1984) — desensamblado comentado',
        claim='Un cartucho de 16 KB de 1984, desmontado byte a byte. Dentro no hay ni un mapa guardado: las 255 pantallas de la selva las va inventando un registro de ocho bits, y los 32 tesoros son exactamente las 32 escenas de un tipo.',
        ficha=['Activision · <b>1984</b>', 'Cartucho de <b>16 KB</b>', 'MSX1 · <b>página 2</b>', 'Volcado <b>4d899d62…</b>'],
        h_num='El juego en cifras',
        cifras=[("100 %", "del binario explicado"),
                ("255", "escenas del mundo"),
                ("32", "tesoros escondidos"),
                ("9.467", "bytes de código"),
                ("6.917", "bytes de datos"),
                ("0", "bytes sin identificar")],
        pie_leg='Esto es trabajo de documentación y preservación sobre un juego de 1984: el código y los gráficos siguen siendo de sus autores y de Activision, y la imagen del cartucho no se distribuye.',
        aviso='<b>La ruta óptima es un cálculo, no una partida grabada.</b> Las 189 pantallas del guion salen de recorrer el mundo que genera el cartucho con sus propias reglas, contadas en PANTALLAS CRUZADAS: el reloj, saltar y esquivar no entran, y la escalera se cuenta gratis. Todo lo demás —el listado, las cifras y el mapa— sale del binario y se reproduce con <code>make</code>.',
    ),
    'en': dict(
        titulo='Pitfall! (1984) — a commented disassembly',
        claim="A 16 KB cartridge from 1984, taken apart byte by byte. There's no map stored inside it: the jungle's 255 screens are made up as it goes by an eight-bit register, and the 32 treasures are exactly the 32 scenes of one type.",
        ficha=['Activision · <b>1984</b>', 'A <b>16 KB</b> cartridge', 'MSX1 · <b>page 2</b>', 'Dump <b>4d899d62…</b>'],
        h_num='The game in numbers',
        cifras=[("100%", "of the binary explained"),
                ("255", "scenes in the world"),
                ("32", "treasures hidden"),
                ("9,467", "bytes of code"),
                ("6,917", "bytes of data"),
                ("0", "bytes unidentified")],
        pie_leg='This is documentation and preservation work on a 1984 game: the code and artwork still belong to their authors and to Activision, and the cartridge image is not distributed.',
        aviso='<b>The optimal route is a calculation, not a recorded game.</b> The 189 screens of the walkthrough come from walking the world the cartridge generates with its own rules, counted in SCREENS CROSSED: the clock, jumping and dodging are not in it, and ladders are counted as free. Everything else —the listing, the numbers and the map— comes from the binary and is reproducible with <code>make</code>.',
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge and the code',
      'empezar, el cartucho y el c&oacute;digo')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'logo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = []
