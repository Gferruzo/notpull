#!/usr/bin/env python3
"""Comunicación Integral II · Semana 15 (formato del examen final) → cursos/com2-ef.json.

Agrega los temas s15* y reemplaza el simulacro por uno con el formato real del final:
25 preguntas de 4 alternativas (0,8 pts c/u), 7 textos de debate, 90 minutos.

Uso: python3 tools/com2_s15.py   (desde la raíz del repo; se puede reejecutar)
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(RAIZ, "cursos", "com2-ef.json")
d = json.load(open(F, encoding="utf-8"))


def ex(i, lvl, title, q, o, steps, ans, hint, tags):
    return {"id": i, "lvl": lvl, "title": title, "q": q, "checks": [{"p": "Respuesta", "o": o}],
            "steps": steps, "ans": ans, "hint": hint, "fig": None, "draw": False, "solfig": None, "tags": tags}


def exc(i, lvl, title, q, check, steps, ans, hint, tags):
    return {"id": i, "lvl": lvl, "title": title, "q": q, "checks": [check],
            "steps": steps, "ans": ans, "hint": hint, "fig": None, "draw": False, "solfig": None, "tags": tags}


def lect(t, ref="Texto de práctica elaborado para NotPull."):
    return '<p class="lect">' + t + '</p><p class="note">' + ref + '</p>'


# ================================================================ Tema 1 · formato
QUECHUA = lect(
    "Por un lado, Carrillo considera que enseñar quechua en las escuelas permitirá preservarlo, fortalecer el amor a la patria "
    "y afirmar nuestra identidad, pues este idioma no solo nombra cosas o sucesos: también guarda conceptos, saberes, valores y "
    "conocimientos que permitieron a nuestros antepasados hacer lo que nos legaron. Por otro lado, García Ponce opina que imponer "
    "el quechua en todos los colegios del país puede provocar el efecto contrario. Es muy difícil oponerse a las valoraciones "
    "negativas asociadas a la lengua; por ello, no hay instructores eficaces disponibles en todo el país. Además, en el Perú se "
    "hablan 48 lenguas indígenas: ¿cuál sería el estatus de las demás si se obliga a enseñar una?",
    "Texto 1 del vistazo del examen final (2026-2), basado en «Debate: ¿Se debe exigir la enseñanza del quechua?», El Comercio. Resumido.")

T1 = {
 "id": "s15fmt",
 "name": "Sem. 15 · Formato del final: un texto, cuatro preguntas",
 "teo": (
  "<p class=\"note\"><b>Semanas 12 a 14:</b> trabajo del proyecto final (sin temas nuevos). <b>Semana 15:</b> el profesor presentó el formato del examen final. <b>Semana 16:</b> exámenes finales.</p>"
  "<h4>En una frase</h4><p>El final no pregunta definiciones: te da <strong>debates cortos entre dos posturas</strong> y te pide analizarlos con Toulmin y con las cinco falacias.</p>"
  "<h4>El examen</h4><div class=\"tbl\"><table><tr><th>Qué</th><th>Cómo</th></tr>"
  "<tr><td>Preguntas</td><td>25 objetivas, 4 alternativas, una sola correcta</td></tr>"
  "<tr><td>Puntaje</td><td>0,8 cada una → 20 puntos</td></tr>"
  "<tr><td>Textos</td><td>7 u 8, con 3 o 4 preguntas cada uno</td></tr>"
  "<tr><td>Abarca</td><td>Toulmin aplicado, reconstrucción de argumentos y falacias</td></tr></table></div>"
  "<h4>Los cuatro tipos de pregunta</h4><div class=\"tbl\"><table><tr><th>Tipo</th><th>Cómo resolverla</th><th>Distractor típico</th></tr>"
  "<tr><td><b>Garantía</b></td><td>Escribe «Si [tipo de dato], entonces [tipo de tesis]». Debe ser <em>general</em> y conectar el dato del autor con su tesis.</td><td>Añade una consecuencia que el autor no dijo («el Perú se reconciliará…»)</td></tr>"
  "<tr><td><b>Objeción</b></td><td>Búscala en el texto: la dice el otro autor contra la propuesta.</td><td>Idea razonable pero ausente del texto («mejor enseñar inglés»)</td></tr>"
  "<tr><td><b>Evidencia</b></td><td>Ubica en qué se apoya la postura (dato o garantía) y busca el hallazgo que lo contradice o confirma.</td><td>Evidencia que <em>apoya</em> a la postura que debías debilitar</td></tr>"
  "<tr><td><b>Falacia hipotética</b></td><td>«Si X dijera…»: reconoce la forma de la frase.</td><td>Confundir falso dilema con falsa causa, o paja con ad hóminem</td></tr></table></div>"
  "<div class=\"ej\"><b>Ritmo:</b> 90 minutos ÷ 25 preguntas ≈ 3,6 min por pregunta, unos 14 minutos por texto de 4 preguntas. Lee el texto una vez marcando «por un lado / por otro lado», los «pues/porque» (datos) y los «por ello» (conclusiones).</div>"
  "<div class=\"err\"><b>Regla de oro:</b> la respuesta correcta responde <em>exactamente</em> lo que se pregunta y está apoyada en el texto. Si una alternativa es verdadera pero no está en el texto, o exagera lo que dice el autor, descártala.</div>"
 ),
 "form": [
  "25 preguntas · 4 alternativas · 0,8 pts c/u · 7–8 textos",
  "Garantía: Si [dato], entonces [tesis], general y sin agregados",
  "Objeción: la dice el otro autor, está en el texto",
  "Evidencia: ¿toca el dato o la garantía? ¿a favor o en contra?",
  "Falacia hipotética: reconoce la forma de la frase",
  "≈ 3,6 min por pregunta · ≈ 14 min por texto",
 ],
 "lesson": (
  "<h3>Idea central</h3><p>Cada texto del final es un mini debate: una postura, sus razones, y otra postura que la objeta. Las preguntas te piden <strong>reconstruir</strong> ese debate con Toulmin.</p>"
  "<h3>El texto del vistazo, desarmado</h3><div class=\"tbl\"><table><tr><th></th><th>Carrillo</th><th>García Ponce</th></tr>"
  "<tr><td>Tesis</td><td>Enseñar quechua en las escuelas</td><td>Imponerlo en todos los colegios puede tener el efecto contrario</td></tr>"
  "<tr><td>Datos</td><td>La lengua guarda saberes, valores y conocimientos</td><td>Valoraciones negativas · no hay instructores · 48 lenguas</td></tr>"
  "<tr><td>Garantía</td><td>Si se enseña una lengua, se transmite la cultura asociada a ella</td><td>Si no hay condiciones (valoración, docentes), imponer una medida la hace fracasar</td></tr></table></div>"
  "<h3>Cómo se resuelve cada pregunta</h3><ol><li><b>Garantía (1 → A):</b> el dato de Carrillo es que la lengua guarda la cultura; su tesis, que enseñarla afirma la identidad. La regla que los une: enseñar la lengua transmite su cultura.</li>"
  "<li><b>Objeción (2 → C):</b> está en el texto: «no hay instructores eficaces disponibles en todo el país». Las otras no las dice nadie.</li>"
  "<li><b>Evidencia (3 → B):</b> García Ponce se apoya en las <em>valoraciones negativas</em> de la lengua. Si el 63 % la valora bien, se cae esa base. La A (pocos instructores) lo <em>apoya</em>; C y D no tocan su argumento.</li>"
  "<li><b>Falacia (4 → D):</b> «O enseñamos quechua obligatorio o despreciaremos el pasado» presenta dos salidas cuando hay más (enseñarlo de forma optativa, valorarlo de otras maneras): falso dilema.</li></ol>"
  "<div class=\"err\"><b>Trampa de la 3:</b> te piden <em>debilitar</em> a García Ponce, y la A es la más «técnica». Pero pocos instructores es justo lo que él dice: lo fortalece.</div>"
 ),
 "ex": [
  ex("s15q1", 1, "Vistazo 1 · Garantía de Carrillo",
     QUECHUA + "<p>¿Qué garantía hay detrás de quienes defienden la enseñanza del quechua en las escuelas?</p>",
     ["Si se enseña una lengua, se transmite la cultura asociada a ella.",
      "Si se enseña una lengua originaria, se defienden los derechos de quienes la hablan.",
      "Si las escuelas invierten en más clases, el aprendizaje será más completo.",
      "Si las escuelas peruanas incluyen el quechua en el currículo, el Perú se reconciliará con su población indígena."],
     ["El dato de Carrillo: el quechua guarda conceptos, saberes y valores. Su tesis: enseñarlo afirma la identidad y hace conocer mejor el Perú.",
      "La regla general que une ambos es «enseñar la lengua transmite su cultura». La B (derechos) y la D (reconciliación) agregan ideas que el texto no menciona; la C habla de cantidad de clases, no de cultura."],
     "A", "¿Qué tiene que ser cierto para que «la lengua guarda saberes» lleve a «enseñarla afirma la identidad»?", [["datos", "tesis"], ["garantia"]]),
  ex("s15q2", 1, "Vistazo 2 · Objeción",
     QUECHUA + "<p>¿Qué objeción se plantea contra la propuesta de implementar el quechua en las aulas peruanas?</p>",
     ["No hay suficientes instructores para garantizar la calidad de la enseñanza.",
      "Es mejor enseñar inglés en las escuelas peruanas.",
      "Enseñar una lengua no garantiza el desarrollo de la sensibilidad cultural.",
      "La valoración positiva del quechua provoca más entusiasmo que planificación."],
     ["La objeción tiene que estar en el texto, dicha por García Ponce: «no hay instructores eficaces disponibles en todo el país».",
      "Nadie habla del inglés; la C suena razonable pero no aparece; la D invierte el texto (García Ponce habla de valoraciones <em>negativas</em>)."],
     "C (en el examen)", "Busca la frase en el texto.", [["refutacion"], ["refutacion"]]),
  ex("s15q3", 2, "Vistazo 3 · Evidencia que debilita",
     QUECHUA + "<p>¿Qué evidencia debilitaría la posición de García Ponce?</p>",
     ["Según el Instituto de Estudios Peruanos (IEP), el 63 % de la población tiene una valoración positiva o muy positiva de las lenguas originarias.",
      "Según el censo nacional, hay solo un instructor calificado en quechua por cada 42 instructores calificados en inglés en el Perú.",
      "Según UNICEF, el número de hablantes de quechua en el Perú es mayor que el de hablantes de catalán o de sueco.",
      "Según Cerrón-Palomino (2014), la lengua que hablaba la realeza mítica inca no era el quechua sino el puquina."],
     ["García Ponce se apoya en que el quechua carga valoraciones negativas difíciles de vencer (de ahí que falten instructores).",
      "Si la mayoría valora bien las lenguas originarias, se cae esa base: debilita. La de los instructores <em>confirma</em> lo que él dice; la de UNICEF y la del puquina no tocan su argumento."],
     "B (en el examen)", "Primero ubica en qué se apoya García Ponce.", [["datos"], ["evidencia"]]),
  ex("s15q4", 1, "Vistazo 4 · Falacia hipotética",
     QUECHUA + "<p>Si Carrillo planteara: «O enseñamos quechua en la escuela peruana de modo obligatorio o despreciaremos nuestro pasado», ¿qué falacia estaría proponiendo?</p>",
     ["Falso dilema.", "Falsa causa.", "Hombre de paja.", "Generalización apresurada."],
     ["La frase reduce todo a dos salidas: obligatorio o desprecio.",
      "Hay más opciones (quechua optativo, en las regiones donde se habla, valorarlo de otras formas). Presentar solo dos es un falso dilema."],
     "D (en el examen)", "«O… o…»", [["fdilema"], ["fdilema"]]),
  exc("s15tipo", 1, "¿Qué tipo de pregunta es?",
      "<p>Reconocer el tipo de pregunta te dice qué buscar en el texto. Clasifica cada enunciado.</p>",
      {"t": "cls", "p": "Toca el tipo de cada pregunta.", "cats": ["Garantía", "Objeción", "Evidencia", "Falacia"], "items": [
        {"x": "¿Qué principio general conecta los datos de Ríos con su propuesta?", "c": 0},
        {"x": "¿Qué supuesto comparten quienes defienden el voto obligatorio?", "c": 0, "e": "El «supuesto» que sostiene el paso de los datos a la tesis es la garantía."},
        {"x": "¿Qué crítica plantea Montes a la prohibición total?", "c": 1},
        {"x": "¿Qué hallazgo pondría en duda lo que afirma Navarro?", "c": 2},
        {"x": "¿Qué dato fortalecería la postura de Vela?", "c": 2},
        {"x": "Si Lozano dijera «Torres es ciclista, así que solo piensa en sí mismo», ¿qué error cometería?", "c": 3},
      ]},
      ["Garantía: preguntan por el principio, regla o supuesto que une datos y tesis.",
       "Objeción: lo que el otro lado dice en contra. Evidencia: un hallazgo nuevo que fortalece o debilita. Falacia: una frase hipotética con un error de razonamiento."],
      "G · G · O · E · E · F", "«Principio» y «supuesto» = garantía.", [["fmtfinal", "garantia"], ["refutacion", "evidencia"]]),
  ex("s15rit", 1, "Ritmo del examen",
     "<p>El final tiene 25 preguntas en 90 minutos. Si un texto trae 4 preguntas, ¿cuánto tiempo conviene darle, incluida la lectura?</p>",
     ["Unos 14 minutos (≈ 3,6 por pregunta)", "Unos 6 minutos", "Unos 25 minutos", "Lo que haga falta: el tiempo sobra"],
     ["90 ÷ 25 = 3,6 minutos por pregunta.", "4 × 3,6 ≈ 14 minutos por texto. Si un texto se complica, marca tu mejor opción y sigue: todas valen lo mismo (0,8)."],
     "≈ 14 minutos", "90 ÷ 25.", [["fmtfinal"], ["fmtfinal"]]),
 ],
}

# ================================================================ Tema 2 · lupa de debate
TAREAS = lect(
    "Por un lado, Herrera propone eliminar las tareas escolares en primaria. Sostiene que, a esa edad, las tareas casi no mejoran "
    "el rendimiento y, en cambio, quitan tiempo de juego y descanso, que también son necesarios para aprender. Además, observa que "
    "los niños cuyos padres no pueden ayudarlos quedan en desventaja. Por otro lado, Valdivia opina que las tareas breves enseñan "
    "hábitos de estudio y responsabilidad que serán indispensables en secundaria. Por ello, propone limitar su duración a veinte "
    "minutos diarios en lugar de eliminarlas.")
CELU = lect(
    "Por un lado, Ríos defiende prohibir el celular durante toda la jornada escolar en secundaria, porque las notificaciones "
    "interrumpen la atención y, según los profesores de su colegio, las peleas por fotos y videos se iniciaron casi siempre en el "
    "recreo con el celular. Por otro lado, Montes opina que la prohibición total es exagerada: el celular puede ser una herramienta "
    "de aprendizaje si el profesor lo integra a la clase, y muchos padres necesitan comunicarse con sus hijos al salir. Propone que "
    "el celular se guarde durante las clases, pero se permita en el recreo.")

T2 = {
 "id": "s15gar",
 "name": "Sem. 15 · Lupa de debate: tesis, datos, objeción y garantía",
 "teo": (
  "<h4>En una frase</h4><p>Antes de mirar las alternativas, <strong>reconstruye el debate</strong>: qué propone cada autor, en qué se apoya y qué regla implícita usa.</p>"
  "<h4>Marcadores que te guían</h4><div class=\"tbl\"><table><tr><th>Marcador</th><th>Qué introduce</th></tr>"
  "<tr><td>Por un lado / Por otro lado</td><td>Cambio de postura (autor A / autor B)</td></tr>"
  "<tr><td>pues · porque · ya que · sostiene que</td><td>Datos o razones</td></tr>"
  "<tr><td>por ello · por tanto · así</td><td>Conclusión o propuesta</td></tr>"
  "<tr><td>sin embargo · lejos de · en lugar de</td><td>Objeción o alternativa</td></tr></table></div>"
  "<h4>Cómo armar la garantía</h4><p>Toma el <b>dato</b> y la <b>tesis</b> del autor y súbelos de nivel: «Si [algo del tipo del dato], entonces [algo del tipo de la tesis]». La garantía casi nunca está escrita: la reconstruyes tú.</p>"
  "<h4>Cómo descartar garantías falsas</h4><ul><li><b>Exagerada:</b> agrega una consecuencia que el autor no dijo.</li><li><b>Del otro autor:</b> es la regla del rival.</li><li><b>Otro tema:</b> conecta cosas que el autor no conecta.</li><li><b>Copia del dato:</b> repite el caso concreto sin volverlo regla.</li></ul>"
  "<div class=\"err\"><b>Objeción ≠ opinión suelta:</b> una objeción responde a la propuesta del otro. Si la idea no está en el texto, no es la objeción que te piden, aunque sea razonable.</div>"
 ),
 "form": [
  "Por un lado / Por otro lado → cambio de autor",
  "pues, porque → datos · por ello → conclusión",
  "Garantía = dato y tesis subidos a regla general",
  "Descarta: exagerada, del rival, otro tema, copia del dato",
  "Objeción: responde a la propuesta y está en el texto",
 ],
 "lesson": (
  "<h3>Idea central</h3><p>Un texto del final se lee como un mapa: dos autores, cada uno con tesis, datos y una garantía escondida. Si haces ese mapa primero, la mayoría de preguntas salen solas.</p>"
  "<h3>Ejemplo: tareas en primaria</h3><div class=\"tbl\"><table><tr><th></th><th>Herrera</th><th>Valdivia</th></tr>"
  "<tr><td>Tesis</td><td>Eliminar las tareas en primaria</td><td>Mantenerlas, limitadas a 20 minutos</td></tr>"
  "<tr><td>Datos</td><td>Casi no mejoran el rendimiento · quitan juego y descanso · desventaja sin ayuda de padres</td><td>Enseñan hábitos y responsabilidad para secundaria</td></tr>"
  "<tr><td>Garantía</td><td>Si una actividad casi no ayuda y quita tiempo a otras necesarias, conviene eliminarla</td><td>Si una práctica forma hábitos necesarios después, conviene mantenerla aunque se reduzca</td></tr></table></div>"
  "<h3>Lo que queda sin responder</h3><p>Valdivia no discute que las tareas casi no mejoren el rendimiento: cambia el criterio (hábitos). Detectar qué punto del otro <strong>no se responde</strong> es una pregunta típica de reconstrucción.</p>"
 ),
 "ex": [
  exc("s15g1", 1, "Desarma el debate de las tareas",
      TAREAS + "<p>Clasifica cada idea del texto.</p>",
      {"t": "cls", "p": "Toca el papel de cada idea.", "cats": ["Tesis", "Dato o razón", "Objeción", "Propuesta alternativa"], "items": [
        {"x": "Eliminar las tareas escolares en primaria.", "c": 0},
        {"x": "A esa edad, las tareas casi no mejoran el rendimiento.", "c": 1},
        {"x": "Los niños cuyos padres no pueden ayudarlos quedan en desventaja.", "c": 1},
        {"x": "Las tareas breves enseñan hábitos de estudio que serán indispensables en secundaria.", "c": 2, "e": "Es la razón de Valdivia <b>contra</b> la propuesta de Herrera."},
        {"x": "Limitar las tareas a veinte minutos diarios.", "c": 3},
      ]},
      ["La tesis de Herrera es eliminar las tareas; sus razones son el poco efecto en el rendimiento, el tiempo de juego que quitan y la desventaja de algunos niños.",
       "Valdivia objeta con los hábitos de estudio y propone una alternativa intermedia: limitar en vez de eliminar."],
      "T · D · D · O · P", "«Sostiene que…» y «además» introducen razones.", [["tesis", "datos"], ["refutacion"]]),
  ex("s15g2", 1, "Garantía de Herrera",
     TAREAS + "<p>¿Qué garantía sostiene la propuesta de Herrera?</p>",
     ["Si una actividad casi no mejora el aprendizaje y quita tiempo a otras necesarias, conviene eliminarla.",
      "Si un niño juega más, siempre aprende más que estudiando.",
      "Si una tarea dura veinte minutos, es adecuada para primaria.",
      "Si los padres ayudan con las tareas, los niños sacan las mejores notas del salón."],
     ["Dato: las tareas casi no mejoran el rendimiento y quitan juego y descanso. Tesis: eliminarlas.",
      "La regla que los une es la primera. La segunda exagera (Herrera no dice que jugar sea mejor que estudiar); la tercera es de Valdivia; la cuarta agrega una consecuencia que nadie menciona."],
     "La primera", "Sube el dato y la tesis a una regla.", [["datos"], ["garantia"]]),
  ex("s15g3", 2, "Garantía de Valdivia",
     TAREAS + "<p>¿Qué garantía está detrás de la propuesta de Valdivia?</p>",
     ["Si una práctica forma hábitos necesarios para etapas posteriores, conviene mantenerla aunque se reduzca.",
      "Si una actividad quita tiempo de descanso, debe eliminarse.",
      "Si los padres no pueden ayudar, el colegio debe dejar más tareas.",
      "Si un niño hace tareas, tendrá éxito profesional."],
     ["Valdivia parte de que las tareas forman hábitos para secundaria y concluye que deben quedarse, pero limitadas.",
      "La regla: lo que forma hábitos futuros se mantiene, aunque se reduzca. La segunda es la lógica de Herrera; la tercera no está en el texto; la cuarta exagera hasta el éxito profesional."],
     "La primera", "Incluye el «aunque se reduzca».", [["datos"], ["garantia"]]),
  ex("s15g4", 2, "¿Qué hace Valdivia?",
     TAREAS + "<p>¿Cómo responde Valdivia a la propuesta de Herrera?</p>",
     ["Cambia el criterio (hábitos en vez de rendimiento) y propone limitar las tareas en lugar de eliminarlas.",
      "Niega que las tareas quiten tiempo de juego y descanso.",
      "Ataca a Herrera por no tener hijos en edad escolar.",
      "Repite el argumento de Herrera con otras palabras."],
     ["Valdivia no niega los datos de Herrera: no discute el rendimiento ni el tiempo de juego.",
      "Su respuesta introduce otro criterio (hábitos) y una salida intermedia. No hay ataque personal ni repetición."],
     "Cambia el criterio y propone una alternativa", "¿Niega algún dato de Herrera?", [["refutacion"], ["refutacion", "tesis"]]),
  exc("s15g5", 1, "Lupa: el celular en el colegio",
      CELU + "<p>Ubica cada pieza en el modelo de Toulmin. La garantía no está escrita: es la regla reconstruida.</p>",
      {"t": "cls", "p": "Toca el elemento de cada frase.", "cats": ["Tesis", "Dato", "Garantía", "Objeción"], "items": [
        {"x": "Prohibir el celular durante toda la jornada escolar en secundaria.", "c": 0},
        {"x": "Las peleas por fotos y videos se iniciaron casi siempre en el recreo con el celular.", "c": 1},
        {"x": "Si una herramienta provoca distracción y conflictos en el colegio, conviene retirarla de la jornada.", "c": 2, "e": "No está en el texto: es la regla que <b>tú</b> reconstruyes para unir los datos de Ríos con su tesis."},
        {"x": "El celular puede ser una herramienta de aprendizaje si el profesor lo integra a la clase.", "c": 3},
        {"x": "Muchos padres necesitan comunicarse con sus hijos al salir.", "c": 3},
      ]},
      ["Ríos: tesis (prohibir en toda la jornada) y datos (notificaciones, peleas en el recreo).",
       "La garantía es la regla general implícita; Montes objeta con el uso pedagógico y la comunicación con los padres."],
      "T · D · G · O · O", "La garantía es la única frase con «Si…, entonces…».", [["tesis", "datos"], ["garantia", "refutacion"]]),
  ex("s15g6", 3, "Lo que Montes no responde",
     CELU + "<p>¿Qué punto del argumento de Ríos queda <b>sin responder</b> en la propuesta de Montes?</p>",
     ["Que las peleas por fotos y videos empiezan en el recreo, justo cuando Montes permitiría el celular.",
      "Que las notificaciones interrumpen la atención en clase.",
      "Que el celular puede servir para aprender.",
      "Que los padres necesitan comunicarse con sus hijos."],
     ["Montes sí responde a las notificaciones: propone guardar el celular durante las clases. Las otras dos alternativas son ideas de Montes, no de Ríos.",
      "Pero permitirlo en el recreo deja intacto el dato de las peleas, que empiezan justo ahí. Ese es el flanco débil de su propuesta."],
     "Las peleas en el recreo", "Compara cada dato de Ríos con la propuesta de Montes.", [["datos", "refutacion"], ["refutacion"]]),
 ],
}

# ================================================================ Tema 3 · evidencia
CUATRO = lect(
    "Por un lado, Navarro propone que las empresas adopten la semana laboral de cuatro días sin reducir sueldos. Sostiene que los "
    "trabajadores descansados rinden más por hora y que, por eso, la producción no caería. Por otro lado, Gálvez advierte que muchos "
    "negocios, como restaurantes y clínicas, necesitan atender todos los días, y que cubrir el quinto día obligaría a contratar más "
    "personal, lo que subiría los costos.")
AZUCAR = lect(
    "Por un lado, Paz defiende subir el impuesto a las bebidas azucaradas, pues el sobrepeso infantil ha crecido en el país y estas "
    "bebidas son una de las principales fuentes de azúcar en la dieta de los niños; si su precio sube, se comprarán menos. Por otro "
    "lado, Vela sostiene que el impuesto golpea más a las familias pobres, que gastan una mayor parte de sus ingresos en alimentos, y "
    "que los consumidores simplemente cambiarán a otros productos dulces, como golosinas o jugos envasados, sin reducir el azúcar "
    "que consumen.")

FDN = ["Fortalece a Navarro", "Debilita a Navarro", "No importa"]
FDV = ["Fortalece a Vela", "Debilita a Vela", "No importa"]

T3 = {
 "id": "s15evi",
 "name": "Sem. 15 · Evidencia: ¿fortalece, debilita o no importa?",
 "teo": (
  "<h4>En una frase</h4><p>Una evidencia <strong>debilita</strong> una postura si rompe su dato o su garantía, la <strong>fortalece</strong> si los confirma y <strong>no importa</strong> si es verdadera pero habla de otra cosa.</p>"
  "<h4>Método en tres pasos</h4><ol><li><b>¿De quién?</b> Fíjate qué postura te piden fortalecer o debilitar.</li><li><b>¿En qué se apoya?</b> Ubica su dato y reconstruye su garantía.</li><li><b>¿Qué toca la alternativa?</b> Compara cada evidencia con ese dato y esa garantía.</li></ol>"
  "<div class=\"tbl\"><table><tr><th>La evidencia…</th><th>Efecto</th></tr>"
  "<tr><td>contradice el dato del autor</td><td>Debilita</td></tr>"
  "<tr><td>muestra que la regla (garantía) no se cumple</td><td>Debilita</td></tr>"
  "<tr><td>confirma el dato o la regla</td><td>Fortalece</td></tr>"
  "<tr><td>apoya la objeción del rival</td><td>Debilita al autor</td></tr>"
  "<tr><td>habla de otro tema, aunque sea cierto</td><td>No importa</td></tr></table></div>"
  "<div class=\"err\"><b>La trampa más común:</b> te piden <em>debilitar</em> a X y una alternativa repite lo que X dice con cifras «técnicas». Eso lo <em>fortalece</em>. Pasó en el vistazo: «un instructor de quechua por cada 42» apoya a García Ponce.</div>"
 ),
 "form": [
  "Debilita: contradice el dato o rompe la garantía",
  "Fortalece: confirma el dato o la regla",
  "Apoyar al rival = debilitar al autor",
  "No importa: verdadero, pero de otro tema",
  "Trampa: cifras que repiten lo que dice el autor",
 ],
 "lesson": (
  "<h3>Idea central</h3><p>La pregunta de evidencia es la más tramposa del final porque <strong>todas las alternativas suenan a datos serios</strong>. No elijas por la fuente ni por la cifra: elige por <em>qué parte del argumento toca</em>.</p>"
  "<h3>Ejemplo: semana de cuatro días</h3><p>Navarro se apoya en una garantía: <em>si los trabajadores descansan más, rinden más por hora</em>, y por eso la producción no cae.</p>"
  "<ul><li>«En las empresas que la probaron, la producción se mantuvo» → confirma la garantía: <b>fortalece</b>.</li>"
  "<li>«En una prueba con fábricas, la producción cayó en proporción a las horas» → la regla falló: <b>debilita</b>.</li>"
  "<li>«Los restaurantes tuvieron que contratar más personal» → apoya la objeción de Gálvez: <b>debilita</b> a Navarro.</li>"
  "<li>«La idea se propuso hace décadas» → no toca nada: <b>no importa</b>.</li></ul>"
  "<div class=\"ej\"><b>Atajo:</b> antes de leer las alternativas, completa «X tendría problemas si se descubriera que…». La alternativa que encaje con eso es la que debilita.</div>"
 ),
 "ex": [
  exc("s15v1", 1, "Semana de cuatro días: clasifica la evidencia",
      CUATRO + "<p>¿Qué efecto tiene cada hallazgo sobre la postura de Navarro?</p>",
      {"t": "cls", "p": "Toca el efecto de cada evidencia.", "cats": FDN, "items": [
        {"x": "En empresas que probaron la semana de cuatro días, la producción por trabajador se mantuvo o subió.", "c": 0},
        {"x": "En una prueba con fábricas, la producción cayó en proporción a las horas reducidas.", "c": 1},
        {"x": "Los trabajadores con más descanso cometen menos errores por cansancio.", "c": 0, "e": "Apoya la garantía: descansados rinden más."},
        {"x": "En restaurantes que aplicaron la medida, fue necesario contratar más personal para cubrir el quinto día.", "c": 1, "e": "Confirma la objeción de Gálvez, así que debilita a Navarro."},
        {"x": "La semana de cuatro días se propuso por primera vez hace varias décadas.", "c": 2},
        {"x": "Muchas personas usan el día libre para viajar.", "c": 2},
      ]},
      ["La postura de Navarro descansa en una regla: descansados rinden más por hora, así que la producción no cae.",
       "Lo que confirma esa regla la fortalece; lo que muestra que la producción cae, o que la objeción de Gálvez se cumple, la debilita. La antigüedad de la idea o los viajes no tocan el argumento."],
      "F · D · F · D · N · N", "¿Toca la producción o los costos?", [["garantia"], ["evidencia"]]),
  ex("s15v2", 2, "Debilitar a Gálvez",
     CUATRO + "<p>¿Qué evidencia debilitaría el argumento de Gálvez?</p>",
     ["En clínicas que adoptaron la medida, se organizaron turnos rotativos y se atendió los cinco días sin contratar más personal.",
      "Los trabajadores descansados rinden más por hora.",
      "Los restaurantes tienen más clientes los fines de semana.",
      "La semana de cuatro días es muy popular en redes sociales."],
     ["Gálvez se apoya en que cubrir el quinto día obliga a contratar más personal y sube los costos.",
      "Los turnos rotativos sin contratar más rompen esa premisa: debilita. La segunda es la razón de Navarro, pero no responde al problema de cobertura; la tercera apoya a Gálvez; la popularidad no importa."],
     "Turnos rotativos sin más personal", "¿En qué se apoya Gálvez?", [["datos"], ["evidencia"]]),
  exc("s15v3", 2, "Impuesto al azúcar: clasifica la evidencia",
      AZUCAR + "<p>¿Qué efecto tiene cada hallazgo sobre la postura de <b>Vela</b>?</p>",
      {"t": "cls", "p": "Toca el efecto de cada evidencia.", "cats": FDV, "items": [
        {"x": "Tras el impuesto, las ventas de golosinas y jugos envasados subieron casi lo mismo que bajaron las de gaseosas.", "c": 0},
        {"x": "Tras el impuesto, el consumo total de azúcar de los hogares bajó.", "c": 1},
        {"x": "Las familias de menores ingresos destinan una mayor proporción de su gasto a alimentos y bebidas.", "c": 0},
        {"x": "Lo recaudado se usó para dar agua potable gratuita en colegios de zonas pobres.", "c": 1, "e": "Compensa a las familias pobres: le quita fuerza a la objeción de que el impuesto las golpea más."},
        {"x": "Las gaseosas se venden en botellas de distintos tamaños.", "c": 2},
      ]},
      ["Vela tiene dos razones: el impuesto golpea más a los pobres y la gente solo cambia de producto dulce.",
       "Confirmar el cambio de producto o el mayor gasto relativo de los pobres la fortalece; que baje el azúcar total o que lo recaudado compense a los pobres la debilita. El tamaño de las botellas no importa."],
      "F · D · F · D · N", "Vela tiene dos razones: ubica cuál toca cada una.", [["datos"], ["evidencia"]]),
  ex("s15v4", 2, "Romper la garantía de Paz",
     AZUCAR + "<p>Paz supone que «si el precio sube, se comprarán menos bebidas». ¿Qué evidencia debilitaría directamente esa garantía?</p>",
     ["En el país, cuando subió el precio de las gaseosas, las ventas casi no cambiaron.",
      "El sobrepeso infantil creció en los últimos diez años.",
      "Muchos niños consumen bebidas azucaradas en el colegio.",
      "Las bebidas sin azúcar también se venden en botellas de plástico."],
     ["La garantía conecta precio con compra: más caro → se compra menos.",
      "Si el precio subió y las ventas no cambiaron, la regla falla. El sobrepeso y el consumo escolar confirman el problema (fortalecen a Paz); las botellas no tocan nada."],
     "Las ventas no cambiaron", "Busca precio y compras.", [["garantia"], ["evidencia"]]),
  ex("s15v5", 2, "El error de un compañero",
     AZUCAR + "<p>Un compañero responde: «Para debilitar a Paz elegí que el sobrepeso infantil creció un 20 % en cinco años». ¿Qué error comete?</p>",
     ["Ese hallazgo coincide con el dato de Paz: lo fortalece en lugar de debilitarlo.",
      "Ninguno: cualquier cifra sobre sobrepeso debilita a Paz.",
      "Ese hallazgo debilita a Vela, así que también debilita a Paz.",
      "Es una falacia de falso dilema."],
     ["Paz se apoya justamente en que el sobrepeso infantil ha crecido.",
      "Una cifra que lo confirma refuerza su dato. Es la trampa típica: la alternativa «seria» repite lo que dice el autor."],
     "Lo fortalece", "Compara la cifra con el dato de Paz.", [["datos"], ["evidencia"]]),
  ex("s15v6", 1, "¿Cuándo no importa?",
     "<p>En una pregunta de evidencia, ¿cuándo una alternativa <b>no importa</b> para la postura evaluada?</p>",
     ["Cuando puede ser verdadera, pero no toca ni los datos ni la garantía de esa postura.",
      "Cuando viene de una institución poco conocida.",
      "Cuando incluye una cifra.",
      "Cuando apoya al otro autor."],
     ["El efecto de una evidencia depende de qué parte del argumento toca, no de la fuente ni de si trae números.",
      "Si apoya al otro autor, sí importa: debilita a la postura evaluada."],
     "Cuando no toca datos ni garantía", "No es la fuente: es el contenido.", [["evidencia"], ["evidencia", "refutacion"]]),
 ],
}

# ================================================================ Tema 4 · falacia hipotética
FAL5 = ["Falso dilema", "Hombre de paja", "Ad hóminem", "Generalización apresurada", "Falsa causa"]

T4 = {
 "id": "s15fal",
 "name": "Sem. 15 · Falacia hipotética: «Si X dijera…»",
 "teo": (
  "<h4>En una frase</h4><p>En el final la falacia llega como una frase inventada que «diría» uno de los autores. Tu trabajo es reconocer su <strong>forma</strong>.</p>"
  "<h4>Las cinco falacias por su forma</h4><div class=\"tbl\"><table><tr><th>Falacia</th><th>Forma de la frase</th><th>Ejemplo</th></tr>"
  "<tr><td><b>Falso dilema</b></td><td>«O A o B», como si no hubiera más opciones</td><td>O quechua obligatorio o despreciamos el pasado</td></tr>"
  "<tr><td><b>Hombre de paja</b></td><td>Deforma o exagera lo que dijo el otro y ataca esa versión</td><td>Carrillo quiere que dejemos el castellano</td></tr>"
  "<tr><td><b>Ad hóminem</b></td><td>Ataca a la persona (interés, origen, pasado), no a su argumento</td><td>No habla quechua, así que no puede opinar</td></tr>"
  "<tr><td><b>Generalización apresurada</b></td><td>Pocos casos → «todos» o «siempre»</td><td>A mis tres amigos no les gustó → a nadie le gusta</td></tr>"
  "<tr><td><b>Falsa causa</b></td><td>Después de / al mismo tiempo → «por eso»</td><td>Desde que se enseña, subió el turismo → lo causó</td></tr></table></div>"
  "<h4>Pares que se confunden</h4><ul><li><b>Paja vs. ad hóminem:</b> ¿habla de lo que el otro <em>dice</em> (deformado) o de <em>quién es</em>?</li>"
  "<li><b>Falso dilema vs. falsa causa:</b> «o… o…» frente a «desde que… por eso».</li>"
  "<li><b>Generalización vs. falsa causa:</b> muestra pequeña frente a relación causa-efecto sin pruebas.</li></ul>"
  "<div class=\"err\"><b>No todo es falacia:</b> reconocer un punto del rival y objetar otro (como hace Saavedra) es argumentar bien.</div>"
 ),
 "form": [
  "O… o… (sin punto medio) → falso dilema",
  "Deforma lo que dijo el otro → hombre de paja",
  "Ataca a la persona → ad hóminem",
  "Pocos casos → todos → generalización apresurada",
  "Después de → por eso → falsa causa",
 ],
 "lesson": (
  "<h3>Idea central</h3><p>Las cinco falacias de la EC2 vuelven al final, pero dentro de los debates. La pregunta casi siempre empieza con «Si X planteara…» o «Si X dijera…».</p>"
  "<h3>Prueba rápida</h3><ol><li>¿Hay un «o… o…»? → <b>falso dilema</b>.</li><li>¿Atribuye al otro algo que no dijo? → <b>hombre de paja</b>.</li><li>¿Habla de la persona? → <b>ad hóminem</b>.</li><li>¿Salta de unos pocos casos a todos? → <b>generalización</b>.</li><li>¿Dice que algo causó otra cosa solo porque vino antes o al mismo tiempo? → <b>falsa causa</b>.</li></ol>"
  "<div class=\"ej\">«Lozano quiere que Lima prohíba las bicicletas»: Lozano solo se opone a quitar carriles a los autos. Exagerar su postura para atacarla es un <b>hombre de paja</b>.</div>"
 ),
 "ex": [
  exc("s15f1", 1, "Las cinco en el debate del quechua",
      "<p>Imagina frases que alguien podría decir en el debate sobre el quechua. Clasifica cada una.</p>",
      {"t": "cls", "p": "Toca la falacia de cada frase.", "cats": FAL5, "items": [
        {"x": "«O aprobamos el quechua obligatorio o la lengua desaparecerá en una generación».", "c": 0},
        {"x": "«Carrillo quiere obligar a todos los peruanos a abandonar el castellano».", "c": 1},
        {"x": "«García Ponce ni siquiera habla quechua, así que su opinión no vale».", "c": 2},
        {"x": "«En el colegio de mi primo enseñaron quechua y a nadie le gustó: los peruanos rechazan aprenderlo».", "c": 3},
        {"x": "«Desde que algunos colegios enseñan quechua subió el turismo en Cusco: el quechua atrae turistas».", "c": 4},
      ]},
      ["«O… o…» es falso dilema; atribuir a Carrillo algo que no dijo es hombre de paja; descalificar a García Ponce por no hablar quechua es ad hóminem.",
       "Un colegio → todos los peruanos es generalización; «desde que… por eso» sin descartar otras causas es falsa causa."],
      "FD · HP · AH · GA · FC", "Usa la prueba rápida.", [["fdilema", "hpaja", "adhom"], ["genap", "fcausa"]]),
  ex("s15f2", 1, "Lozano y las bicicletas",
     "<p>En el debate sobre ciclovías, Lozano se opone a quitar un carril a los autos. Si Torres dijera: «Lozano quiere que Lima prohíba las bicicletas», ¿qué falacia cometería?</p>",
     ["Hombre de paja", "Ad hóminem", "Falso dilema", "Falsa causa"],
     ["Lozano no propone prohibir bicicletas: solo rechaza quitar carriles.",
      "Torres exagera la postura del rival para atacarla más fácil: hombre de paja. No habla de quién es Lozano, así que no es ad hóminem."],
     "Hombre de paja", "¿Lozano dijo eso?", [["hpaja"], ["hpaja", "adhom"]]),
  ex("s15f3", 1, "Paz contra Vela",
     "<p>En el debate sobre el impuesto a las bebidas azucaradas, si Paz dijera: «Vela trabajó para una empresa de gaseosas, así que sus argumentos no valen nada», ¿qué falacia cometería?</p>",
     ["Ad hóminem", "Hombre de paja", "Generalización apresurada", "Falso dilema"],
     ["Paz no responde a lo que dice Vela (que golpea a los pobres, que la gente cambia de producto).",
      "Descalifica a Vela por su pasado laboral: ataca a la persona, no al argumento. Es ad hóminem."],
     "Ad hóminem", "¿Habla del argumento o de la persona?", [["adhom"], ["adhom"]]),
  ex("s15f4", 2, "Bajó el sobrepeso",
     "<p>Si Paz dijera: «En el año en que se aprobó el impuesto también bajó el sobrepeso infantil; está claro que el impuesto lo logró», ¿qué falacia cometería?</p>",
     ["Falsa causa", "Generalización apresurada", "Falso dilema", "Ad hóminem"],
     ["Que dos cosas pasen el mismo año no prueba que una cause la otra.",
      "Pudo influir otra cosa (programas escolares, cambios de dieta). Concluir causa solo por coincidencia en el tiempo es falsa causa."],
     "Falsa causa", "¿Coincidencia o causa probada?", [["fcausa"], ["fcausa"]]),
  ex("s15f5", 1, "Mi amiga trabaja cuatro días",
     "<p>Si Navarro dijera: «Mi amiga trabaja cuatro días a la semana y está feliz; la medida funcionará en todas las empresas», ¿qué falacia cometería?</p>",
     ["Generalización apresurada", "Falsa causa", "Hombre de paja", "Falso dilema"],
     ["Un solo caso (una amiga) no basta.",
      "Saltar de ese caso a «todas las empresas» es generalización apresurada."],
     "Generalización apresurada", "¿Cuántos casos hay?", [["genap"], ["genap"]]),
  ex("s15f6", 1, "Redes a los 16",
     "<p>Si Quispe dijera: «O prohibimos las redes sociales a los menores de 16, o aceptamos que toda una generación quede enganchada», ¿qué falacia cometería?</p>",
     ["Falso dilema", "Generalización apresurada", "Falsa causa", "Ad hóminem"],
     ["La frase presenta solo dos salidas.",
      "Hay otras opciones, como la educación digital o los controles parentales que propone Saavedra. Es un falso dilema."],
     "Falso dilema", "«O… o…»", [["fdilema"], ["fdilema"]]),
  ex("s15f7", 2, "Niños flojos",
     "<p>En el debate sobre tareas, si Valdivia dijera: «Herrera quiere niños flojos que nunca aprendan a estudiar», ¿qué falacia cometería?</p>",
     ["Hombre de paja", "Ad hóminem", "Falso dilema", "Generalización apresurada"],
     ["Herrera propone eliminar las tareas por su poco efecto en el rendimiento, no que los niños no estudien nunca.",
      "Valdivia deforma esa postura para atacarla: hombre de paja. No descalifica a Herrera como persona, así que no es ad hóminem."],
     "Hombre de paja", "¿Ataca lo que dijo Herrera (deformado) o a Herrera?", [["hpaja"], ["hpaja", "adhom"]]),
  ex("s15f8", 2, "¿Cuál no es falacia?",
     "<p>¿Cuál de estas intervenciones <b>no</b> contiene una falacia?</p>",
     ["Saavedra reconoce que las redes retienen la atención, pero sostiene que la prohibición no podría aplicarse porque los menores mentirían sobre su edad.",
      "Quispe dice que Saavedra defiende las redes porque tiene acciones en una empresa tecnológica.",
      "Saavedra dice que Quispe quiere encerrar a los adolescentes sin internet.",
      "Quispe dice que dos sobrinos suyos dejaron de dormir por las redes, así que todos los adolescentes están enganchados."],
     ["La segunda es ad hóminem, la tercera hombre de paja y la cuarta generalización apresurada.",
      "La primera concede un punto y objeta la viabilidad de la medida con una razón: es una refutación legítima."],
     "La de Saavedra que concede y objeta", "Una de ellas responde al argumento sin deformarlo.", [["adhom", "hpaja", "genap"], ["refutacion"]]),
 ],
}

NUEVOS = [T1, T2, T3, T4]

# ================================================================ Simulacro · 7 textos, 25 preguntas
S1 = lect(
    "Por un lado, Paredes sostiene que el voto debe seguir siendo obligatorio en el Perú, pues la obligación hace que participen "
    "también los sectores que suelen desconfiar de la política y, así, las autoridades elegidas representan a toda la población y no "
    "solo a los más interesados. Por otro lado, Salinas opina que obligar a votar no produce ciudadanos comprometidos, sino votos "
    "desinformados: quien vota solo para evitar la multa elige al azar o al candidato que más suena. Por ello, propone el voto "
    "voluntario acompañado de campañas de educación cívica. Así, según Salinas, votarían menos personas, pero mejor informadas.")
S2 = lect(
    "Por un lado, Morales considera que las universidades deben permitir la IA generativa en los trabajos escritos, siempre que el "
    "estudiante declare cómo la usó. Argumenta que los profesionales ya trabajan con estas herramientas y que la universidad debe "
    "formar para el mundo real; además, señala que prohibirlas es inútil, porque los detectores de texto generado se equivocan con "
    "frecuencia. Por otro lado, Cárdenas sostiene que la IA debe prohibirse en las evaluaciones de los primeros ciclos. A su juicio, "
    "escribir es una forma de pensar: quien delega la redacción antes de aprender a organizar sus ideas no desarrolla esa habilidad. "
    "Admite que la IA puede ser útil más adelante, cuando el estudiante ya domina lo básico.")
S3 = lect(
    "Por un lado, Ramírez defiende el uniforme escolar obligatorio porque reduce las diferencias visibles entre estudiantes de "
    "distintos ingresos y, con ello, las burlas por la ropa; además, libra a las familias de la presión de comprar ropa de moda. Por "
    "otro lado, Ugarte cree que el uniforme debería ser opcional. Sostiene que vestirse es una forma de expresión que los adolescentes "
    "tienen derecho a ejercer y que el uniforme no elimina las diferencias económicas: estas se trasladan a las zapatillas, las "
    "mochilas y los celulares.")
S4 = lect(
    "Por un lado, Torres propone convertir un carril de las avenidas principales de Lima en ciclovía protegida. Argumenta que muchos "
    "viajes en la ciudad son cortos, de menos de cinco kilómetros, y que una bicicleta los cubre en el mismo tiempo que un auto en "
    "hora punta; si se ofrece una vía segura, parte de los conductores dejará el auto y bajará la congestión. Por otro lado, Lozano "
    "sostiene que quitar carriles a los autos empeorará el tráfico, porque la misma cantidad de vehículos tendrá menos espacio. "
    "Además, recuerda que muchos limeños viven a más de diez kilómetros de su trabajo y que la humedad y la contaminación desaniman "
    "a pedalear.")
S5 = lect(
    "Por un lado, Huamán sostiene que el Estado debe prohibir los envases de plástico de un solo uso, como vasos, cubiertos y "
    "tecnopor, pues gran parte termina en ríos y en el mar, donde tardan siglos en degradarse y dañan la fauna. Señala que las "
    "campañas de reciclaje voluntario no han bastado. Por otro lado, Benavides opina que la prohibición afectaría a miles de "
    "pequeños negocios de comida, que dependen de envases baratos, y propone, en cambio, un impuesto gradual a esos envases con "
    "incentivos para las alternativas reutilizables.")
S6 = lect(
    "Por un lado, Quispe considera que el Estado debe prohibir que los menores de 16 años abran cuentas en redes sociales. Argumenta "
    "que estas plataformas están diseñadas para retener la atención el mayor tiempo posible y que los adolescentes, cuyo control de "
    "impulsos aún está en desarrollo, son especialmente vulnerables a ese diseño. Por otro lado, Saavedra sostiene que la prohibición "
    "sería imposible de aplicar, porque los menores mentirían sobre su edad, y que además los dejaría sin herramientas para "
    "comunicarse y aprender. Propone, en su lugar, educación digital en los colegios y controles parentales.")
S7 = lect(
    "Por un lado, Castro propone que el transporte público sea gratuito para todos los estudiantes universitarios. Afirma que muchos "
    "estudiantes de bajos recursos gastan una parte importante de su presupuesto en pasajes y que ese gasto los empuja a faltar o a "
    "abandonar sus estudios. Por otro lado, Rivas considera que la medida es injusta, porque la pagarían todos los contribuyentes, "
    "incluidos trabajadores que ganan menos que muchos universitarios. Sugiere, en cambio, focalizar el beneficio en los estudiantes "
    "con necesidad económica comprobada.")

def P(txt, preg):
    return txt + "<p>" + preg + "</p>"

SIM = [
 # ---- Texto 1 · voto obligatorio
 ("Texto 1 · Garantía", ex("sf01", 2, "Voto · garantía de Paredes", P(S1, "¿Qué garantía sostiene el argumento de Paredes?"),
   ["Si participan más sectores de la población, las autoridades elegidas representan mejor a toda la población.",
    "Si una ley es obligatoria, todos la cumplen con entusiasmo.",
    "Si hay una multa, los ciudadanos se informan más sobre los candidatos.",
    "Si la participación es alta, el país elige siempre a los mejores candidatos."],
   ["Dato: la obligación hace votar a sectores que desconfían de la política. Tesis: mantener el voto obligatorio para que las autoridades representen a todos.",
    "La regla que los une: más participación → mejor representación. «Con entusiasmo» y «siempre a los mejores» exageran; lo de informarse por la multa contradice a Salinas y no es de Paredes."],
   "Más participación → mejor representación", "Une la participación con la representación.", [["datos", "tesis"], ["garantia"]])),
 ("Texto 1 · Objeción", ex("sf02", 1, "Voto · objeción de Salinas", P(S1, "¿Qué objeción plantea Salinas contra el voto obligatorio?"),
   ["Produce votos desinformados de personas que solo quieren evitar la multa.",
    "Las multas electorales son demasiado caras para los más pobres.",
    "La participación electoral en el Perú es muy baja.",
    "Los partidos políticos no presentan planes de gobierno."],
   ["La objeción tiene que estar en el texto: Salinas dice que quien vota para evitar la multa elige al azar.",
    "El costo de la multa y los planes de gobierno no aparecen; la participación baja ni siquiera se menciona."],
   "Votos desinformados", "Búscala en el texto.", [["refutacion"], ["refutacion"]])),
 ("Texto 1 · Evidencia", ex("sf03", 3, "Voto · debilitar a Salinas", P(S1, "¿Qué evidencia debilitaría la posición de Salinas?"),
   ["En países que pasaron al voto voluntario, quienes siguieron votando no estaban mejor informados que antes del cambio.",
    "Muchos votantes deciden su voto en la última semana de campaña.",
    "En varios países con voto voluntario, la participación es menor que con voto obligatorio.",
    "El monto de la multa electoral se actualiza cada año."],
   ["Salinas promete que, con voto voluntario, votarían menos pero <em>mejor informados</em>.",
    "Si los que siguieron votando no estaban mejor informados, su garantía falla: debilita. Decidir a última hora apoya su idea de voto desinformado; la menor participación él mismo la acepta; la multa anual no importa."],
   "Los votantes no estaban mejor informados", "¿Qué promete Salinas?", [["garantia"], ["evidencia"]])),
 ("Texto 1 · Falacia", ex("sf04", 1, "Voto · falacia", P(S1, "Si Paredes dijera: «Salinas propone el voto voluntario porque en el fondo quiere que solo vote la élite», ¿qué falacia cometería?"),
   ["Hombre de paja", "Falsa causa", "Falso dilema", "Generalización apresurada"],
   ["Salinas propone voto voluntario con educación cívica para tener votos informados; nunca dice que solo deba votar la élite.",
    "Paredes le atribuye una postura deformada para atacarla: hombre de paja."],
   "Hombre de paja", "¿Salinas dijo eso?", [["hpaja"], ["hpaja"]])),
 # ---- Texto 2 · IA en la universidad
 ("Texto 2 · Garantía", ex("sf05", 2, "IA · garantía de Morales", P(S2, "Cuando Morales dice que la universidad debe formar para el mundo real, ¿qué garantía usa?"),
   ["Si una herramienta se usa en el ejercicio profesional, la universidad debe enseñar a usarla.",
    "Si una herramienta es nueva, es mejor que las anteriores.",
    "Si los detectores se equivocan, los estudiantes siempre hacen trampa.",
    "Si el estudiante declara su uso, el trabajo es completamente original."],
   ["Dato: los profesionales ya trabajan con IA. Tesis: la universidad debe permitirla.",
    "La regla: lo que se usa en la profesión se debe enseñar. Las otras exageran («siempre», «completamente») o conectan ideas que Morales no conecta."],
   "Lo que se usa en la profesión, se enseña", "Une «los profesionales la usan» con «la universidad la debe permitir».", [["datos"], ["garantia"]])),
 ("Texto 2 · Tesis", ex("sf06", 2, "IA · alcance de Cárdenas", P(S2, "¿Qué idea del texto delimita el alcance de la tesis de Cárdenas?"),
   ["La prohibición se limita a las evaluaciones de los primeros ciclos.",
    "Escribir es una forma de pensar.",
    "Los detectores de texto generado se equivocan con frecuencia.",
    "Los profesionales ya trabajan con estas herramientas."],
   ["Una tesis bien delimitada dice dónde y cuándo vale. Cárdenas no pide prohibir la IA siempre: solo en las evaluaciones de los primeros ciclos.",
    "«Escribir es pensar» es su razón (garantía); los detectores y el uso profesional son ideas de Morales."],
   "Solo evaluaciones de primeros ciclos", "¿Dónde y cuándo vale su propuesta?", [["tesis"], ["tesis", "cualificador"]])),
 ("Texto 2 · Evidencia", ex("sf07", 2, "IA · fortalecer a Cárdenas", P(S2, "¿Qué evidencia fortalecería la posición de Cárdenas?"),
   ["En un experimento, los estudiantes de primer año que redactaron sin IA organizaron mejor sus ideas en una prueba posterior sin ayuda que quienes redactaron con IA.",
    "La mayoría de empresas pide manejo de IA en sus convocatorias.",
    "Los detectores de IA fallan en uno de cada cinco textos.",
    "Los estudiantes de últimos ciclos usan la IA más que los de primeros ciclos."],
   ["Cárdenas se apoya en que delegar la redacción temprano impide desarrollar la habilidad de organizar ideas.",
    "El experimento confirma justo eso: fortalece. Las empresas y los detectores apoyan a Morales; quién usa más IA no toca el argumento."],
   "El experimento de primer año", "¿En qué se apoya Cárdenas?", [["garantia"], ["evidencia"]])),
 ("Texto 2 · Falacia", ex("sf08", 1, "IA · falacia", P(S2, "Si Cárdenas dijera: «Mi sobrino usó IA para un ensayo y no supo explicar lo que había escrito; los universitarios que usan IA no entienden lo que entregan», ¿qué falacia cometería?"),
   ["Generalización apresurada", "Ad hóminem", "Falsa causa", "Hombre de paja"],
   ["Hay un solo caso: el sobrino.",
    "Pasar de ese caso a «los universitarios» es generalización apresurada."],
   "Generalización apresurada", "¿Cuántos casos?", [["genap"], ["genap"]])),
 # ---- Texto 3 · uniforme
 ("Texto 3 · Garantía", ex("sf09", 2, "Uniforme · garantía de Ramírez", P(S3, "¿Qué garantía hay detrás del argumento de Ramírez?"),
   ["Si las diferencias económicas son menos visibles en la ropa, hay menos burlas entre estudiantes.",
    "Si los estudiantes usan uniforme, aprenden más.",
    "Si una familia tiene pocos ingresos, no puede comprar uniforme.",
    "Si la ropa es de moda, es de mejor calidad."],
   ["Dato: el uniforme reduce las diferencias visibles. Conclusión: bajan las burlas, así que conviene el uniforme obligatorio.",
    "La regla: menos diferencias visibles → menos burlas. El aprendizaje, el costo para las familias pobres y la calidad de la ropa no forman parte de su argumento."],
   "Menos diferencias visibles → menos burlas", "Une ropa igual con burlas.", [["datos"], ["garantia"]])),
 ("Texto 3 · Objeción", ex("sf10", 3, "Uniforme · objeción directa", P(S3, "¿Qué objeción de Ugarte ataca <b>directamente</b> la razón de Ramírez de que el uniforme reduce las diferencias visibles?"),
   ["Las diferencias económicas se trasladan a las zapatillas, las mochilas y los celulares.",
    "Vestirse es una forma de expresión que los adolescentes tienen derecho a ejercer.",
    "El uniforme mejora la disciplina en el aula.",
    "Los profesores no controlan si los alumnos llevan el uniforme completo."],
   ["Las dos primeras son objeciones de Ugarte, pero solo la primera responde a «el uniforme reduce las diferencias visibles»: dice que las diferencias siguen, solo que en otros objetos.",
    "La de la expresión es otra objeción (un derecho), no ataca esa razón. La disciplina y el control no aparecen en el texto."],
   "Las diferencias se trasladan", "Hay dos objeciones de Ugarte: ¿cuál responde a esa razón?", [["refutacion"], ["refutacion", "datos"]])),
 ("Texto 3 · Falacia", ex("sf11", 1, "Uniforme · falacia", P(S3, "Si Ramírez dijera: «Desde que nuestro colegio impuso el uniforme, subieron las notas de matemática; el uniforme mejora el rendimiento», ¿qué falacia cometería?"),
   ["Falsa causa", "Generalización apresurada", "Falso dilema", "Ad hóminem"],
   ["Que las notas suban después del uniforme no prueba que el uniforme las subiera.",
    "Pudo haber otras causas (otro profesor, otro método). «Desde que… por eso» es falsa causa."],
   "Falsa causa", "«Desde que…»", [["fcausa"], ["fcausa"]])),
 # ---- Texto 4 · ciclovías
 ("Texto 4 · Garantía", ex("sf12", 2, "Ciclovías · garantía de Torres", P(S4, "¿Qué garantía conecta los datos de Torres con su propuesta?"),
   ["Si existe una vía segura para recorridos cortos, parte de los conductores cambiará el auto por la bicicleta.",
    "Si un viaje es corto, siempre se hace caminando.",
    "Si hay contaminación, nadie usa la bicicleta.",
    "Si se construye una ciclovía, el tráfico desaparece por completo."],
   ["Datos: muchos viajes son cortos y la bicicleta tarda lo mismo. Tesis: la ciclovía reducirá la congestión.",
    "La regla: vía segura + viaje corto → algunos dejan el auto. «Desaparece por completo» exagera; lo de la contaminación es la objeción de Lozano, exagerada."],
   "Vía segura → algunos dejan el auto", "Fíjate en «parte de los conductores».", [["datos"], ["garantia"]])),
 ("Texto 4 · Datos", ex("sf13", 1, "Ciclovías · dato de Lozano", P(S4, "¿Qué dato usa Lozano para apoyar su posición?"),
   ["Muchos limeños viven a más de diez kilómetros de su trabajo.",
    "Muchos viajes en la ciudad son de menos de cinco kilómetros.",
    "Una bicicleta cubre un viaje corto en el mismo tiempo que un auto en hora punta.",
    "Las ciclovías protegidas reducen los accidentes de tránsito."],
   ["Lozano usa dos datos: la misma cantidad de autos en menos espacio, y las distancias largas, la humedad y la contaminación.",
    "Los viajes cortos y el tiempo de la bicicleta son datos de Torres; lo de los accidentes no está en el texto."],
   "Más de diez kilómetros", "¿Quién dice cada cosa?", [["datos"], ["datos"]])),
 ("Texto 4 · Evidencia", ex("sf14", 3, "Ciclovías · debilitar a Lozano", P(S4, "¿Qué evidencia debilitaría la posición de Lozano?"),
   ["En otras ciudades, tras convertir carriles en ciclovías, el tráfico total en esas avenidas no aumentó porque parte de los viajes pasó a la bicicleta y al transporte público.",
    "El número de autos en Lima crece cada año.",
    "En invierno, la humedad en Lima supera el 80 %.",
    "Las bicicletas eléctricas son más caras que las convencionales."],
   ["Lozano se apoya en que la misma cantidad de vehículos tendrá menos espacio, así que el tráfico empeorará.",
    "Si en otras ciudades el tráfico no aumentó porque bajó la cantidad de autos, su garantía falla: debilita. Más autos y la humedad lo fortalecen; el precio de las bicicletas eléctricas no importa."],
   "El tráfico no aumentó en otras ciudades", "Lozano supone que los autos serán los mismos.", [["garantia"], ["evidencia"]])),
 ("Texto 4 · Falacia", ex("sf15", 1, "Ciclovías · falacia", P(S4, "Si Lozano dijera: «Torres es ciclista aficionado, así que su propuesta solo busca su comodidad», ¿qué falacia cometería?"),
   ["Ad hóminem", "Hombre de paja", "Falso dilema", "Generalización apresurada"],
   ["Lozano no discute los datos de Torres (viajes cortos, tiempos).",
    "Lo descalifica por un rasgo personal (ser ciclista). Ataca a la persona: ad hóminem."],
   "Ad hóminem", "¿Habla de la propuesta o de Torres?", [["adhom"], ["adhom"]])),
 # ---- Texto 5 · plásticos
 ("Texto 5 · Objeción", ex("sf16", 1, "Plásticos · objeción de Benavides", P(S5, "¿Qué objeción plantea Benavides contra la propuesta de Huamán?"),
   ["La prohibición afectaría a los pequeños negocios de comida, que dependen de envases baratos.",
    "El plástico de un solo uso no daña la fauna marina.",
    "El reciclaje voluntario ya funciona bien.",
    "Los envases reutilizables contaminan más que los de un solo uso."],
   ["Benavides no niega el daño ambiental: objeta el efecto económico de la prohibición.",
    "Las demás alternativas le atribuyen ideas que no dice; el reciclaje voluntario que «no ha bastado» es dato de Huamán."],
   "Afecta a los pequeños negocios", "Benavides no niega el problema ambiental.", [["refutacion"], ["refutacion"]])),
 ("Texto 5 · Reconstrucción", ex("sf17", 3, "Plásticos · lo que comparten", P(S5, "¿Qué idea aceptan implícitamente <b>ambos</b> autores?"),
   ["Es deseable reducir el uso de envases de plástico de un solo uso.",
    "La prohibición total es la mejor medida.",
    "Los pequeños negocios no deberían pagar impuestos.",
    "El reciclaje voluntario es suficiente."],
   ["Huamán quiere prohibir y Benavides propone un impuesto con incentivos a lo reutilizable: discrepan en el <em>cómo</em>.",
    "Ambas medidas buscan lo mismo, menos plástico de un solo uso. La prohibición es solo de Huamán, Benavides sí propone un impuesto y nadie defiende el reciclaje voluntario."],
   "Reducir el plástico de un solo uso", "¿En qué discrepan: en el qué o en el cómo?", [["tesis"], ["garantia"]])),
 ("Texto 5 · Evidencia", ex("sf18", 2, "Plásticos · fortalecer a Huamán", P(S5, "¿Qué evidencia fortalecería la posición de Huamán frente a la propuesta de Benavides?"),
   ["En regiones que aplicaron solo un impuesto a esos envases, el consumo bajó poco y los residuos en las playas casi no cambiaron.",
    "Los envases reutilizables cuestan más al inicio.",
    "Muchos negocios de comida son familiares y tienen pocos ingresos.",
    "El tecnopor se fabricó por primera vez en el siglo XX."],
   ["Huamán quiere prohibir; Benavides propone un impuesto como alternativa.",
    "Si el impuesto solo funcionó poco, la alternativa de Benavides pierde fuerza y la prohibición gana: fortalece a Huamán. El costo de lo reutilizable y los negocios familiares apoyan a Benavides; la historia del tecnopor no importa."],
   "El impuesto funcionó poco", "Debilitar la alternativa del rival fortalece a Huamán.", [["refutacion"], ["evidencia"]])),
 # ---- Texto 6 · redes a los 16
 ("Texto 6 · Garantía", ex("sf19", 2, "Redes · garantía de Quispe", P(S6, "¿Qué garantía sostiene la propuesta de Quispe?"),
   ["Si un grupo es especialmente vulnerable a un producto diseñado para generar dependencia, el Estado debe protegerlo restringiendo su acceso.",
    "Si una plataforma es popular, es dañina para todos.",
    "Si los menores mienten sobre su edad, la ley no sirve.",
    "Si los padres usan controles parentales, los hijos no usan redes."],
   ["Datos: las redes están diseñadas para retener la atención y los adolescentes son más vulnerables. Tesis: el Estado debe prohibirles abrir cuentas.",
    "La regla une vulnerabilidad + diseño adictivo con restringir el acceso. La tercera es el argumento de Saavedra; las otras exageran o no están en el texto."],
   "Grupo vulnerable → restringir el acceso", "¿Qué hace que el dato lleve a prohibir?", [["datos"], ["garantia"]])),
 ("Texto 6 · Refutación", ex("sf20", 3, "Redes · tipo de objeción", P(S6, "Al decir que los menores mentirían sobre su edad, ¿qué hace Saavedra?"),
   ["Cuestiona que la medida pueda aplicarse en la práctica, sin negar el daño que describe Quispe.",
    "Niega que las redes sociales estén diseñadas para retener la atención.",
    "Ataca la credibilidad de Quispe como persona.",
    "Afirma que los adolescentes controlan bien sus impulsos."],
   ["Saavedra no discute los datos de Quispe (diseño adictivo, vulnerabilidad).",
    "Objeta la viabilidad: aunque el problema exista, la prohibición no funcionaría. Es una refutación legítima, no un ataque personal."],
   "Cuestiona la aplicación", "¿Niega algún dato de Quispe?", [["refutacion"], ["refutacion"]])),
 ("Texto 6 · Evidencia", ex("sf21", 3, "Redes · debilitar a Saavedra", P(S6, "¿Qué evidencia debilitaría la posición de Saavedra?"),
   ["En un país que exigió verificar la edad con documento, las cuentas de menores de 16 cayeron en más de la mitad en un año.",
    "Muchos adolescentes usan las redes para coordinar tareas escolares.",
    "En encuestas, muchos menores admiten haber mentido sobre su edad para abrir una cuenta.",
    "La mayoría de usuarios de redes sociales son adultos."],
   ["Saavedra sostiene que la prohibición es imposible de aplicar porque los menores mentirían.",
    "Si la verificación con documento redujo las cuentas a la mitad, sí se pudo aplicar: debilita. Las tareas y las mentiras admitidas lo apoyan; que la mayoría sean adultos no importa."],
   "La verificación funcionó", "¿Qué dice Saavedra que es imposible?", [["datos"], ["evidencia"]])),
 ("Texto 6 · Falacia", ex("sf22", 1, "Redes · falacia", P(S6, "Si Saavedra dijera: «O dejamos que los chicos usen las redes libremente, o los aislamos por completo del mundo», ¿qué falacia cometería?"),
   ["Falso dilema", "Falsa causa", "Hombre de paja", "Generalización apresurada"],
   ["La frase deja solo dos salidas extremas.",
    "Hay intermedias, como la educación digital y los controles que el propio Saavedra propone. Es un falso dilema."],
   "Falso dilema", "«O… o…»", [["fdilema"], ["fdilema"]])),
 # ---- Texto 7 · pasaje gratis
 ("Texto 7 · Tesis", ex("sf23", 1, "Pasaje · postura de Rivas", P(S7, "¿Cuál es la postura de Rivas?"),
   ["El beneficio debe darse solo a los estudiantes con necesidad económica comprobada, no a todos.",
    "El transporte público debe ser gratuito para todos los ciudadanos.",
    "Los universitarios no tienen problemas económicos.",
    "Los estudiantes no deben recibir ningún beneficio en el transporte."],
   ["Rivas no rechaza ayudar a los estudiantes: rechaza que el pasaje sea gratis para todos.",
    "Su propuesta es focalizar en quienes lo necesitan. Las demás exageran su postura o la contradicen."],
   "Focalizar el beneficio", "Lee el «Sugiere, en cambio…».", [["tesis"], ["tesis"]])),
 ("Texto 7 · Garantía", ex("sf24", 2, "Pasaje · garantía de Castro", P(S7, "¿Qué garantía sostiene el argumento de Castro?"),
   ["Si el costo del transporte pesa en el presupuesto de un estudiante, reducirlo disminuye sus faltas y la deserción.",
    "Si un servicio es público, debe ser gratuito para todos.",
    "Si un estudiante falta, es porque no le interesa su carrera.",
    "Si se elimina el pasaje, el tráfico disminuye."],
   ["Dato: muchos estudiantes de bajos recursos gastan mucho en pasajes y eso los lleva a faltar o abandonar. Tesis: pasaje gratuito.",
    "La regla: quitar ese gasto reduce las faltas y la deserción. La segunda generaliza a todos los servicios; la tercera contradice a Castro; la cuarta cambia de tema."],
   "Menos gasto → menos deserción", "Une el gasto con el abandono.", [["datos"], ["garantia"]])),
 ("Texto 7 · Evidencia", ex("sf25", 3, "Pasaje · debilitar a Castro", P(S7, "¿Qué evidencia debilitaría la posición de Castro?"),
   ["Un estudio halló que la mayoría de quienes abandonan la universidad lo hacen por tener que trabajar o por bajo rendimiento, y casi ninguno menciona el transporte.",
    "El pasaje promedio subió en los últimos años.",
    "Muchos estudiantes de bajos recursos viajan más de una hora a su universidad.",
    "La mayoría de buses de Lima pertenecen a empresas privadas."],
   ["Castro se apoya en que el gasto en pasajes empuja a faltar o abandonar.",
    "Si casi nadie abandona por el transporte, su dato pierde peso: debilita. El alza del pasaje y los viajes largos lo fortalecen; quién es dueño de los buses no importa."],
   "Casi nadie abandona por el transporte", "¿En qué causa se apoya Castro?", [["datos"], ["evidencia"]])),
]

CONC = {
 "fmtfinal": {"n": "Formato del final", "f": "25 preguntas · 4 alt. · 0,8 pts · 7–8 textos", "x": "Garantía, objeción, evidencia y falacia hipotética sobre debates cortos.", "home": "s15fmt"},
 "evidencia": {"n": "Evidencia que fortalece o debilita", "f": "¿Toca el dato o la garantía? ¿a favor o en contra?", "x": "Apoyar al rival debilita al autor; lo que habla de otra cosa no importa.", "home": "s15evi"},
}

# ================================================================ comprobaciones
assert len(SIM) == 25
assert abs(25 * 0.8 - 20) < 1e-9
textos = {s[0].split(" · ")[0] for s in SIM}
assert len(textos) == 7, textos

# ================================================================ ensamblar
d["concepts"].update(CONC)
ids_c = set(d["concepts"])
todos_ex = [e for t in NUEVOS for e in t["ex"]] + [e for _, e in SIM]
for e in todos_ex:
    ch = e["checks"][0]
    if not ch.get("t"):
        assert len(ch["o"]) == 4 and len(set(ch["o"])) == 4, e["id"]
    else:
        assert all(0 <= it["c"] < len(ch["cats"]) for it in ch["items"]), e["id"]
    assert len(e["tags"]) == len(e["steps"]), e["id"]
    for l in e["tags"]:
        for k in l:
            assert k in ids_c, (e["id"], k)
ids = [e["id"] for e in todos_ex]
assert len(ids) == len(set(ids))

# falacias del simulacro: las cinco aparecen
fal = [e["checks"][0]["o"][0] for _, e in SIM if "falacia" in e["q"]]
assert set(fal) >= {"Falso dilema", "Hombre de paja", "Ad hóminem", "Generalización apresurada", "Falsa causa"}, fal

top = [t for t in d["topics"] if not t["id"].startswith("s15")]
pos = next(i for i, t in enumerate(top) if t["id"] == "s11moc") + 1
d["topics"] = top[:pos] + NUEVOS + top[pos:]

d["simEx"] = [e for e in d.get("simEx", []) if not e["id"].startswith("sf")] + [e for _, e in SIM]
d["sim"] = {
 "minutes": 90, "nq": 25,
 "intro": "Igual que el examen final: 7 textos de debate y 25 preguntas de 4 alternativas (0,8 pts cada una) sobre garantía, objeción, evidencia, reconstrucción y falacias. El texto se repite en cada una de sus preguntas.",
 "slots": [{"pts": 0.8, "name": n, "pool": [e["id"]]} for n, e in SIM],
}
assert abs(sum(s["pts"] for s in d["sim"]["slots"]) - 20) < 1e-9

d["intro"] = ("Bloque del examen final, organizado por semanas y con más peso en lo último. "
  "<b>Semana 15:</b> el formato del final (25 preguntas de 4 alternativas sobre 7 u 8 textos de debate) con las preguntas del vistazo resueltas, "
  "y práctica de cada tipo: reconstruir el debate y su garantía, decidir si una evidencia fortalece o debilita, y reconocer la falacia hipotética. "
  "Las semanas 12 a 14 fueron del proyecto final. "
  "<b>Semana 11:</b> Toulmin aplicado al debate (los seis elementos, refutación, roles y rúbrica) y cómo elegir mociones. "
  "<b>Semana 9:</b> calidad de la información y falacias en el argumento científico. "
  "Al final hay un repaso de Toulmin. El simulacro tiene el formato real: 25 preguntas en 7 textos, 0,8 pts cada una y 90 minutos.")

CARDS = ('<div><b>Final (sem. 16)</b><br>25 preguntas · 4 alt. · 0,8 pts · 7–8 textos · 90 min</div>'
  '<div><b>Garantía</b><br>Si [dato], entonces [tesis] · general, sin agregados</div>'
  '<div><b>Objeción</b><br>La dice el otro autor y está en el texto</div>'
  '<div><b>Evidencia</b><br>Rompe dato o garantía → debilita · apoya al rival → debilita · otro tema → no importa</div>'
  '<div><b>Falacia hipotética</b><br>o…o → dilema · deforma → paja · persona → ad hóm. · pocos → generalización · después → falsa causa</div>')
f = d["form"]
if "Final (sem. 16)" not in f:
    pre = '<div class="fgrid">'
    assert pre in f
    d["form"] = f.replace(pre, pre + CARDS, 1).replace("lo nuevo desde la semana 9", "lo nuevo desde la semana 9 (primero, el formato del final)")

with open(F, "w", encoding="utf-8") as o:
    json.dump(d, o, indent=1, ensure_ascii=False)
    o.write("\n")
print("ok:", [t["id"] for t in d["topics"]], "· sim", len(d["sim"]["slots"]))
