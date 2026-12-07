# -*- coding: utf-8 -*-
"""Guías educativas (blog) de Space to Rise. Cada guía es un dict; build.py las convierte en páginas."""
import json, html

GUIAS = []

# ------------------------------------------------------------------ GUÍA 1 · nov 2026
G1_FAQ = [
    ("¿Qué significa RTT?",
     "RTT son las siglas de Rapid Transformational Therapy, que en español se conoce como Terapia de Transformación Rápida. Es un método de hipnoterapia creado por la terapeuta británica Marisa Peer."),
    ("¿En qué se diferencia RTT de la hipnosis tradicional?",
     "La hipnosis tradicional suele trabajar con sugerencias para cambiar un síntoma o un hábito. RTT usa la hipnosis para ir a la raíz: busca las experiencias y creencias que originaron el problema, ayuda a entenderlas desde la perspectiva adulta y las reemplaza por creencias nuevas. Además combina técnicas de PNL y psicoterapia, y se refuerza con un audio personalizado."),
    ("¿Cuántas sesiones de RTT se necesitan?",
     "Depende de la persona y del tema. Muchos terapeutas certificados trabajan con una sesión principal y, si hace falta, hasta tres. Cada sesión va acompañada de un audio para escuchar durante al menos 21 días."),
    ("¿Por qué hay que escuchar el audio durante 21 días?",
     "El audio repite las nuevas creencias trabajadas en la sesión para que la mente las integre con la práctica diaria. Escucharlo a diario durante al menos 21 días es parte del método y ayuda a que el cambio se mantenga."),
    ("¿RTT tiene respaldo científico?",
     "La hipnosis clínica en general tiene evidencia sólida para el manejo del dolor, el estrés y la ansiedad. Sobre RTT como método específico, la investigación todavía está en desarrollo: los resultados que se reportan provienen sobre todo de la práctica de los terapeutas y de la experiencia de los pacientes. Por eso se usa como complemento, no como reemplazo de un tratamiento médico o psicológico."),
    ("¿La hipnoterapia RTT tiene riesgos?",
     "Guiada por un terapeuta certificado se considera segura. Como en cualquier hipnosis, pueden aparecer mareo, dolor de cabeza, somnolencia o emociones intensas pasajeras. Si tienes un diagnóstico de enfermedad mental grave, consulta primero con tu médico tratante."),
    ("¿Se puede hacer RTT online?",
     "Sí. La sesión por videollamada sigue la misma estructura que la presencial: solo necesitas un lugar tranquilo, buena conexión y audífonos."),
]

G1_BODY = f"""
<p class="lead-p">Si has escuchado hablar de la <strong>hipnoterapia RTT</strong> y quieres entender qué es antes de decidir nada, esta guía es para ti. Te explicamos de dónde viene, cómo funciona una sesión, para qué se usa, qué dice la evidencia y qué preguntas hacerte antes de empezar.</p>

<nav class="toc" aria-label="Contenido de la guía"><span class="kicker">En esta guía</span><ol>
<li><a href="#que-es">Qué es la hipnoterapia RTT</a></li>
<li><a href="#origen">Quién la creó</a></li>
<li><a href="#diferencia">En qué se diferencia de la hipnosis tradicional</a></li>
<li><a href="#sesion">Cómo es una sesión</a></li>
<li><a href="#para-que">Para qué se usa</a></li>
<li><a href="#evidencia">Qué dice la evidencia</a></li>
<li><a href="#riesgos">Riesgos y cuándo tener cuidado</a></li>
<li><a href="#mitos">Mitos frecuentes</a></li>
</ol></nav>

<h2 id="que-es">¿Qué es la hipnoterapia RTT?</h2>
<p><strong>RTT</strong> son las siglas de <em>Rapid Transformational Therapy</em>, o <strong>Terapia de Transformación Rápida</strong>. Es un método de hipnoterapia que combina la hipnosis con elementos de <strong>programación neurolingüística (PNL), psicoterapia y neurociencia</strong>.</p>
<p>Su idea central es sencilla: muchos bloqueos actuales, como la ansiedad, un miedo o un hábito que no logras dejar, tienen su origen en experiencias y creencias que se formaron hace tiempo y que siguen operando sin que te des cuenta. RTT usa la hipnosis para <strong>encontrar esa raíz</strong>, entenderla y reemplazar la creencia que ya no te sirve por una nueva.</p>

<h2 id="origen">¿Quién creó RTT?</h2>
<p>RTT fue creada por <strong>Marisa Peer</strong>, terapeuta y formadora de hipnoterapeutas británica. Hoy existe una red internacional de terapeutas formados y certificados en el método, que trabajan de forma presencial y online.</p>

<h2 id="diferencia">¿En qué se diferencia de la hipnosis tradicional?</h2>
<p>La hipnosis clínica tradicional trabaja sobre todo con <strong>sugerencias</strong>: en estado de relajación, el terapeuta propone ideas que ayudan a cambiar un síntoma o un hábito. RTT añade tres elementos:</p>
<ul>
<li><strong>Ir a la causa, no solo al síntoma.</strong> Con la hipnosis se exploran los recuerdos y experiencias relacionados con el tema que quieres trabajar.</li>
<li><strong>Entender desde la perspectiva adulta.</strong> No se trata de revivir lo difícil, sino de observarlo desde un lugar seguro y darle un significado nuevo.</li>
<li><strong>Un audio personalizado.</strong> Después de la sesión recibes una grabación con tus nuevas creencias para escucharla a diario durante al menos 21 días.</li>
</ul>

<h2 id="sesion">¿Cómo es una sesión de RTT?</h2>
<p>La duración varía según el terapeuta: suele estar entre una hora y media y tres horas. La estructura general es esta:</p>
<ol>
<li><strong>Conversación inicial.</strong> Hablas de lo que quieres transformar y el terapeuta entiende tu historia y tu objetivo.</li>
<li><strong>Hipnosis.</strong> Entras en un estado de relajación profunda y atención concentrada. Sigues consciente y en control: puedes hablar, moverte o abrir los ojos cuando quieras.</li>
<li><strong>Exploración.</strong> Se buscan las escenas y experiencias relacionadas con tu tema para entender cómo se formó la creencia que hoy te limita.</li>
<li><strong>Transformación.</strong> Con técnicas de reencuadre se reemplaza esa creencia por una nueva y más útil.</li>
<li><strong>Tu audio.</strong> Recibes una grabación personalizada para escuchar durante al menos 21 días y que tu mente integre el cambio.</li>
</ol>
<p>Muchos terapeutas trabajan con <strong>una sesión principal</strong> y, según la complejidad del tema, hasta tres.</p>

<h2 id="para-que">¿Para qué se usa la hipnoterapia RTT?</h2>
<p>Se usa como acompañamiento en temas emocionales, de hábitos y de desempeño, por ejemplo:</p>
<ul>
<li>Ansiedad, estrés y preocupación constante.</li>
<li>Miedos y fobias, como el miedo a volar o a hablar en público.</li>
<li>Insomnio y dificultad para descansar.</li>
<li>Autoestima, inseguridad y creencias limitantes.</li>
<li>Hábitos como fumar, vapear, comer por ansiedad o procrastinar.</li>
<li>Metas personales, profesionales y deportivas.</li>
</ul>
<p>También existe una adaptación para niños, <a href="/kids/">RTT Kids</a>.</p>

<h2 id="evidencia">¿Qué dice la evidencia?</h2>
<p>Conviene separar dos cosas. La <strong>hipnosis clínica</strong> en general tiene evidencia sólida: según la Clínica Mayo, puede ayudar a manejar el <strong>dolor, el estrés y la ansiedad</strong>, y es útil como parte de un plan más amplio para cambiar hábitos.</p>
<p>Sobre <strong>RTT como método específico</strong>, la investigación todavía está en desarrollo: los resultados rápidos que se reportan provienen sobre todo de la práctica de los terapeutas y de la experiencia de los pacientes. Por eso la presentamos como lo que es: un <strong>acompañamiento complementario</strong> que a muchas personas les funciona, no una cura garantizada.</p>

<h2 id="riesgos">Riesgos y cuándo tener cuidado</h2>
<p>Guiada por un terapeuta certificado, la hipnoterapia se considera segura. Las reacciones adversas son poco comunes y suelen ser leves y pasajeras: <strong>mareo, dolor de cabeza, somnolencia o emociones intensas</strong> durante o después de la sesión.</p>
<div class="callout"><p><strong>Cuándo consultar primero.</strong> Si tienes un diagnóstico de enfermedad mental grave, habla antes con tu médico tratante. Y si vas a trabajar experiencias traumáticas, hazlo con un terapeuta con experiencia. RTT <strong>complementa, no reemplaza</strong>, el diagnóstico ni el tratamiento médico o psicológico.</p></div>

<h2 id="mitos">Mitos frecuentes sobre la hipnoterapia</h2>
<ul>
<li><strong>«Voy a perder el control.»</strong> No. Escuchas todo, puedes hablar y moverte, y no harás nada que no quieras.</li>
<li><strong>«Me puedo quedar atrapado en la hipnosis.»</strong> No. Si la sesión se interrumpe, como mucho te quedarías dormido por la relajación y luego abrirías los ojos.</li>
<li><strong>«Si no entro muy profundo, no funciona.»</strong> La profundidad del trance no es lo que define el resultado.</li>
<li><strong>«Es como la hipnosis de espectáculo.»</strong> Nada que ver: en terapia tú eres quien quiere el cambio y el proceso está a tu servicio.</li>
</ul>

<h2 id="empezar">¿Quieres probar la hipnoterapia RTT?</h2>
<p>En Space to Rise, <a href="/sobre-mi/">Andrea Zafra</a>, hipnoterapeuta clínica certificada en RTT, acompaña procesos de forma presencial en Bogotá y <a href="/guias/hipnoterapia-online/">online</a> para Colombia, Latinoamérica y España. Conoce <a href="/rtt/">cómo son las sesiones de RTT</a> o, si prefieres, empieza con una conversación.</p>
<div class="inline-cta"><p>¿Quieres saber si RTT es para ti?</p><a class="pill solid" href="/agenda/"><span>Agenda tu llamada inicial</span></a></div>

<h2 id="preguntas">Preguntas frecuentes</h2>
<div class="acc">{''.join(f'<div class="acc__item"><button class="acc__q">{q}<i></i></button><div class="acc__a"><div><div class="inner"><p>{a}</p></div></div></div></div>' for q, a in G1_FAQ)}</div>

<div class="sources"><span class="kicker">Fuentes</span><ul>
<li><a href="https://www.mayoclinic.org/es/tests-procedures/hypnosis/about/pac-20394405" target="_blank" rel="noopener">Clínica Mayo · Hipnosis: descripción general, usos y riesgos</a></li>
<li><a href="https://hypnotherapy-directory.org.uk/approach/rapid-transformational-therapy.html" target="_blank" rel="noopener">Hypnotherapy Directory · Rapid Transformational Therapy</a></li>
</ul><p class="small muted">Esta guía es informativa y no sustituye la valoración de un profesional de la salud.</p></div>
"""

GUIAS.append(dict(
    slug="que-es-la-hipnoterapia-rtt",
    title="¿Qué es la hipnoterapia RTT? Cómo funciona y para qué sirve | Space to Rise",
    h1="¿Qué es la hipnoterapia RTT? Cómo funciona, para qué sirve y qué esperar",
    desc="Guía de la hipnoterapia RTT (Rapid Transformational Therapy): qué es, quién la creó, cómo es una sesión, para qué se usa, qué dice la evidencia, riesgos y mitos frecuentes.",
    card="Qué es la Terapia de Transformación Rápida, cómo es una sesión, para qué se usa, qué dice la evidencia y qué esperar.",
    img="p/rtt-costa.jpg",
    date="2026-11-05", updated="2026-11-13", date_h="5 de noviembre de 2026", read="7 min de lectura",
    body=G1_BODY, faq=G1_FAQ,
))

# ------------------------------------------------------------------ GUÍA 2 · nov 2026
G2_FAQ = [
    ("¿La hipnoterapia online funciona igual que la presencial?",
     "La estructura de la sesión es la misma y la hipnosis depende de tu atención y de la voz del terapeuta, no de estar en la misma sala. Los estudios disponibles encuentran resultados muy parecidos entre la modalidad online y la presencial, aunque la investigación todavía es reducida."),
    ("¿Qué necesito para una sesión de hipnoterapia online?",
     "Un lugar tranquilo y privado donde nadie te interrumpa, buena conexión a internet, un computador o tableta con cámara, audífonos y un lugar cómodo para recostarte o sentarte. Conviene silenciar el celular y tener agua a mano."),
    ("¿Qué pasa si se cae la conexión en plena hipnosis?",
     "No pasa nada grave. Seguirías en un estado de relajación del que sales solo, como cuando despiertas de una siesta. Antes de empezar se acuerda un número de contacto para retomar la sesión."),
    ("¿Puedo hacer hipnoterapia online desde otro país?",
     "Sí. Solo hay que coordinar la zona horaria. En Space to Rise las sesiones online se hacen por Zoom para personas en Colombia, Latinoamérica, España y otros países."),
    ("¿La hipnoterapia online es para todo el mundo?",
     "No siempre. Si tienes un diagnóstico de enfermedad mental grave, si vas a trabajar experiencias traumáticas muy intensas o si en casa no tienes un espacio privado, puede ser mejor la modalidad presencial o consultar primero con tu médico tratante."),
    ("¿Cuánto dura una sesión de hipnoterapia RTT online?",
     "Lo mismo que una presencial. Con Andrea Zafra, la sesión de RTT dura unas tres horas e incluye un audio personalizado para escuchar durante al menos 21 días."),
]

G2_BODY = f"""
<p class="lead-p">¿Se puede hacer <strong>hipnoterapia online</strong>? ¿Funciona igual que en persona? Son las dos preguntas que más nos hacen quienes viven lejos o prefieren no desplazarse. En esta guía te contamos cómo es una sesión por videollamada, qué dice la evidencia, cómo prepararte y en qué casos conviene más la presencial.</p>

<nav class="toc" aria-label="Contenido de la guía"><span class="kicker">En esta guía</span><ol>
<li><a href="#que-es">Qué es la hipnoterapia online</a></li>
<li><a href="#funciona">¿Funciona igual que la presencial?</a></li>
<li><a href="#sesion">Cómo es una sesión por videollamada</a></li>
<li><a href="#preparar">Cómo prepararte</a></li>
<li><a href="#ventajas">Ventajas y limitaciones</a></li>
<li><a href="#para-quien">Para quién es y para quién no</a></li>
</ol></nav>

<h2 id="que-es">¿Qué es la hipnoterapia online?</h2>
<p>Es una sesión de hipnoterapia que se hace por <strong>videollamada</strong> (Zoom, Google Meet o similar) en lugar de en un consultorio. El terapeuta te guía con su voz hacia un estado de relajación profunda y atención concentrada, y desde ahí trabaja el tema que quieres transformar, igual que lo haría en persona.</p>
<p>La hipnosis no depende del contacto físico: depende de tu <strong>atención</strong>, de tu disposición y de las indicaciones del terapeuta. Por eso se adapta bien a la pantalla. En el caso de la <a href="/guias/que-es-la-hipnoterapia-rtt/">hipnoterapia RTT</a>, la sesión online sigue exactamente la misma estructura que la presencial.</p>

<h2 id="funciona">¿Funciona igual que la presencial?</h2>
<p>La evidencia disponible apunta a que <strong>sí, con resultados muy parecidos</strong>, aunque todavía hay pocos estudios:</p>
<ul>
<li>Un estudio de la <strong>Universidad de Manchester</strong> (2019) con pacientes de colon irritable que recibieron la mayoría de sus sesiones de hipnoterapia por Skype encontró una mejoría significativa en todos ellos y resultados solo un poco por debajo del tratamiento presencial. El 71 % dijo que sin la opción online no habría podido hacer el tratamiento.</li>
<li>En el Laboratorio de Estados Alterados de la <strong>Universidad Macquarie</strong> (Australia), una investigación doctoral encontró poca diferencia en la respuesta a la hipnosis entre sesiones presenciales y online.</li>
</ul>
<p>Dicho esto, la respuesta a la hipnosis varía de una persona a otra en cualquier modalidad. Lo que más influye es tu disposición y la confianza con el terapeuta, no la pantalla.</p>

<h2 id="sesion">¿Cómo es una sesión de hipnoterapia por videollamada?</h2>
<ol>
<li><strong>Antes de la sesión.</strong> Recibes el enlace de la videollamada y se acuerda un número de contacto por si se cae la conexión.</li>
<li><strong>Conversación inicial.</strong> Hablas de lo que quieres trabajar y el terapeuta entiende tu historia y tu objetivo.</li>
<li><strong>Hipnosis.</strong> Te recuestas o te sientas cómodo, con audífonos y la cámara encendida para que el terapeuta pueda verte. Sigues consciente y en control en todo momento.</li>
<li><strong>Trabajo terapéutico.</strong> En RTT se exploran las experiencias y creencias detrás del tema y se reemplazan por otras más útiles.</li>
<li><strong>Cierre y audio.</strong> Sales del estado de hipnosis poco a poco y, en RTT, recibes un audio personalizado para escuchar a diario durante al menos 21 días.</li>
</ol>

<h2 id="preparar">Cómo prepararte para una sesión online</h2>
<ul>
<li><strong>Un espacio privado y tranquilo</strong>, donde nadie entre ni te interrumpa durante toda la sesión.</li>
<li><strong>Buena conexión</strong> y el equipo cargado o conectado. Mejor un computador o tableta que el celular.</li>
<li><strong>Audífonos</strong>, para escuchar con claridad y aislarte del ruido.</li>
<li><strong>Un lugar cómodo</strong> para recostarte o sentarte, con una cobija a mano si sueles sentir frío al relajarte.</li>
<li><strong>Notificaciones en silencio</strong> y el celular lejos.</li>
<li><strong>Agua y tiempo después de la sesión</strong>, sin compromisos inmediatos, para integrar lo que trabajaste.</li>
</ul>

<h2 id="ventajas">Ventajas y limitaciones</h2>
<p><strong>Ventajas:</strong> no te desplazas, puedes trabajar con un terapeuta certificado aunque viva en otra ciudad o país, y muchas personas se relajan más en su propio espacio.</p>
<p><strong>Limitaciones:</strong> dependes de la conexión, necesitas un lugar sin interrupciones y el terapeuta solo te ve a través de la cámara. Para algunas personas, salir de casa e ir a un espacio dedicado también es parte del proceso.</p>

<h2 id="para-quien">¿Para quién es y para quién no?</h2>
<p>La modalidad online suele funcionar bien para temas como ansiedad, estrés, miedos, insomnio, autoestima o hábitos, y para quienes viven lejos o tienen poco tiempo.</p>
<div class="callout"><p><strong>Cuándo es mejor la presencial o consultar primero.</strong> Si tienes un diagnóstico de enfermedad mental grave, habla antes con tu médico tratante. Si vas a trabajar experiencias traumáticas muy intensas o no tienes un espacio privado en casa, puede ser mejor la sesión presencial. La hipnoterapia <strong>complementa, no reemplaza</strong>, el diagnóstico ni el tratamiento médico o psicológico.</p></div>

<h2 id="empezar">Hipnoterapia RTT online con Space to Rise</h2>
<p><a href="/sobre-mi/">Andrea Zafra</a>, hipnoterapeuta clínica certificada en RTT, atiende por Zoom a personas en Colombia, Latinoamérica, España y otros países, además de las sesiones presenciales en Bogotá. Conoce <a href="/rtt/">cómo es el proceso de RTT</a> o empieza con una llamada inicial sin costo.</p>
<div class="inline-cta"><p>¿Quieres saber si la sesión online es para ti?</p><a class="pill solid" href="/agenda/"><span>Agenda tu llamada inicial</span></a></div>

<h2 id="preguntas">Preguntas frecuentes</h2>
<div class="acc">{''.join(f'<div class="acc__item"><button class="acc__q">{q}<i></i></button><div class="acc__a"><div><div class="inner"><p>{a}</p></div></div></div></div>' for q, a in G2_FAQ)}</div>

<div class="sources"><span class="kicker">Fuentes</span><ul>
<li><a href="https://www.manchester.ac.uk/discover/news/skype-hypnotherapy-is-effective-treatment-for-ibs/" target="_blank" rel="noopener">Universidad de Manchester · Skype hypnotherapy is effective treatment for IBS (2019)</a></li>
<li><a href="https://lighthouse.mq.edu.au/article/2026/march-2026/please-explain-can-i-be-hypnotised-online" target="_blank" rel="noopener">Universidad Macquarie · Can I be hypnotised online?</a></li>
<li><a href="https://www.mayoclinic.org/es/tests-procedures/hypnosis/about/pac-20394405" target="_blank" rel="noopener">Clínica Mayo · Hipnosis: descripción general, usos y riesgos</a></li>
</ul><p class="small muted">Esta guía es informativa y no sustituye la valoración de un profesional de la salud.</p></div>
"""

GUIAS.append(dict(
    slug="hipnoterapia-online",
    title="Hipnoterapia online: cómo funciona por videollamada | Space to Rise",
    h1="Hipnoterapia online: cómo funciona una sesión por videollamada y si es para ti",
    desc="Guía de la hipnoterapia online: cómo es una sesión por videollamada, si funciona igual que la presencial, qué dice la evidencia, cómo prepararte y para quién es.",
    card="Cómo es una sesión por videollamada, si funciona igual que en persona, cómo prepararte y cuándo conviene la presencial.",
    img="p/shop-audifonos-2.jpg",
    date="2026-11-20", date_h="20 de noviembre de 2026", read="6 min de lectura",
    body=G2_BODY, faq=G2_FAQ,
))

# ------------------------------------------------------------------ GUÍA 3 · dic 2026 (autohipnosis)
G3_FAQ = [
    ("¿La autohipnosis es peligrosa?",
     "Para la mayoría de las personas es una práctica segura: estás consciente y puedes salir del estado de relajación cuando quieras. No la practiques mientras conduces o manejas maquinaria. Si tienes un diagnóstico de enfermedad mental grave, por ejemplo con síntomas psicóticos, consulta antes con tu médico."),
    ("¿Cuánto tiempo hay que practicar para notar resultados?",
     "Depende del objetivo. Muchas personas notan más calma desde las primeras sesiones; los cambios de hábitos suelen pedir práctica diaria durante varias semanas. Por eso en RTT se recomienda escuchar el audio personalizado durante al menos 21 días."),
    ("¿Qué pasa si me quedo dormido durante la autohipnosis?",
     "No pasa nada. Si practicas acostado y cansado, es fácil dormirse. Si tu objetivo no es dormir, practica sentado y a una hora en la que estés despierto."),
    ("¿Es lo mismo autohipnosis que meditación?",
     "Se parecen: en las dos enfocas la atención y te relajas. La diferencia es que en la autohipnosis entras al estado de relajación con un objetivo concreto y trabajas con sugerencias e imágenes dirigidas a ese objetivo."),
    ("¿Los audios de autohipnosis sirven igual que hacerlo solo?",
     "Un audio guiado hace la inducción por ti, así que es la forma más fácil de empezar. Con el tiempo puedes aprender a hacerlo sin audio. Ambas formas son autohipnosis: el estado lo generas tú."),
    ("¿La autohipnosis reemplaza una sesión de hipnoterapia?",
     "No. La autohipnosis es útil para relajarte y reforzar hábitos. Cuando un patrón tiene raíces más profundas, una sesión con un hipnoterapeuta ayuda a encontrar el origen, algo difícil de hacer solo."),
]

G3_BODY = f"""
<p class="lead-p">La <strong>autohipnosis</strong> es la capacidad de llevarte tú mismo a un estado de relajación y atención concentrada para trabajar un objetivo: dormir mejor, calmar la ansiedad, reforzar un hábito o sentirte más seguro. En esta guía te contamos qué es, qué dice la evidencia, cómo hacerla paso a paso y cuándo conviene buscar acompañamiento profesional.</p>

<nav class="toc" aria-label="Contenido de la guía"><span class="kicker">En esta guía</span><ol>
<li><a href="#que-es">Qué es la autohipnosis</a></li>
<li><a href="#funciona">¿Funciona? Lo que dice la evidencia</a></li>
<li><a href="#paso-a-paso">Cómo hacer autohipnosis paso a paso</a></li>
<li><a href="#audios">Autohipnosis guiada con audios</a></li>
<li><a href="#errores">Errores comunes al empezar</a></li>
<li><a href="#terapeuta">Autohipnosis o sesión con un terapeuta</a></li>
</ol></nav>

<h2 id="que-es">¿Qué es la autohipnosis?</h2>
<p>Es un estado de <strong>atención concentrada y relajación profunda</strong> que tú mismo induces con la respiración, la imaginación y unas frases dirigidas a un objetivo. Se parece a esos momentos en los que estás tan absorto en una película o un libro que dejas de notar lo que pasa alrededor.</p>
<p>Un dato que sorprende: el Centro Osher de Salud Integrativa de la Universidad de Wisconsin explica en su guía para pacientes que la hipnosis no puede hacerse sin tu cooperación y que, por eso, <strong>toda hipnosis es autohipnosis</strong>. El terapeuta guía; el estado lo generas tú. Durante la autohipnosis sigues consciente y en control: puedes abrir los ojos y volver cuando quieras.</p>

<h2 id="funciona">¿Funciona? Lo que dice la evidencia</h2>
<p>La <strong>Clínica Mayo</strong> señala que, con el tiempo, una persona puede aprender a practicar autohipnosis y alcanzar un estado de relajación y calma sin la guía de un terapeuta, una habilidad útil en muchas situaciones, por ejemplo antes de una cirugía o de un procedimiento médico.</p>
<p>Hay datos recientes a gran escala: un estudio de investigadores de la <strong>Universidad de Stanford</strong>, publicado en 2025 en la revista <em>npj Digital Medicine</em>, analizó más de 282.000 sesiones de autohipnosis hechas con una app por 84.395 personas. El nivel de estrés que reportaban bajó después de cada una de las primeras diez sesiones.</p>
<p>Para ser honestos con los datos: ese estudio es observacional (no compara contra un grupo sin hipnosis) y mide cómo se siente la persona justo después de la sesión. Es una señal prometedora, no una garantía. Y la respuesta a la hipnosis varía de una persona a otra.</p>

<h2 id="paso-a-paso">Cómo hacer autohipnosis paso a paso</h2>
<p>Una sesión sencilla dura entre 10 y 20 minutos. Haz la prueba hoy:</p>
<ol>
<li><strong>Define un objetivo y una frase.</strong> Escoge una sola cosa y escríbela en presente y en positivo. Por ejemplo: «Me duermo con facilidad y descanso profundamente» en lugar de «ya no tengo insomnio».</li>
<li><strong>Prepara el espacio.</strong> Un lugar tranquilo, el celular en silencio y una postura cómoda, sentado o recostado.</li>
<li><strong>Induce la relajación.</strong> Fija la mirada en un punto, respira lento y profundo, y deja que los párpados se cierren cuando se sientan pesados. Recorre el cuerpo de la cabeza a los pies soltando la tensión de cada parte.</li>
<li><strong>Profundiza con una imagen.</strong> Imagina una escalera de diez escalones que baja a un lugar donde te sientes en paz. Cuenta de 10 a 1 mientras bajas, y en cada escalón relájate un poco más.</li>
<li><strong>Trabaja tu objetivo.</strong> Ya en ese lugar, repite tu frase varias veces, despacio, y visualízate viviéndola: cómo te ves, qué sientes, qué haces distinto.</li>
<li><strong>Regresa.</strong> Dite que vas a volver al contar de 1 a 5, sintiéndote despierto y bien. Al llegar a 5, abre los ojos, estira el cuerpo y tómate un momento antes de levantarte.</li>
</ol>
<div class="callout"><p><strong>La clave es la repetición.</strong> Una sesión ayuda a relajarte; los cambios de hábito llegan con la práctica diaria. Elige un momento fijo del día, como antes de dormir, y mantenlo durante algunas semanas.</p></div>

<h2 id="audios">Autohipnosis guiada con audios</h2>
<p>Al comienzo puede costar guiarte a ti mismo y mantener la concentración. Un <strong>audio de autohipnosis guiada</strong> hace la inducción por ti: solo tienes que escuchar con audífonos y dejarte llevar. Es la forma más sencilla de empezar y de crear el hábito.</p>
<p>En la <a href="/shop/">tienda de Space to Rise</a> encuentras audios de autohipnosis creados por Andrea Zafra para objetivos concretos, como <a href="/shop/dile-adios-al-insomnio/">dormir mejor</a>, <a href="/shop/supera-la-ansiedad/">calmar la ansiedad</a>, <a href="/shop/aumenta-tu-autoestima-y-la-confianza-en-ti/">fortalecer la autoestima</a> o <a href="/shop/deja-de-procrastinar-y-cumple-tus-objetivos/">dejar de procrastinar</a>.</p>

<h2 id="errores">Errores comunes al empezar</h2>
<ul>
<li><strong>Esperar sentir algo «raro».</strong> La autohipnosis se parece más a una relajación profunda que a un trance de película. Si te sentiste tranquilo y concentrado, lo hiciste bien.</li>
<li><strong>Querer cambiarlo todo a la vez.</strong> Un objetivo por sesión funciona mejor que una lista larga.</li>
<li><strong>Usar frases en negativo.</strong> «No quiero sentir ansiedad» pone la atención en la ansiedad. Mejor: «Me siento en calma y en control».</li>
<li><strong>Forzarlo.</strong> Si aparecen pensamientos, déjalos pasar y vuelve a tu respiración. No hay que hacerlo perfecto.</li>
<li><strong>Practicar una sola vez.</strong> Los resultados vienen de la constancia.</li>
</ul>

<h2 id="terapeuta">¿Autohipnosis o una sesión con un terapeuta?</h2>
<p>La autohipnosis es una gran herramienta para relajarte y reforzar cambios. Pero cuando un patrón se repite una y otra vez, como un miedo, un bloqueo o un hábito que no logras dejar, muchas veces tiene una raíz que es difícil encontrar solo. En una sesión de <a href="/guias/que-es-la-hipnoterapia-rtt/">hipnoterapia RTT</a>, el terapeuta te guía para encontrar ese origen, entenderlo y reemplazar la creencia que lo sostiene. Después, el audio personalizado que recibes funciona como tu práctica diaria de autohipnosis.</p>
<div class="callout"><p><strong>Precauciones.</strong> No practiques autohipnosis mientras conduces o haces algo que requiera tu atención. Si tienes un diagnóstico de enfermedad mental grave, consulta antes con tu médico tratante. La autohipnosis <strong>complementa, no reemplaza</strong>, el diagnóstico ni el tratamiento médico o psicológico.</p></div>
<div class="inline-cta"><p>¿Quieres ir a la raíz de lo que te bloquea?</p><a class="pill solid" href="/agenda/"><span>Agenda tu llamada inicial</span></a></div>

<h2 id="preguntas">Preguntas frecuentes</h2>
<div class="acc">{''.join(f'<div class="acc__item"><button class="acc__q">{q}<i></i></button><div class="acc__a"><div><div class="inner"><p>{a}</p></div></div></div></div>' for q, a in G3_FAQ)}</div>

<div class="sources"><span class="kicker">Fuentes</span><ul>
<li><a href="https://www.mayoclinic.org/es/tests-procedures/hypnosis/about/pac-20394405" target="_blank" rel="noopener">Clínica Mayo · Hipnosis: descripción general, usos y riesgos</a></li>
<li><a href="https://kb.wisc.edu/osher/150537" target="_blank" rel="noopener">Universidad de Wisconsin, Centro Osher de Salud Integrativa · Self-Hypnosis: guía para pacientes</a></li>
<li><a href="https://doi.org/10.1038/s41746-025-02182-0" target="_blank" rel="noopener">Tran, Spiegel y otros (Stanford) · Effects of app delivered self hypnosis on stress management, npj Digital Medicine (2025)</a></li>
<li><a href="https://my.clevelandclinic.org/health/treatments/22676-hypnosis" target="_blank" rel="noopener">Cleveland Clinic · Hypnosis</a></li>
</ul><p class="small muted">Esta guía es informativa y no sustituye la valoración de un profesional de la salud.</p></div>
"""

GUIAS.append(dict(
    slug="autohipnosis",
    title="Autohipnosis: qué es y cómo hacerla paso a paso | Space to Rise",
    h1="Autohipnosis: qué es, cómo hacerla paso a paso y qué puedes esperar",
    desc="Qué es la autohipnosis, qué dice la evidencia, cómo hacerla paso a paso en 10 minutos, errores comunes y cuándo conviene una sesión con un hipnoterapeuta.",
    card="Qué es, qué dice la evidencia, una técnica de seis pasos para empezar hoy y los errores más comunes.",
    img="p/heal.jpg",
    date="2026-12-07", date_h="7 de diciembre de 2026", read="7 min de lectura",
    body=G3_BODY, faq=G3_FAQ,
))

# ------------------------------------------------------------------ GUÍA 4 · dic 2026 (creencias limitantes) · PROGRAMADA: se publica sola el 21 dic
G4_FAQ = [
    ("¿Qué es una creencia limitante?",
     "Es una convicción sobre ti, los demás o el mundo que das por cierta y que te frena, por ejemplo «no soy suficiente» o «el dinero siempre es difícil». Como se siente como un hecho y no como una opinión, rara vez la cuestionas."),
    ("¿Cuáles son las creencias limitantes más comunes?",
     "Algunas muy frecuentes son «no soy suficiente», «no merezco cosas buenas», «si muestro quién soy me van a rechazar», «tengo que hacerlo todo solo» y «no soy bueno para…» (los números, hablar en público, las relaciones)."),
    ("¿Cómo sé si tengo una creencia limitante?",
     "Presta atención a las frases con «siempre», «nunca» o «no puedo», a los patrones que se repiten en distintas áreas de tu vida y a las reacciones emocionales que se sienten más grandes que la situación."),
    ("¿Se pueden cambiar las creencias limitantes?",
     "Sí. Las creencias se aprendieron y se pueden actualizar. Requiere identificarlas, entender de dónde vienen, cuestionarlas y practicar una creencia nueva hasta que se vuelva natural."),
    ("¿Cómo trabaja RTT las creencias limitantes?",
     "En una sesión de RTT se usa la hipnosis para encontrar las experiencias en las que se formó la creencia, entender por qué tuvo sentido en ese momento y reemplazarla por una nueva. Después se refuerza con un audio personalizado durante al menos 21 días."),
    ("¿Cuándo debo buscar ayuda profesional?",
     "Si una creencia te genera un malestar intenso, afecta tu trabajo, tus relaciones o tu salud, o viene acompañada de ansiedad o tristeza persistentes, busca acompañamiento profesional."),
]

G4_BODY = f"""
<p class="lead-p">«No soy suficiente», «no merezco que me vaya bien», «para mí todo es más difícil». Las <strong>creencias limitantes</strong> son ideas que aprendimos en algún momento y que seguimos tomando como verdades, aunque nos frenen. En esta guía te contamos qué son, cómo se forman, ejemplos comunes, cómo detectarlas y cómo empezar a transformarlas.</p>

<nav class="toc" aria-label="Contenido de la guía"><span class="kicker">En esta guía</span><ol>
<li><a href="#que-son">Qué son las creencias limitantes</a></li>
<li><a href="#como-se-forman">Cómo se forman</a></li>
<li><a href="#ejemplos">Ejemplos de creencias limitantes</a></li>
<li><a href="#detectar">Cómo detectarlas</a></li>
<li><a href="#ciencia">Lo que dice la ciencia sobre el poder de las creencias</a></li>
<li><a href="#transformar">Cómo transformarlas</a></li>
</ol></nav>

<h2 id="que-son">¿Qué son las creencias limitantes?</h2>
<p>Son convicciones profundas sobre ti, sobre los demás o sobre el mundo que te impiden avanzar. En psicología se habla de <strong>creencias centrales</strong> o nucleares: ideas globales y absolutas que funcionan como un lente a través del cual interpretas cada situación.</p>
<p>Por eso dos personas pueden vivir exactamente lo mismo y reaccionar de forma muy distinta. Ante una mala nota, quien cree «soy un fracaso» piensa «¿para qué intentarlo?»; quien no tiene esa creencia piensa «tengo que estudiar distinto». Y aunque una creencia no sea cierta, igual moldea lo que piensas, sientes y haces.</p>

<h2 id="como-se-forman">¿Cómo se forman?</h2>
<p>La mayoría se forman temprano, a partir de experiencias que se repiten, de lo que escuchamos de nuestros padres y cuidadores, de la escuela y de la cultura. Un niño que siente que solo recibe atención cuando saca buenas notas puede concluir «solo valgo si soy perfecto». En ese momento, la conclusión tenía sentido. De adulto, sigue operando sin que te des cuenta.</p>
<p>Una vez instalada, la creencia se protege a sí misma: la mente tiende a notar y recordar lo que la confirma y a pasar por alto lo que la contradice.</p>

<h2 id="ejemplos">Ejemplos de creencias limitantes</h2>
<ul>
<li><strong>Sobre ti:</strong> «no soy suficiente», «no soy inteligente», «no merezco cosas buenas», «soy un fraude», «no soy bueno para los números».</li>
<li><strong>Sobre los demás:</strong> «si muestro quién soy me van a rechazar», «no se puede confiar en nadie», «tengo que hacerlo todo solo».</li>
<li><strong>Sobre el mundo:</strong> «el dinero siempre es difícil», «el amor duele», «ya es tarde para cambiar», «para lograr algo hay que sufrir».</li>
</ul>
<p>Marisa Peer, la creadora de RTT, dedicó un libro entero, <em>I Am Enough</em> («Soy suficiente»), a transformar la primera de ellas.</p>

<h2 id="detectar">Cómo detectar tus creencias limitantes</h2>
<ul>
<li><strong>Escucha tus absolutos:</strong> frases con «siempre», «nunca», «todos», «nadie» o «no puedo».</li>
<li><strong>Busca patrones que se repiten:</strong> el mismo tipo de relación, el mismo techo en el trabajo, el mismo punto en el que abandonas un proyecto.</li>
<li><strong>Observa las reacciones desproporcionadas:</strong> cuando algo pequeño te duele mucho, suele tocar una creencia más profunda.</li>
<li><strong>Pregúntate qué significa:</strong> ante un pensamiento como «no me respondieron el mensaje», pregúntate «¿y eso qué dice de mí?». Repite la pregunta hasta llegar a una frase sobre ti, como «no soy importante». Muchas veces ahí está la creencia.</li>
</ul>

<h2 id="ciencia">Lo que dice la ciencia sobre el poder de las creencias</h2>
<p>La psicóloga <strong>Carol Dweck</strong>, de la Universidad de Stanford, lleva décadas estudiando cómo lo que creemos sobre nuestras capacidades influye en lo que logramos. Sus investigaciones muestran que quienes creen que sus habilidades pueden desarrollarse («mentalidad de crecimiento») tienden a rendir mejor que quienes creen que son fijas.</p>
<p>Lo más interesante es que esas creencias se pueden cambiar: en un estudio nacional publicado en la revista <em>Nature</em> en 2019, con una muestra de 12.000 estudiantes de noveno grado en Estados Unidos, un curso en línea de solo 50 minutos para cultivar una mentalidad de crecimiento mejoró las calificaciones de los estudiantes que lo tomaron, en especial las de quienes tenían notas más bajas.</p>

<h2 id="transformar">Cómo transformar una creencia limitante</h2>
<ol>
<li><strong>Nómbrala.</strong> Escríbela tal cual aparece en tu cabeza. Lo que no se nombra no se puede cambiar.</li>
<li><strong>Busca su origen.</strong> Pregúntate cuándo la sentiste por primera vez y quién te la enseñó, con palabras o con hechos.</li>
<li><strong>Cuestiónala.</strong> ¿Es cierta siempre? ¿Qué pruebas tienes en contra? ¿Le dirías lo mismo a alguien que quieres?</li>
<li><strong>Elige una creencia nueva y creíble.</strong> Si «soy suficiente» todavía te suena falso, empieza por «estoy aprendiendo a valorarme».</li>
<li><strong>Repítela en estado de relajación.</strong> La <a href="/guias/autohipnosis/">autohipnosis</a> es una buena forma de practicar la nueva creencia todos los días.</li>
<li><strong>Actúa como si ya fuera cierta.</strong> Pequeñas acciones coherentes con la nueva creencia le dan pruebas a tu mente de que es verdad.</li>
</ol>
<h3 style="margin-top:1.6em">Cómo trabaja RTT las creencias limitantes</h3>
<p>Algunas creencias están tan arraigadas que es difícil llegar a ellas solo. En una sesión de <a href="/guias/que-es-la-hipnoterapia-rtt/">hipnoterapia RTT</a> se usa la hipnosis para encontrar las experiencias en las que se formó la creencia, entender por qué en ese momento tuvo sentido y reemplazarla por una nueva. Luego se refuerza con un audio personalizado durante al menos 21 días.</p>
<div class="callout"><p><strong>Cuándo buscar ayuda.</strong> Si una creencia te genera un malestar intenso, afecta tu trabajo, tus relaciones o tu salud, o viene con ansiedad o tristeza persistentes, busca acompañamiento profesional. Esta guía es informativa y no reemplaza el diagnóstico ni el tratamiento médico o psicológico.</p></div>
<div class="inline-cta"><p>¿Quieres transformar la creencia que más te frena?</p><a class="pill solid" href="/agenda/"><span>Agenda tu llamada inicial</span></a></div>

<h2 id="preguntas">Preguntas frecuentes</h2>
<div class="acc">{''.join(f'<div class="acc__item"><button class="acc__q">{q}<i></i></button><div class="acc__a"><div><div class="inner"><p>{a}</p></div></div></div></div>' for q, a in G4_FAQ)}</div>

<div class="sources"><span class="kicker">Fuentes</span><ul>
<li><a href="https://greybruce.cmha.ca/wp-content/uploads/2023/08/core-beliefs-info-sheet.pdf" target="_blank" rel="noopener">Canadian Mental Health Association / Therapist Aid · What are Core Beliefs?</a></li>
<li><a href="https://news.stanford.edu/stories/2019/08/changing-students-mindsets-learning-improves-grades" target="_blank" rel="noopener">Stanford News · Changing students’ mindsets about learning improves their grades (2019)</a></li>
<li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC6594552/" target="_blank" rel="noopener">Dweck y Yeager · Mindsets: A View From Two Eras, Perspectives on Psychological Science</a></li>
</ul><p class="small muted">Esta guía es informativa y no sustituye la valoración de un profesional de la salud.</p></div>
"""

GUIAS.append(dict(
    slug="creencias-limitantes",
    title="Creencias limitantes: qué son, ejemplos y cómo transformarlas | Space to Rise",
    h1="Creencias limitantes: qué son, ejemplos y cómo transformarlas",
    desc="Qué son las creencias limitantes, cómo se forman, ejemplos comunes, cómo detectarlas y seis pasos para transformarlas. Lo que dice la ciencia y cómo las trabaja RTT.",
    card="Qué son, cómo se forman, ejemplos comunes, cómo detectarlas y seis pasos para transformarlas.",
    img="p/rtt-mariposa.jpg",
    date="2026-12-21", date_h="21 de diciembre de 2026", read="8 min de lectura",
    body=G4_BODY, faq=G4_FAQ,
))

# ------------------------------------------------------------------ Publicación programada
# Solo se publican las guías cuya fecha ya llegó (hora de Bogotá). Un GitHub Action
# (.github/workflows/publicar-guias.yml) reconstruye el sitio cada mañana y publica las que tocan.
import datetime as _dt
_HOY = (_dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(hours=5)).date().isoformat()
GUIAS_PROGRAMADAS = [g for g in GUIAS if g['date'] > _HOY]
GUIAS = [g for g in GUIAS if g['date'] <= _HOY]


def guia_page(g, IMG):
    url = f"https://spacetorise.com/guias/{g['slug']}/"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": g['h1'], "description": g['desc'],
           "image": f"https://spacetorise.com{IMG}{g['img']}", "datePublished": g['date'], "dateModified": g.get('updated', g['date']),
           "inLanguage": "es-CO", "mainEntityOfPage": url,
           "author": {"@id": "https://spacetorise.com/#org"}, "publisher": {"@id": "https://spacetorise.com/#org"},
           "about": [{"@type": "Thing", "name": "Hipnosis clínica"}, {"@type": "Thing", "name": "Hipnoterapia RTT"}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g['faq']]}
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (art, faq))
    body = f"""<section class="portal pad-s"><div class="wrap">
  <article class="article">
    <header class="article__head">
      <a class="kicker fade" href="/guias/">Guías · Hipnoterapia</a>
      <h1 class="display-m lines" style="margin:14px 0 18px">{g['h1']}</h1>
      <p class="small muted fade d1">{g['date_h']} · {g['read']} · Space to Rise</p>
    </header>
    <figure class="article__img fade d2"><img src="{IMG}{g['img']}" alt="{html.escape(g['h1'])}" loading="eager"></figure>
    <div class="article__body">{g['body']}</div>
  </article>
</div></section>"""
    return dict(title=g['title'], desc=g['desc'], body=body, ld=ld, og=None,
                cta_title="Tu transformación empieza con una conversación",
                cta_sub="Agenda una llamada inicial de 20 minutos, sin costo, y resolvemos juntas si la hipnoterapia RTT es para ti.")


def guias_index(IMG):
    cards = ''.join(f"""<a class="gcard fade" href="/guias/{g['slug']}/"><div class="gcard__img"><img src="{IMG}{g['img']}" alt="{html.escape(g['h1'])}" loading="lazy"></div><div class="gcard__body"><span class="kicker">{g['date_h']} · {g['read']}</span><h2>{g['h1']}</h2><p>{g['card']}</p><span class="gcard__more">Leer la guía →</span></div></a>""" for g in sorted(GUIAS, key=lambda x: x['date'], reverse=True))
    body = f"""<section class="portal pad-s"><div class="wrap">
  <div class="narrow center" style="margin:0 auto clamp(28px,4vw,48px)"><span class="kicker fade">Guías</span><h1 class="display-m lines" style="margin:14px 0 18px">Guías sobre hipnosis, hipnoterapia y bienestar</h1><p class="muted fade d1">Respuestas claras a las preguntas más comunes sobre hipnosis clínica, hipnoterapia RTT y autohipnosis, escritas por el equipo de Space to Rise.</p></div>
  <div class="gcards">{cards}</div>
</div></section>"""
    return dict(title="Guías de hipnosis clínica e hipnoterapia RTT | Space to Rise",
                desc="Guías claras sobre hipnosis clínica, hipnoterapia RTT y autohipnosis: qué es, para qué sirve, riesgos, precios y cómo elegir a tu hipnoterapeuta en Bogotá y online.",
                body=body)
