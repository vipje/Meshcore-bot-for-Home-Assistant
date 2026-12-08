# MeshCore-Bot für Home Assistant

[![tests](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/actions/workflows/tests.yml)

*[English](../README.md) · [Nederlands](README.nl.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Dansk](README.da.md) · [Español](README.es.md)*

> **Basiert auf [agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot)** von Adam Gessaman und anderen (MIT).
> Dieses Repository macht daraus Home-Assistant-Add-ons und fügt eigene Befehle, Spiele und eine Home-Assistant-Schicht hinzu.
> Es ist kein offizieller Teil dieses Projekts; siehe [Danke](#danke).

Home-Assistant-Add-ons für ein MeshCore-Mesh: ein **Bot** mit mehr als 80 Befehlen (Wetter, Verkehr, öffentlicher
Verkehr, Notrufnummern, Spiele, F1, Sport, ...) und ein **Proxy**, damit der Bot und die
[meshcore-ha](https://github.com/meshcore-dev/meshcore-ha)-Integration dasselbe USB-Funkgerät teilen können. Viele
zusätzliche Befehle nutzen niederländische und belgische offene Daten; der Bot antwortet auf Niederländisch, Englisch,
Deutsch, Französisch, Dänisch oder Spanisch.

| Add-on | Was es macht |
|---|---|
| [MeshCore Proxy](../meshcore-proxy/) | Teilt ein Funkgerät (USB, oder ein WLAN-Companion) über TCP, damit meshcore-ha und der Bot es gleichzeitig nutzen können. |
| [MeshCore Bot](../meshcore-bot/) | [agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot) als Add-on: alle Einstellungen in Home Assistant und auf dem Dashboard, ein Dashboard in der HA-Seitenleiste, Room-Server, Webhook, Benachrichtigungen und viele zusätzliche Befehle und Spiele. |

```
                    ┌──────────────┐
  USB-Funkgerät ──► │ MeshCore     │ ◄────── meshcore-ha (Integration, optional)
                    │ Proxy :5010  │ ◄────── MeshCore Bot (Add-on)
                    └──────────────┘
```

## Was du brauchst

- **Home Assistant OS oder Supervised** (Add-ons brauchen den Supervisor).
- **Ein MeshCore-Funkgerät mit der Companion-Firmware**: per USB an dem Rechner, auf dem Home Assistant läuft, oder ein
  WLAN-Companion in deinem Netz (praktisch, wenn Home Assistant in Proxmox oder einer anderen VM läuft; siehe
  INSTALL.md). Mit einer Antenne für dein Band (868 MHz in Europa). Zum Beispiel der
  [Seeed XIAO ESP32S3 + Wio-SX1262](https://www.seeedstudio.com/XIAO-ESP32S3-for-Meshtastic-LoRa-with-3D-Printed-Enclosure-p-6314.html)
  mit Firmware vom [MeshCore-Projekt](https://github.com/meshcore-dev/MeshCore).
- **Optional**, für zusätzliche Funktionen (standardmäßig aus, pro Teil auf der Seite *Plugins* des Dashboards einschaltbar):
  [meshcore-ha](https://github.com/meshcore-dev/meshcore-ha) (Status deines Repeaters, `rptr`),
  die HACS-Integration *f1_sensor* (der F1-Kanal und das Tippspiel), ein eigener Room-Server (Benachrichtigungen und Chat).

## Installation in Kürze

Klicke auf die Schaltfläche, um dieses Repository zu deinem Home Assistant hinzuzufügen, oder folge Schritt 1:

[![Das Repository zu Home Assistant hinzufügen](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fvipje%2FMeshcore-bot-for-Home-Assistant)

1. In Home Assistant: **Einstellungen → Add-ons → Add-on Store → ⋮ → Repositories**, füge
   `https://github.com/vipje/Meshcore-bot-for-Home-Assistant` hinzu.
2. Installiere **MeshCore Proxy**, wähle dein Funkgerät unter *Serial port* und starte es.
3. Installiere **MeshCore Bot**, gib mindestens den Botnamen und deinen eigenen *Admin public key* ein und starte ihn.
4. Öffne das Dashboard in der HA-Seitenleiste und folge dem **Einrichtungsassistenten** (das Banner oben, oder
   *Settings → Setup*): die Kanäle, in denen der Bot antwortet (von deinem Funkgerät gelesen), welche Befehlsgruppen an
   sind, und ein paar Extras, auf einer Seite. Alles lässt sich später auf der Seite *Plugins* feinjustieren.

**Schritt für Schritt, mit Erklärungen: [INSTALL.md](../INSTALL.md)** (auf Englisch; auf Niederländisch:
[INSTALL.nl.md](../INSTALL.nl.md)). Alle Optionen stehen im Tab **Dokumentation** jedes Add-ons.

## Screenshots

*Plugins*: eine Karte pro Befehl und Dienst (hier der Hinweis im öffentlichen Kanal)

![Plugins](../docs/images/plugins.png)

*Spiele*: alle Ranglisten, ohne Bots (Namen hier unscharf)

![Spiele](../docs/images/games.png)

*Kanalradar*: welche Hashtag-Kanäle rund um den Bot aktiv sind

![Kanalradar](../docs/images/radar.png)

## Das Mesh mit anderen Bots teilen

Ein Mesh ist geteilte Sendezeit. Wenn mehrere Bots dieselbe Region bedienen, sollen sie weder die Menschen noch
einander übertönen. Dieses Add-on ist dafür gebaut:

- **Erkennbar.** Der Botname endet immer auf `|🤖` (`MeshCore` wird `MeshCore|🤖`), so sieht jeder, dass eine Nachricht von einem Bot kommt.
- **Erkennt andere Bots** am Roboter-Emoji oder am Wort "bot" im Namen (`Name|🤖`, `DX1ABC-BOT`, `Echobot`; `Botond`
  oder `Abbott` bleiben Menschen). Du kannst Namen auch von Hand auf der Seite *Bots* des Dashboards markieren.
- **Antwortet nie einem anderen Bot.** Befehle, die ein anderer Bot in einem Kanal tippt, werden ignoriert, so können
  sich zwei Bots nicht endlos antworten. Die Begrüßung begrüßt nie Bots, und Bots fehlen in allen Ranglisten und Spielen.
- **Lässt den öffentlichen Kanal den Menschen.** Du kannst einen belebten Kanal zum "Hinweiskanal" machen (Karte
  *ChannelHint*): Befehle laufen dort nicht. Wer einen Befehl tippt, bekommt einen kurzen Hinweis auf deine Bot-Kanäle.
  Der Bot wartet zuerst 15 bis 23 Sekunden und sagt nichts, wenn ein anderer Bot schon reagiert hat.
- **Antwortet insgesamt höchstens alle 4 Sekunden** und teilt lange Antworten mit einer Pause.
- **Nur der nächste Bot antwortet.** Wenn mehrere Bots dieses Add-ons (mit eingeschaltetem Botnetzwerk) denselben
  Info-Befehl hören (`test`, `ping`, `path`, `trace`, `wx`, ...), antwortet nur der, der dem Absender am nächsten ist.

Was es **nicht** macht: wenn dein Bot und ein Bot anderer Art auf demselben Befehlskanal hören, antworten beide. Frag
also vor dem Start in deiner Region, welche Kanäle schon von einem Bot bedient werden, und gib deinem Bot eigene Kanäle
(zum Beispiel `#bot`, `#test`) oder sprich mit dem anderen Besitzer ab, wer wo antwortet.

## Botnetzwerk

Bots mit diesem Add-on können teilen, was ihr Funkgerät hört (gehörte Knoten, wie voll das Mesh ist, Kanalnamen), über
das Internet, ohne Sendezeit und über jede Entfernung. Es ist standardmäßig aus: um mitzumachen, schalte die Karte
**BotNetwork** auf der Seite Plugins des Dashboards ein und starte das Add-on neu (wieder ausschalten, um auszusteigen).
Was geteilt wird: Zahlen (gehörte Knoten, Nachrichten, Befehle), Funkeinstellungen, die Add-on-Version, Botnamen und
Hashtag-Kanalnamen - nie Nachrichteninhalte, Namen von Personen oder Schlüssel. Sag gern Hallo mit dem Issue-Formular
**Join the bot network** ([neues Issue](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/issues/new/choose)),
damit andere deinen Bot zu ihrer Vertrauensliste hinzufügen können.

## Installationszählung

Um zu wissen, wie viele Installationen laufen, schickt der Bot **einmal am Tag eine anonyme Nachricht** an den Server
des Maintainers (`mqtt.vipje.nl`, derselbe wie für das Botnetzwerk): eine beim ersten Start erzeugte Zufallszahl, die
Add-on-Version, das Datum, die Sprache des Bots, den Prozessortyp (z.B. aarch64), wie der Bot das Funkgerät erreicht
(seriell, BLE oder TCP) und welche Karten an oder aus sind (ihre Namen wie im Add-on, z.B. P2000), wie viele Tage die
Installation läuft, und wie viele Fehler und Warnungen der Bot gestern protokolliert hat (nur die zwei Zahlen). Sonst
nichts - nicht der Name deines Bots, Schlüssel, Kanäle, die Adresse deines Funkgeräts, dein Standort oder irgendetwas aus
dem Mesh - und keine Sendezeit. Wie bei jeder Internetverbindung sieht der Server deine IP-Adresse. Es ist
**standardmäßig an**; schalte die Karte **InstallCount** auf der Seite Plugins des Dashboards aus, um gar nichts zu senden.

## Befehle

Die vollständige Liste der Befehle steht in **[COMMANDS.de.md](../commands/COMMANDS.de.md)** (auch auf
[Nederlands](../commands/COMMANDS.md), [English](../commands/COMMANDS.en.md), [Français](../commands/COMMANDS.fr.md), [Dansk](../commands/COMMANDS.da.md) und
[Español](../commands/COMMANDS.es.md)). Im Mesh kannst du auch `help` tippen: der Bot schickt den Link zu dieser Liste, und
`help <Befehl>` erklärt einen Befehl.

Die Platzhalter, die du in der `test`-Antwort und in Stichwort-Antworten verwenden kannst (`{sender}`, `{snr}`,
`{hops_label}`, ...), stehen in **[PLACEHOLDERS.en.md](../PLACEHOLDERS.en.md)** (auf Niederländisch: [PLACEHOLDERS.md](../PLACEHOLDERS.md)).

## Danke

Dieses Projekt baut auf der Arbeit anderer auf:

- **[agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot)** von Adam Gessaman und anderen (MIT): der Bot
  selbst, mit seinen Befehlen, dem Dashboard und allen Einstellungen (`config.ini.example`). Dieses Add-on nutzt eine
  feste Version (v1.3.0) und passt sie beim Bauen mit kleinen, dokumentierten Patches an (`meshcore-bot/local_patches/`).
  Fragen zum Bot selbst gehören dorthin; Fragen zu diesen Add-ons hierher.
- **[MeshCore](https://github.com/meshcore-dev/MeshCore)**: die Firmware und das Protokoll des Mesh-Netzes, und die
  Python-Bibliotheken [meshcore_py](https://github.com/meshcore-dev/meshcore_py) und
  [meshcore-cli](https://github.com/meshcore-dev/meshcore-cli), mit denen der Bot mit dem Funkgerät spricht.
- **[meshcore-ha](https://github.com/meshcore-dev/meshcore-ha)** und **[MeshCore Chat](https://github.com/mwolter805/meshcore-ha-chat)**:
  die Home-Assistant-Integration und das Chat-Panel, mit denen diese Add-ons arbeiten.
- **Offene Daten** für die zusätzlichen Befehle: RDW (Kennzeichen), NDW (Staus und Baustellen), OVapi (öffentlicher
  Verkehr), KNMI (Wetterwarnungen, Erdbeben), Rijkswaterstaat (Wasserstände), CBS (Kraftstoffpreise), EnergyZero
  (Strompreis), Buienradar (Regen), OpenStreetMap / Overpass (AEDs, Ladestationen), Safecast (Strahlung), Nager.Date
  (Feiertage), Open Trivia DB (Quiz), Storingradar (Störungen) und ESPN (Sport).
- **Spanische Übersetzung** von [Watanakas](https://github.com/Watanakas).

Lizenz: MIT, siehe [LICENSE](../LICENSE). Der ursprüngliche Bot hat seine eigene MIT-Lizenz.
