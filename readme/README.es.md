# Bot MeshCore para Home Assistant

[![tests](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/actions/workflows/tests.yml)

*[English](../README.md) · [Nederlands](README.nl.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Dansk](README.da.md) · [Español](README.es.md)*

> **Basado en [agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot)** de Adam Gessaman y otros (MIT).
> Este repositorio lo convierte en complementos de Home Assistant y añade sus propios comandos, juegos y una capa de Home Assistant.
> No forma parte oficial de ese proyecto; ver [Gracias](#gracias).

Complementos de Home Assistant para una malla MeshCore: un **bot** con más de 80 comandos (tiempo, tráfico, transporte
público, números de emergencia, juegos, F1, deporte, ...) y un **proxy** para que el bot y la integración
[meshcore-ha](https://github.com/meshcore-dev/meshcore-ha) puedan compartir la misma radio USB. Muchos comandos extra
usan datos abiertos de los Países Bajos y Bélgica; el bot responde en neerlandés, inglés, alemán, francés, danés o español.

| Complemento | Qué hace |
|---|---|
| [MeshCore Proxy](../meshcore-proxy/) | Comparte una radio (USB, o un companion WiFi) por TCP, para que meshcore-ha y el bot la usen a la vez. |
| [MeshCore Bot](../meshcore-bot/) | [agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot) como complemento: toda la configuración en Home Assistant y en el panel, un panel en la barra lateral de HA, room server, webhook, notificaciones y muchos comandos y juegos extra. |

```
                    ┌──────────────┐
  radio USB ──────► │ MeshCore     │ ◄────── meshcore-ha (integración, opcional)
                    │ Proxy :5010  │ ◄────── MeshCore Bot (complemento)
                    └──────────────┘
```

## Qué necesitas

- **Home Assistant OS o Supervised** (los complementos necesitan el Supervisor).
- **Una radio MeshCore con el firmware companion**: por USB en la máquina donde funciona Home Assistant, o un companion
  WiFi en tu red (útil si Home Assistant funciona en Proxmox u otra máquina virtual; ver INSTALL.md). Con una antena para
  tu banda (868 MHz en Europa). Por ejemplo el
  [Seeed XIAO ESP32S3 + Wio-SX1262](https://www.seeedstudio.com/XIAO-ESP32S3-for-Meshtastic-LoRa-with-3D-Printed-Enclosure-p-6314.html)
  con firmware del [proyecto MeshCore](https://github.com/meshcore-dev/MeshCore).
- **Opcional**, para funciones extra (desactivadas por defecto, se activan por partes en la página *Plugins* del panel):
  [meshcore-ha](https://github.com/meshcore-dev/meshcore-ha) (estado de tu repetidor, `rptr`),
  la integración HACS *f1_sensor* (el canal de F1 y el juego de pronósticos), tu propio room server (notificaciones y chat).

## Instalación en resumen

Pulsa el botón para añadir este repositorio a tu Home Assistant, o sigue el paso 1:

[![Añadir el repositorio a Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fvipje%2FMeshcore-bot-for-Home-Assistant)

1. En Home Assistant: **Ajustes → Complementos → Tienda de complementos → ⋮ → Repositorios**, añade
   `https://github.com/vipje/Meshcore-bot-for-Home-Assistant`.
2. Instala **MeshCore Proxy**, elige tu radio en *Serial port* e inícialo.
3. Instala **MeshCore Bot**, rellena al menos el nombre del bot y tu propia *Admin public key*, e inícialo.
4. Abre el panel en la barra lateral de HA y sigue el **asistente de configuración** (el aviso de arriba, o
   *Settings → Setup*): los canales donde responde el bot (leídos de tu radio), qué grupos de comandos están activos y
   algunos extras, en una sola página. Todo se puede ajustar después en la página *Plugins*.

Elige `es` en **Language** (en las opciones del complemento) para que el bot responda en español.

**Paso a paso, con explicaciones: [INSTALL.md](../INSTALL.md)** (en inglés; en neerlandés: [INSTALL.nl.md](../INSTALL.nl.md)).
Todas las opciones están en la pestaña **Documentación** de cada complemento.

## Capturas de pantalla

*Plugins*: una tarjeta por comando y servicio (aquí el aviso del canal público)

![Plugins](../docs/images/plugins.png)

*Juegos*: todas las clasificaciones, sin bots (nombres difuminados aquí)

![Juegos](../docs/images/games.png)

*Radar de canales*: qué canales hashtag están activos alrededor del bot

![Radar de canales](../docs/images/radar.png)

## Compartir la malla con otros bots

Una malla es tiempo de aire compartido. Cuando varios bots sirven la misma región, no deben tapar a las personas ni
taparse entre ellos. Este complemento está hecho para eso:

- **Reconocible.** El nombre del bot siempre termina en `|🤖` (`MeshCore` se convierte en `MeshCore|🤖`), así todos ven que un mensaje viene de un bot.
- **Reconoce a otros bots** por el emoji de robot o la palabra "bot" en el nombre (`Name|🤖`, `DX1ABC-BOT`, `Echobot`;
  `Botond` o `Abbott` siguen siendo personas). También puedes marcar nombres a mano en la página *Bots* del panel.
- **Nunca responde a otro bot.** Los comandos que escribe otro bot en un canal se ignoran, así dos bots no pueden
  responderse sin fin. La bienvenida nunca saluda a bots, y los bots quedan fuera de todas las clasificaciones y juegos.
- **Deja el canal público a las personas.** Puedes convertir un canal concurrido en un "canal de aviso" (tarjeta
  *ChannelHint*): allí no se ejecutan comandos. Quien escribe un comando recibe una breve indicación hacia tus canales de
  bot. El bot espera primero de 15 a 23 segundos y no dice nada si otro bot ya ha reaccionado.
- **Responde como máximo cada 4 segundos** en total, y divide las respuestas largas con una pausa.
- **Solo responde el bot más cercano.** Cuando varios bots de este complemento (con la red de bots activada) oyen el
  mismo comando de información (`test`, `ping`, `path`, `trace`, `wx`, ...), solo responde el más cercano al remitente.

Lo que **no** hace: cuando tu bot y un bot de otro tipo escuchan el mismo canal de comandos, responden los dos. Así que
antes de empezar, pregunta en tu región qué canales ya atiende un bot, y dale a tu bot sus propios canales (por ejemplo
`#bot`, `#test`) o acuerda con el otro dueño quién responde dónde.

## Red de bots

Los bots con este complemento pueden compartir lo que oye su radio (nodos oídos, cuánto tráfico hay, nombres de canales)
por internet, sin tiempo de aire y a cualquier distancia. Está desactivada por defecto: para unirte, activa la tarjeta
**BotNetwork** en la página Plugins del panel y reinicia el complemento (desactívala para salir). Lo que se comparte:
números (nodos oídos, mensajes, comandos), la configuración de radio, la versión del complemento, nombres de bots y
nombres de canales hashtag - nunca el contenido de los mensajes, nombres de personas ni claves. Si quieres, preséntate
con el formulario **Join the bot network** ([nuevo issue](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/issues/new/choose)),
para que otros añadan tu bot a su lista de confianza.

## Recuento de instalaciones

Para saber cuántas instalaciones funcionan, el bot envía **una vez al día un mensaje anónimo** al servidor del
mantenedor (`mqtt.vipje.nl`, el mismo que la red de bots): un número aleatorio creado en el primer arranque, la versión
del complemento, la fecha, el idioma del bot, el tipo de procesador (p. ej. aarch64), cómo llega el bot a la radio
(serie, BLE o TCP) y qué tarjetas están activadas o no (sus nombres como en el complemento, p. ej. P2000), cuántos días
lleva funcionando la instalación, y cuántos errores y avisos registró el bot ayer (solo los dos números). Nada más - ni
el nombre de tu bot, ni claves, canales, la dirección de tu radio, tu ubicación o nada de la malla - y sin tiempo de
aire. Como con cualquier conexión a internet, el servidor ve tu dirección IP. Está **activado por defecto**; desactiva
la tarjeta **InstallCount** en la página Plugins del panel para no enviar nada.

## Comandos

La lista completa de comandos está en **[COMMANDS.es.md](../commands/COMMANDS.es.md)** (también en
[Nederlands](../commands/COMMANDS.md), [English](../commands/COMMANDS.en.md), [Deutsch](../commands/COMMANDS.de.md), [Français](../commands/COMMANDS.fr.md) y
[Dansk](../commands/COMMANDS.da.md)). En la malla también puedes escribir `help`: el bot envía el enlace a esa lista, y
`help <comando>` explica un comando.

Las variables que puedes usar en la respuesta de `test` y en las respuestas por palabra clave (`{sender}`, `{snr}`,
`{hops_label}`, ...) están en **[PLACEHOLDERS.en.md](../PLACEHOLDERS.en.md)** (en neerlandés: [PLACEHOLDERS.md](../PLACEHOLDERS.md)).

## Gracias

Este proyecto se apoya en el trabajo de otros:

- **[agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot)** de Adam Gessaman y otros (MIT): el propio bot,
  con sus comandos, su panel y toda su configuración (`config.ini.example`). Este complemento usa una versión fija
  (v1.3.0) y la adapta al compilar con pequeños parches documentados (`meshcore-bot/local_patches/`). Las preguntas sobre
  el bot en sí van allí; las preguntas sobre estos complementos, aquí.
- **[MeshCore](https://github.com/meshcore-dev/MeshCore)**: el firmware y el protocolo de la red en malla, y las
  bibliotecas de Python [meshcore_py](https://github.com/meshcore-dev/meshcore_py) y
  [meshcore-cli](https://github.com/meshcore-dev/meshcore-cli) que usa el bot para hablar con la radio.
- **[meshcore-ha](https://github.com/meshcore-dev/meshcore-ha)** y **[MeshCore Chat](https://github.com/mwolter805/meshcore-ha-chat)**:
  la integración de Home Assistant y el panel de chat con los que funcionan estos complementos.
- **Datos abiertos** para los comandos extra: RDW (matrículas), NDW (atascos y obras), OVapi (transporte público), KNMI
  (avisos meteorológicos, terremotos), Rijkswaterstaat (niveles de agua), CBS (precios del combustible), EnergyZero
  (precio de la electricidad), Buienradar (lluvia), OpenStreetMap / Overpass (desfibriladores, puntos de carga), Safecast
  (radiación), Nager.Date (festivos), Open Trivia DB (quiz), Storingradar (averías) y ESPN (deporte).
- **Traducción al español** de [Watanakas](https://github.com/Watanakas).

Licencia: MIT, ver [LICENSE](../LICENSE). El bot original tiene su propia licencia MIT.
