# Comandos del bot MeshCore

*[Nederlands](COMMANDS.md) · [English](COMMANDS.en.md) · [Deutsch](COMMANDS.de.md) · [Français](COMMANDS.fr.md) · [Dansk](COMMANDS.da.md) · [Español](COMMANDS.es.md)*

Así los usa el bot **Vip|HA|🤖**; tu propio bot funciona igual, con los canales que tú elijas.

El bot responde en el idioma en que escribes: neerlandés, inglés, alemán, francés, danés o español. Las palabras de los
comandos son las mismas en todos los idiomas (muchas son neerlandesas, como `pad`, `buien` o `herinner`).

**Cómo usarlos:** escribe el comando en `#bot` o `#test`, o envíaselo al bot por DM. En el canal público (canal 0) el
bot no responde a comandos. Más sobre un comando: `help <comando>`, por ejemplo `help dx`.

Signos: **DM** = solo por mensaje directo · **#f1** = en el canal #f1 o por DM · 🌐 = necesita internet

## Contenido

- [Básicos y ayuda](#básicos-y-ayuda)
- [Mesh y radio](#mesh-y-radio)
- [Juegos y comunidad](#juegos-y-comunidad)
- [Farming Idle](#farming-idle)
- [Fórmula 1](#fórmula-1)
- [Útil (Países Bajos y Bélgica)](#útil-países-bajos-y-bélgica)
- [Tiempo, sol y espacio](#tiempo-sol-y-espacio)
- [Diversión](#diversión)
- [Deporte](#deporte)
- [Administración](#administración)

## Básicos y ayuda

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `ping` | `ping` | Prueba rápida: el bot responde 'Pong!' con los saltos, el repetidor por el que llegó, SNR, RSSI y tiempo de viaje. |
| `test`<br><sub>también: t</sub> | `test [frase]` | Datos de conexión de tu mensaje: ruta, bytes por salto (1, 2 o 3), SNR, RSSI y hora. |
| `hello`<br><sub>también: hi, hey, hola, bonjour, ...</sub> | `hello` | Te devuelve el saludo (estilo robot). Ojo: 'hallo' no está entre ellos. |
| `help` | `help  /  help 2  /  help dx` | Lista de comandos por página, o ayuda sobre un comando. |
| `helpall` | `helpall` | La lista completa de comandos, cada vez la página siguiente. |
| `cmd`<br><sub>también: cmds, commands</sub> | `cmd` | Lista corta de los comandos disponibles. |
| `version`<br><sub>también: ver</sub> | `version` | Qué versión del bot está funcionando. |
| `contact` | `contact` | Datos de contacto del bot. |
| `channels`<br><sub>también: channel</sub> | `channels [list\|#canal]` | Resumen de los canales hashtag conocidos. |
| `dm` | `dm` | Escrito en un canal: el bot te envía un DM, para que a partir de ahí lo uses en privado. |
| `info bot`<br><sub>también: infobot</sub> | `info bot` | Qué es este bot y qué necesitas para tener uno propio. **DM** |
| `post`<br><sub>también: mail</sub> | `post Bob nos vemos el sábado`  /  `post @[Dirk Jan] ¿me llamas?`  /  `post` | Buzón: un mensaje para alguien que no está. En cuanto el bot vuelve a oír a esa persona, se lo envía por DM (válido 7 días, como máximo 3 en espera por remitente). `post` solo muestra lo tuyo que sigue esperando. |
| `ha` | `ha`  /  `ha salón temperatura`  /  `ha luz jardín on` | Home Assistant por la malla, **solo para el administrador del bot** (clave en *Admin public keys*). Solo lo que está en la tarjeta *Ha_Command*: una fila por entidad con la palabra que escribes después de `ha` (p. ej. `feest` para switch.feest_verlichting: `ha feest aan`). `ha feest` solo lo alterna; `ha feest status` solo muestra el estado. Grupos (campo *Groups* en la tarjeta): `ha tuin uit` apaga todo el grupo tuin. No aparece en `help`. **DM** |

## Mesh y radio

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `pad` | `pad` | La ruta de tu mensaje en una línea: saltos, km y repetidores (? = suposición). |
| `sig`<br><sub>también: signaal</sub> | `sig` | SNR, RSSI y saltos de tu mensaje con una valoración (buena/regular/débil). Útil al ajustar una antena. |
| `path`<br><sub>también: decode, route</sub> | `path  /  path 4a,c2,8c` | Versión larga de la ruta: cada repetidor en su propia línea. Las respuestas largas llevan (1/2), (2/2). Con *Max hops shown* en la tarjeta *path* siempre es un solo mensaje: ese número de saltos, o menos si no caben, y "+N saltos más". |
| `trace`<br><sub>también: tracer, tracert</sub> | `trace [ruta]` | Traza a lo largo de una ruta (ida y vuelta), con la señal en cada paso. Sin ruta: la ruta de tu mensaje de ida y vuelta. Las rutas largas (muchos saltos) fallan más; `tracer da,69` prueba un tramo corto. |
| `discover` | `discover` | Los repetidores que el bot oye directamente (0 saltos), la mejor señal primero. No transmite nada él mismo. |
| `multitest`<br><sub>también: mt</sub> | `multitest` | Escucha 6 segundos y muestra cada ruta por la que llegó tu mensaje. |
| `prefix`<br><sub>también: lookup</sub> | `prefix 4a` | Qué repetidores tienen un prefijo dado, con su ubicación. 🌐 |
| `meshkaart`<br><sub>también: nodes</sub> | `meshkaart` | Cuántos nodos, repetidores y rooms oye el bot (24 horas, 7 días, desde siempre). |
| `whois` | `whois <nombre o clave>` | Ficha de un nodo conocido, con nivel y título en el Mesh RPG. |
| `rptr` | `rptr  /  rptr buren  /  rptr accu 7d` | Estado del repetidor del administrador: batería, tiempo encendido, tiempo de aire, vecinos. |
| `stats` | `stats [messages\|channels\|paths\|adverts]` | Estadísticas de las últimas 24 horas. |
| `topu` | `topu  /  topu 7` | Top 5 de los usuarios más activos (24 horas o N días), sin bots. |
| `topr` | `topr  /  topr 7` | Top 3 de los repetidores con más tráfico. |
| `topc` | `topc  /  topc 7` | Top 5 de los comandos más usados. |
| `uptime` | `uptime` | Cuánto tiempo lleva funcionando el bot. |
| `advert` | `advert` | El bot envía un advert en flood, para volver a aparecer en los mapas de los demás (como máximo una vez por hora). **DM** |
| `schedule` | `schedule` | Los próximos mensajes programados y cada cuánto se anuncia el bot. |

## Juegos y comunidad

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `dx` | `dx  /  dx top [week\|maand\|ooit]  /  dx ik` | Caza de DX: récords del mensaje con más saltos, por semana, mes y de siempre. |
| `xp`<br><sub>también: level</sub> | `xp  /  xp <nombre>  /  xp top [week]` | Mesh RPG: XP, nivel y título. Ganas XP con mensajes, comandos, check-ins, karma y DX. |
| `badge`<br><sub>también: badges</sub> | `badge  /  badge <nombre>` | Mesh RPG: los hitos que has alcanzado (mensajes, días activos, saltos, rachas, karma, niveles). |
| `karma`<br><sub>también: topkarma</sub> | `karma <nombre>  /  karma  /  karma top` | Da las gracias a alguien con un punto (máximo 3 al día, no a ti mismo ni a un bot). |
| `checkin`<br><sub>también: meld, inchecken</sub> | `checkin  /  checkin top` | Haz check-in cada día y construye una racha. |
| `voorspel` | `voorspel  /  voorspel nieuw ¿Pregunta? \| sí \| no  /  voorspel 1` | Juego de pronósticos sobre cualquier pregunta. Preguntar y responder por DM; 1 punto por respuesta correcta. |
| `peiling`<br><sub>también: kies</sub> | `peiling ¿Dónde comemos? \| pizza \| patatas  →  kies 2` | Encuesta de opción múltiple en un canal (2 a 5 opciones), vota con kies <nr>. |
| `stem`<br><sub>también: poll, ja, nee</sub> | `stem 15m ¿pizza esta noche?  →  ja / nee` | Votación sí/no en un canal. |
| `prikbord` | `prikbord  /  prikbord presto una bomba  /  prikbord weg 3` | Tablón de anuncios: mensajes cortos que se quedan 7 días. |
| `quiz` | `quiz` | Pregunta de quiz en el canal. |
| `hangman` | `hangman` | El ahorcado en el canal. |
| `dice` | `dice 2d6` | Tirar dados. |
| `roll` | `roll 100` | Número al azar de 1 hasta el número. |
| `magic8` | `magic8 ¿Seguirá seco?` | La bola mágica 8 responde a una pregunta de sí/no. |

## Farming Idle

Un juego de granja que juegas **por DM** con el bot (así el bot sabe que eres tú). Escribe `farm` en un canal y el bot
te envía un DM; responde allí con `farm start`. Siembra cultivos, cosecha, transfórmalos en tu taller en algo que valga
más, vende, ahorra en el banco y sube del nivel 1 al 10.

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `farm` | `farm` | Tu situación: nivel, monedas, banco, qué está maduro y cuándo lo estará el resto. **DM** |
| `farm start` | `farm start` | Empieza tu granja: 4 campos y 200 monedas. **DM** |
| `farm shop`<br><sub>también: winkel, seeds</sub> | `farm shop`  /  `farm shop tomaat`  /  `farm seeds tomaat 5` | La tienda de semillas: lo que puedes comprar en tu nivel (precio, tiempo de crecimiento, número de cosechas), todo sobre un cultivo, o compra semillas para tu granero (siembra después o vende en el mercado). **DM** |
| `farm sow`<br><sub>también: plant, zaai</sub> | `farm sow tomato 4` | Siembra en tus campos vacíos. Primero tus propias semillas, el resto lo compras. **DM** |
| `farm harvest`<br><sub>también: oogst</sub> | `farm harvest` | Cosecha todo lo maduro; va a tu granero. Una planta da varias cosechas (tomate 10x) y vuelve a crecer después de cada una; el campo solo queda vacío cuando se agota. **DM** |
| `farm clear`<br><sub>también: ruim</sub> | `farm clear tomaat`  /  `farm clear 2`  /  `farm clear all` | Despeja campos para sembrar otra cosa (las plantas se pierden). **DM** |
| `farm barn` | `farm barn` | Qué hay en tu granero: cosechas, productos y semillas. **DM** |
| `farm sell` | `farm sell`  /  `farm sell jam` | Vender todo, o un solo tipo. **DM** |
| `farm make`<br><sub>también: verwerk</sub> | `farm make soup 2` | Haz un producto con tus cosechas en el taller (ver la tabla). **DM** |
| `farm bank` | `farm bank`  /  `farm deposit 500`  /  `farm withdraw all` | Tus ahorros: 1 % de interés al día (máximo 500 al día), a salvo del carterista. **DM** |
| `farm upgrade` | `farm upgrade`  /  `farm upgrade greenhouse` | Un campo más, un invernadero mejor (más rápido), mejor tierra (cosechas más grandes) o un taller más grande. **DM** |
| `farm give` | `farm give Alex 100` | Dar monedas a otro granjero. **DM** |
| `farm task` | `farm task` | La tarea del día (la misma para todos: cosechar, fabricar o vender; cuánto depende de tu nivel) y tu progreso. Premio: monedas, XP de granja y 5 XP del Mesh RPG. **DM** |
| `farm market` | `farm market` | Lo que ofrecen otros granjeros, y lo que compra el propio mercado (*Market buys*). También funciona en `#games`. |
| `farm deliver` | `farm deliver jam 5` | Vende al mercado cuando pide algo: recibes al momento el precio del mercado (a menudo más que con `farm sell`). Cuenta para una tarea de venta. **DM** |
| `farm offer` | `farm offer jam 3 60` | Pon cosechas o productos a la venta en el mercado (cantidad, precio por unidad), válido 3 días. **DM** |
| `farm buy`<br><sub>también: cancel</sub> | `farm buy 2`  /  `farm cancel 2` | Compra la oferta 2 del mercado, o retira tu propia oferta. **DM** |
| `farm top` | `farm top` | Los granjeros más ricos (monedas + banco). También funciona en `#games`. |
| `farm season`<br><sub>también: seizoen</sub> | `farm season` | La temporada (un mes, o una semana si el administrador lo elige): el top 5 en XP de granja de esta temporada, tu puesto y los días que quedan. El top 3 recibe monedas; el resultado se publica en `#games`. **DM** |

**Cultivos y productos**

| Nivel | Cultivo | Semilla | Crece | Rendimiento por cosecha | Cosechas | Se convierte en |
|---|---|---|---|---|---|---|
| 1 | tomate | 20 | 1 h | 2–4 × 3 | 10× | sopa de tomate (4 tomates, 1 h), pasta (8 tomates, 3 h) |
| 2 | fresa | 60 | 2 h | 3–5 × 6 | 8× | mermelada (5 fresas, 2 h) |
| 3 | calabaza | 150 | 4 h | 1–2 × 40 | 6× | farol de calabaza (1 calabaza, 1 h) |
| 4 | hierba | 300 | 6 h | 2–3 × 50 | 5× | porro (2 hierba, 1 h) |
| 5 | uva | 500 | 8 h | 4–6 × 45 | 8× | vino (6 uvas, 12 h) |
| 6 | girasol | 800 | 10 h | 3–5 × 95 | 6× | aceite (3 girasoles, 4 h) |
| 7 | manzana | 1200 | 12 h | 5–7 × 100 | 10× | tarta de manzana (4 manzanas, 3 h) |
| 8 | lúpulo | 2000 | 16 h | 4–6 × 210 | 8× | cerveza (3 lúpulo, 8 h) |
| 9 | café | 3500 | 20 h | 3–5 × 430 | 8× | espresso (2 café, 2 h) |
| 10 | cacao | 6000 | 24 h | 3–5 × 700 | 8× | chocolate (2 cacao, 6 h) |

- Rendimiento: número de piezas × precio de venta por pieza. Tras la última cosecha la planta se agota y el campo queda vacío.
- Cada pieza cosechada tiene un 1 % de probabilidad de dar una **semilla**: una semilla gratis para la próxima vez.
- Tu nivel sube con la XP de cosechar y transformar; cada nivel trae un cultivo nuevo.
- A veces pasa algo al cosechar: una **cosecha récord** (doble), una **tormenta** (un campo perdido), un **carterista**
  (10 % de tus monedas, no del banco) o una **inspección** cuando cosechas hierba.
- Cada mañana a las 06:00 el bot publica la tarea del día en `#games`, a las 12:00 lo que compra el mercado (solo si hay
  un pedido abierto) y a las 14:00 una invitación a jugar (tarjeta *FarmDaily*).
- El dueño de un bot puede desactivar cultivos (tarjeta *farm*), por ejemplo la hierba.

## Fórmula 1

Funciona en el canal `#f1` y por DM. Los datos vienen de la integración F1 de Home Assistant (f1_sensor).

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `f1`<br><sub>también: next</sub> | `f1` | La próxima carrera: nombre, lugar y los horarios del fin de semana. **#f1** |
| `f1 standings`<br><sub>también: stand, wk</sub> | `f1 standings` | Campeonato de pilotos (top 10). **#f1** |
| `f1 constructors`<br><sub>también: team, teams</sub> | `f1 constructors` | Campeonato de constructores (top 10). **#f1** |
| `f1 driver`<br><sub>también: coureur</sub> | `f1 driver VER`  /  `f1 driver verstappen`  /  `f1 driver 1` | Un piloto: puesto en el campeonato, puntos, victorias, equipo y número. **#f1** |
| `f1 result`<br><sub>también: uitslag</sub> | `f1 result` | Resultado de la última carrera. **#f1** |
| `f1 sprint` | `f1 sprint` | Resultado de la última carrera sprint. **#f1** |
| `f1 weekend`<br><sub>también: schedule, times</sub> | `f1 weekend` | Todas las sesiones del próximo fin de semana de carrera en tu hora: libres, clasificación, sprint y carrera. **#f1** |
| `f1 grid`<br><sub>también: start</sub> | `f1 grid` | La parrilla de salida (top 10) tras la clasificación; antes, el bot dice cuándo es la clasificación. **#f1** |
| `f1 calendar`<br><sub>también: kalender, races</sub> | `f1 calendar` | Las próximas carreras con fecha y hora. **#f1** |
| `f1 live`<br><sub>también: now, nu</sub> | `f1 live` | Durante una sesión: qué sesión, vuelta, bandera y la cabeza de carrera. **#f1** |
| `f1 weather`<br><sub>también: weer</sub> | `f1 weather` | Durante una sesión: temperatura del aire y de la pista, humedad, viento y si llueve. **#f1** |
| `f1 pit`<br><sub>también: pitstops</sub> | `f1 pit` | Durante una sesión: las últimas paradas en boxes con vuelta y tiempo parado. **#f1** |
| `f1 predict`<br><sub>también: voorspel</sub> | `f1 predict VER`  /  `f1 predict VER NOR LEC` | Pronostica el ganador, o tu top 3 en orden, con el código de tres letras. **DM** |
| `f1 game`<br><sub>también: spel, punten</sub> | `f1 game` | Clasificación del juego de pronósticos de esta temporada. **#f1** |
| `f1 me`<br><sub>también: ik</sub> | `f1 me` | Tus puntos, tu puesto y tu pronóstico para la próxima carrera. **DM** |

`f1 live`, `f1 weather` y `f1 pit` solo funcionan durante una sesión. Fuera de ella, el bot dice cuánto falta para la
próxima sesión, por ejemplo "La clasificación empieza en 2:15 h".

**El juego de pronósticos**
- Pronosticas por DM al bot (lleva tu clave, así nadie puede jugar en tu nombre).
- Puedes cambiar tu pronóstico hasta que empiece la primera clasificación del fin de semana; cuenta el último.
- **Solo el ganador** (`f1 predict VER`): acierto = **5 puntos**, tu piloto quedó 2.º o 3.º = **2 puntos**.
- **Tu top 3** (`f1 predict VER NOR LEC`): por piloto en el puesto correcto **5 puntos**, en el top 3 pero en otro puesto
  **2 puntos**, y **3 puntos extra** si los tres son exactos. Así que como máximo 18 puntos por carrera.
- Los puntos se suman después de la carrera; `f1 game` muestra la clasificación. Cada bot puede cambiar los puntos (tarjeta *F1*).

## Útil (Países Bajos y Bélgica)

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `herinner`<br><sub>también: remind</sub> | `herinner 30m pizza  /  herinner 18:30 antena  /  herinner lijst` | Recordatorio personal, recibes un DM a la hora que elegiste. **DM** |
| `noodnummers`<br><sub>también: nood</sub> | `noodnummers` | El 112 y los números de ayuda regionales. Si lo preguntas en un canal, la respuesta llega por DM. |
| `aed` | `aed Heerlen` | Los desfibriladores (DEA) más cercanos. Si lo preguntas en un canal, la respuesta llega por DM. 🌐 |
| `p2000` | `p2000`, `p2000 3`, `p2000 spoed`, `p2000 heerlen`, `p2000 vandaag` | Avisos de los servicios de emergencia neerlandeses a petición: los últimos, un lugar, solo los urgentes, o el recuento de 24 horas. Solo en el canal P2000 y por DM (tarjeta **P2000**). 🌐 |
| `buien`<br><sub>también: buienradar</sub> | `buien  /  buien Weert` | Lluvia en las próximas 2 horas, cada 10 minutos (Buienradar). 🌐 |
| `weerwaarschuwing`<br><sub>también: gladheid</sub> | `weerwaarschuwing` | Aviso meteorológico actual del KNMI. 🌐 |
| `beving` | `beving` | Terremotos recientes en los Países Bajos y alrededores (KNMI). 🌐 |
| `storing` | `storing kpn` | Averías en un operador de telecomunicaciones. 🌐 |
| `file` | `file Maastricht` | Atascos y accidentes cerca de un lugar. 🌐 |
| `wegwerk` | `wegwerk Sittard` | Obras en la carretera cerca de un lugar. 🌐 |
| `ov` | `ov Heerlen station` | Próximas salidas del transporte público. 🌐 |
| `tanken` | `tanken` | Los precios medios nacionales del combustible de hoy (CBS). 🌐 |
| `laadpaal` | `laadpaal Kerkrade` | Puntos de carga cercanos. 🌐 |
| `energieprijs` | `energieprijs` | Precio dinámico actual de la electricidad. 🌐 |
| `waterstand` | `waterstand` | Nivel del río Mosa. 🌐 |
| `straling` | `straling Maastricht` | Nivel orientativo de radiación. 🌐 |
| `kenteken` | `kenteken HDJ-60-R` | Consultar una matrícula neerlandesa (RDW). Las matrículas belgas y alemanas no están disponibles (no hay fuente gratuita). 🌐 |
| `feestdag`<br><sub>también: vandaag</sub> | `feestdag` | Días festivos en los Países Bajos y Bélgica. |

## Tiempo, sol y espacio

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `wx`<br><sub>también: weather</sub> | `wx Heerlen  /  wx Heerlen 7d` | Previsión del tiempo para un lugar. 🌐 |
| `rain`<br><sub>también: nowcast, snow</sub> | `rain Heerlen` | Cuándo lloverá o nevará (también fuera de NL/BE). 🌐 |
| `aqi`<br><sub>también: air, airquality</sub> | `aqi Maastricht` | Calidad del aire para un lugar. 🌐 |
| `sun` | `sun` | Salida y puesta del sol. |
| `moon` | `moon` | Fase lunar y salida/puesta de la luna. |
| `aurora`<br><sub>también: kp</sub> | `aurora` | Previsión de auroras boreales (índice KP). 🌐 |
| `solar` | `solar` | Actividad solar y bandas de HF. 🌐 |
| `hfcond` | `hfcond` | Condiciones de propagación en HF para radioaficionados. 🌐 |
| `solarforecast`<br><sub>también: sf</sub> | `sf Heerlen 4000` | Producción esperada de paneles solares. 🌐 |
| `satpass` | `satpass iss` | Cuándo pasa un satélite. 🌐 |
| `airplanes`<br><sub>también: planes, aircraft</sub> | `airplanes`  /  `airplanes here`  /  `airplanes 50.9,5.9` | Aviones sobre el bot (o un lugar), con altitud y tipo. Desactivado por defecto (tarjeta *airplanes*). Las unidades se eligen en esa tarjeta: métrico, imperial o aviación. 🌐 |
| `alert`<br><sub>también: incident</sub> | `alert <lugar>` | Incidentes de emergencia activos (PulsePoint, sobre todo en EE. UU.). 🌐 |
| `gwx`<br><sub>también: globalweather, gwxa</sub> | `gwx Tokyo`  /  `gwx Tokyo 3d` | El tiempo para cualquier lugar del mundo (Open-Meteo). Con su propia tarjeta *gwx* desde la 1.7.0. 🌐 |

## Diversión

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `weetje`<br><sub>también: wistje</sub> | `weetje` | Un dato curioso al azar (en neerlandés). |
| `quote`<br><sub>también: citaat</sub> | `quote` | Una cita al azar. |
| `joke`<br><sub>también: jokes</sub> | `joke` | Un chiste al azar. 🌐 |
| `dadjoke` | `dadjoke` | Un chiste malo de los de siempre. 🌐 |
| `morse` | `morse SOS` | Texto a código Morse y al revés. |
| `sudo`<br><sub>también: ls -la, rm -rf, ...</sub> | `sudo make coffee` | Finge que estás hackeando el ordenador de un villano. |
| `catfact`<br><sub>también: cat, meow</sub> | `catfact` | Un dato sobre gatos (comando oculto). 🌐 |

## Deporte

Resultados, calendario y clasificaciones: fútbol (Países Bajos, Europa, UEFA y FIFA), deportes de EE. UU. (NFL, NBA,
MLB, NHL, MLS, ...) y NCAA. Cada comando tiene una palabra en cada idioma. Los equipos por defecto, un equipo por canal y
las competiciones que conoce el bot están en la tarjeta *uitslag*. Datos de ESPN.

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `sports`<br><sub>también: score, scores</sub> | `sports ajax` | Resultados y calendario deportivos. 🌐 |
| `uitslag`<br><sub>también: result, results, ergebnis, resultat, resultado</sub> | `resultado barcelona`, `resultado laliga` | Último resultado o marcador en directo de un equipo o una competición: fútbol (NL, Europa, UEFA), deportes de EE. UU. y NCAA. Sin nada detrás: los equipos de la tarjeta *uitslag*, donde también activas o desactivas grupos de competiciones. 🌐 |
| `programma`<br><sub>también: fixtures, spielplan, calendrier, kampe, calendario</sub> | `calendario barcelona` | Próximos partidos de un equipo (en todas las competiciones) o la próxima jornada de una competición. 🌐 |
| `stand`<br><sub>también: standings, tabelle, classement, stilling, clasificacion</sub> | `clasificacion laliga`, `clasificacion betis` | Top 5 de una competición, o dónde está un equipo; universitario: AP Top 25 y la clasificación de la conferencia. Dos equipos con el mismo nombre: añade la competición, p. ej. `clasificacion psv vrouwen eredivisie`. 🌐 |
| `wc`<br><sub>también: worldcup</sub> | `wc`  /  `wc group A`  /  `wc spain` | Mundial de fútbol: resultados, clasificaciones de grupo y los partidos de un país (solo durante el torneo). 🌐 |

## Administración

Solo para el administrador del bot: las claves en *Admin public keys* (`admin_pubkeys`). Qué comandos son de
administración se define en `admin_commands`; esto es lo predeterminado.

| Comando | Ejemplo | Qué hace |
|---|---|---|
| `status` | `status` | Estado del bot: tiempo encendido, radio, contactos y errores. |
| `botlist`<br><sub>también: botlijst</sub> | `botlist add <nombre>`  /  `botlist check <nombre>` | Marcar un nombre como bot, o como nunca un bot. |
| `cleanup`<br><sub>también: opschonen</sub> | `cleanup`  /  `cleanup stale now` | Limpiar la lista de contactos de la radio. |
| `reload`<br><sub>también: reloadconfig, configreload</sub> | `reload` | Volver a leer la configuración sin reiniciar. **DM** |
| `channelpause`<br><sub>también: channelresume</sub> | `channelpause`  /  `channelresume` | Pausar las respuestas del bot en los canales, o reanudarlas. **DM** |
| `repeater`<br><sub>también: repeaters, rp</sub> | `repeater status` | Gestionar y limpiar los repetidores de la lista de contactos de la radio. **DM** |
| `neighbors`<br><sub>también: neighbours</sub> | `neighbors` | Buscar los vecinos directos del bot (envía una petición por el aire). **DM** |
| `webviewer`<br><sub>también: web, viewer, wv</sub> | `webviewer status` | Gestionar el enlace con el panel. **DM** |
| `feed`<br><sub>también: feeds, rss</sub> | `feed subscribe rss <url> <canal>` | Gestionar feeds RSS y de API. **DM** |
| `announce` | `announce <trigger>` | Enviar un anuncio preparado a los canales (quien esté en la lista de anuncios). **DM** |

La **bienvenida** (tarjeta *greeter*, desactivada por defecto) no tiene comando: el bot saluda él mismo a la gente
nueva en su primer mensaje.

## Juegos, bueno saber

- **XP (Mesh RPG):** 1 por mensaje (máximo 20 al día), 2 por comando (máximo 10 al día), 5 por check-in, 10 por punto de karma que recibes, 5 por salto de tu mejor DX (hasta 10 saltos, así que máximo 50). Lo que escribes en el canal público también cuenta.
- **Canal de juegos:** un bot puede mantener los juegos en un solo canal (tarjeta *GamesChannel*). El bot **Vip|HA|🤖** lo hace: `quiz`, `hangman`, `stem`, `peiling`, `checkin`, `karma`, `voorspel`, `xp` y `dx` funcionan en **`#games`** y por DM; en otros canales el bot te dice adónde ir. La XP sigue contando en todos los canales.
- **Los bots no participan**: no aparecen en las clasificaciones, no pueden pronosticar en el juego de F1, y `xp`, `dx` o `badge` con el nombre de un bot responde que los bots no participan.
- `voorspel`, `herinner` y `f1 voorspel` van por DM: lleva tu clave, así nadie puede jugar en tu nombre.
