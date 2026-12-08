# MeshCore-bot til Home Assistant

[![tests](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/actions/workflows/tests.yml)

*[English](../README.md) · [Nederlands](README.nl.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Dansk](README.da.md) · [Español](README.es.md)*

> **Bygget på [agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot)** af Adam Gessaman og andre (MIT).
> Dette repository gør det til Home Assistant-add-ons og tilføjer egne kommandoer, spil og et Home Assistant-lag.
> Det er ikke en officiel del af det projekt; se [Tak](#tak).

Home Assistant-add-ons til et MeshCore-mesh: en **bot** med mere end 80 kommandoer (vejr, trafik, offentlig transport,
nødnumre, spil, F1, sport, ...) og en **proxy**, så botten og [meshcore-ha](https://github.com/meshcore-dev/meshcore-ha)-
integrationen kan dele den samme USB-radio. Mange ekstra kommandoer bruger hollandske og belgiske åbne data; botten
svarer på hollandsk, engelsk, tysk, fransk, dansk eller spansk.

| Add-on | Hvad den gør |
|---|---|
| [MeshCore Proxy](../meshcore-proxy/) | Deler én radio (USB eller en WiFi-companion) via TCP, så meshcore-ha og botten kan bruge den samtidig. |
| [MeshCore Bot](../meshcore-bot/) | [agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot) som add-on: alle indstillinger i Home Assistant og på dashboardet, et dashboard i HA's sidepanel, room server, webhook, notifikationer og mange ekstra kommandoer og spil. |

```
                    ┌──────────────┐
  USB-radio ──────► │ MeshCore     │ ◄────── meshcore-ha (integration, valgfri)
                    │ Proxy :5010  │ ◄────── MeshCore Bot (add-on)
                    └──────────────┘
```

## Det skal du bruge

- **Home Assistant OS eller Supervised** (add-ons kræver Supervisor).
- **En MeshCore-radio med companion-firmwaren**: via USB på den maskine, der kører Home Assistant, eller en
  WiFi-companion på dit netværk (praktisk, når Home Assistant kører i Proxmox eller en anden VM; se INSTALL.md). Med en
  antenne til dit bånd (868 MHz i Europa). For eksempel
  [Seeed XIAO ESP32S3 + Wio-SX1262](https://www.seeedstudio.com/XIAO-ESP32S3-for-Meshtastic-LoRa-with-3D-Printed-Enclosure-p-6314.html)
  med firmware fra [MeshCore-projektet](https://github.com/meshcore-dev/MeshCore).
- **Valgfrit**, til ekstra funktioner (slået fra som standard, slås til del for del på dashboardets side *Plugins*):
  [meshcore-ha](https://github.com/meshcore-dev/meshcore-ha) (status for din repeater, `rptr`),
  HACS-integrationen *f1_sensor* (F1-kanalen og gættespillet), din egen room server (notifikationer og chat).

## Installation i korte træk

Klik på knappen for at tilføje dette repository til din Home Assistant, eller følg trin 1:

[![Tilføj repository til Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fvipje%2FMeshcore-bot-for-Home-Assistant)

1. I Home Assistant: **Indstillinger → Tilføjelsesprogrammer → Butik → ⋮ → Repositories**, tilføj
   `https://github.com/vipje/Meshcore-bot-for-Home-Assistant`.
2. Installér **MeshCore Proxy**, vælg din radio under *Serial port* og start den.
3. Installér **MeshCore Bot**, udfyld mindst bottens navn og din egen *Admin public key*, og start den.
4. Åbn dashboardet i HA's sidepanel og følg **opsætningsguiden** (banneret øverst, eller *Settings → Setup*): de
   kanaler, botten svarer i (læst fra din radio), hvilke kommandogrupper der er slået til, og et par ekstra ting, på én
   side. Alt kan finjusteres bagefter på siden *Plugins*.

**Trin for trin, med forklaringer: [INSTALL.md](../INSTALL.md)** (på engelsk; på hollandsk: [INSTALL.nl.md](../INSTALL.nl.md)).
Alle indstillinger står under fanen **Dokumentation** i hver add-on.

## Skærmbilleder

*Plugins*: ét kort pr. kommando og tjeneste (her hintet i den offentlige kanal)

![Plugins](../docs/images/plugins.png)

*Spil*: alle stillinger, uden bots (navne sløret her)

![Spil](../docs/images/games.png)

*Kanalradar*: hvilke hashtag-kanaler der er aktive omkring botten

![Kanalradar](../docs/images/radar.png)

## Del meshet med andre bots

Et mesh er delt sendetid. Når flere bots betjener den samme region, skal de hverken overdøve folk eller hinanden. Denne
add-on er bygget til det:

- **Genkendelig.** Bottens navn slutter altid på `|🤖` (`MeshCore` bliver `MeshCore|🤖`), så alle ser, at en besked kommer fra en bot.
- **Genkender andre bots** på robot-emojien eller ordet "bot" i navnet (`Name|🤖`, `DX1ABC-BOT`, `Echobot`; `Botond`
  eller `Abbott` forbliver mennesker). Du kan også markere navne manuelt på dashboardets side *Bots*.
- **Svarer aldrig en anden bot.** Kommandoer, som en anden bot skriver i en kanal, ignoreres, så to bots ikke kan blive
  ved med at svare hinanden. Velkomsten byder aldrig bots velkommen, og bots er udeladt af alle stillinger og spil.
- **Lader den offentlige kanal være til folk.** Du kan gøre en travl kanal til en "hint-kanal" (kortet *ChannelHint*):
  kommandoer kører ikke der. Den, der skriver en kommando, får en kort henvisning til dine botkanaler. Botten venter
  først 15 til 23 sekunder og siger intet, hvis en anden bot allerede har reageret.
- **Svarer højst hvert 4. sekund** i alt, og deler lange svar op med en pause.
- **Kun den nærmeste bot svarer.** Når flere bots med denne add-on (med botnetværket slået til) hører den samme
  infokommando (`test`, `ping`, `path`, `trace`, `wx`, ...), svarer kun den, der er nærmest afsenderen.

Det gør den **ikke**: når din bot og en bot af en anden slags lytter på den samme kommandokanal, svarer begge. Så spørg i
din region, før du starter, hvilke kanaler der allerede betjenes af en bot, og giv din bot sine egne kanaler (for
eksempel `#bot`, `#test`), eller aftal med den anden ejer, hvem der svarer hvor.

## Botnetværk

Bots med denne add-on kan dele, hvad deres radio hører (hørte noder, hvor travlt meshet er, kanalnavne), via internettet,
uden sendetid og over enhver afstand. Det er slået fra som standard: for at være med skal du slå kortet **BotNetwork** til
på dashboardets side Plugins og genstarte add-on'en (slå det fra igen for at forlade det). Det, der deles: tal (hørte
noder, beskeder, kommandoer), radioindstillinger, add-on-versionen, botnavne og hashtag-kanalnavne - aldrig
beskedindhold, folks navne eller nøgler. Sig gerne hej med issue-formularen **Join the bot network**
([nyt issue](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/issues/new/choose)), så andre kan tilføje din bot
til deres liste over betroede bots.

## Optælling af installationer

For at vide, hvor mange installationer der kører, sender botten **én anonym besked om dagen** til vedligeholderens
server (`mqtt.vipje.nl`, den samme som botnetværket): et tilfældigt tal lavet ved første start, add-on-versionen, datoen,
bottens sprog, processortypen (f.eks. aarch64), hvordan botten når radioen (seriel, BLE eller TCP) og hvilke kort der er
slået til eller fra (deres navne som i add-on'en, f.eks. P2000), hvor mange dage installationen har kørt, og hvor mange
fejl og advarsler botten loggede i går (kun de to tal). Intet andet - ikke din bots navn, nøgler, kanaler, din radios
adresse, din placering eller noget fra meshet - og ingen sendetid. Som ved enhver internetforbindelse ser serveren din
IP-adresse. Det er **slået til som standard**; slå kortet **InstallCount** fra på dashboardets side Plugins for slet
ikke at sende noget.

## Kommandoer

Den fulde liste over kommandoer står i **[COMMANDS.da.md](../commands/COMMANDS.da.md)** (også på
[Nederlands](../commands/COMMANDS.md), [English](../commands/COMMANDS.en.md), [Deutsch](../commands/COMMANDS.de.md), [Français](../commands/COMMANDS.fr.md) og
[Español](../commands/COMMANDS.es.md)). På meshet kan du også skrive `help`: botten sender linket til listen, og `help <kommando>`
forklarer én kommando.

De pladsholdere, du kan bruge i `test`-svaret og i nøgleordssvar (`{sender}`, `{snr}`, `{hops_label}`, ...), står i
**[PLACEHOLDERS.en.md](../PLACEHOLDERS.en.md)** (på hollandsk: [PLACEHOLDERS.md](../PLACEHOLDERS.md)).

## Tak

Dette projekt bygger på andres arbejde:

- **[agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot)** af Adam Gessaman og andre (MIT): selve botten,
  med dens kommandoer, dashboard og alle indstillinger (`config.ini.example`). Denne add-on bruger en fast version
  (v1.3.0) og tilpasser den ved bygning med små, dokumenterede patches (`meshcore-bot/local_patches/`). Spørgsmål om
  selve botten hører hjemme der; spørgsmål om disse add-ons her.
- **[MeshCore](https://github.com/meshcore-dev/MeshCore)**: firmwaren og protokollen til mesh-netværket, og
  Python-bibliotekerne [meshcore_py](https://github.com/meshcore-dev/meshcore_py) og
  [meshcore-cli](https://github.com/meshcore-dev/meshcore-cli), som botten bruger til at tale med radioen.
- **[meshcore-ha](https://github.com/meshcore-dev/meshcore-ha)** og **[MeshCore Chat](https://github.com/mwolter805/meshcore-ha-chat)**:
  Home Assistant-integrationen og chatpanelet, som disse add-ons arbejder sammen med.
- **Åbne data** til de ekstra kommandoer: RDW (nummerplader), NDW (køer og vejarbejde), OVapi (offentlig transport),
  KNMI (vejrvarsler, jordskælv), Rijkswaterstaat (vandstande), CBS (brændstofpriser), EnergyZero (elpris), Buienradar
  (regn), OpenStreetMap / Overpass (hjertestartere, ladestandere), Safecast (stråling), Nager.Date (helligdage), Open
  Trivia DB (quiz), Storingradar (driftsforstyrrelser) og ESPN (sport).
- **Spansk oversættelse** af [Watanakas](https://github.com/Watanakas).

Licens: MIT, se [LICENSE](../LICENSE). Den oprindelige bot har sin egen MIT-licens.
