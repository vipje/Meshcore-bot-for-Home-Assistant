# Befehle des MeshCore-Bots

*[Nederlands](COMMANDS.md) · [English](COMMANDS.en.md) · [Deutsch](COMMANDS.de.md) · [Français](COMMANDS.fr.md) · [Dansk](COMMANDS.da.md) · [Español](COMMANDS.es.md)*

So nutzt der **Vip|HA|🤖**-Bot sie; ein eigener Bot funktioniert genauso, mit den Kanälen, die du selbst einstellst.

Der Bot antwortet in der Sprache, in der du schreibst: Niederländisch, Englisch, Deutsch, Französisch, Dänisch oder Spanisch.
Die Befehlswörter selbst bleiben in jeder Sprache gleich (viele sind niederländisch, wie `pad`, `buien` oder `herinner`).

**So benutzt du sie:** tippe den Befehl in `#bot` oder `#test`, oder schicke ihn dem Bot als DM. Im öffentlichen Kanal
(Kanal 0) antwortet der Bot nicht auf Befehle. Mehr zu einem Befehl: `help <Befehl>`, zum Beispiel `help dx`.

Zeichen: **DM** = nur per Direktnachricht · **#f1** = im Kanal #f1 oder per DM · 🌐 = braucht das Internet

## Inhalt

- [Grundlagen und Hilfe](#grundlagen-und-hilfe)
- [Mesh und Funk](#mesh-und-funk)
- [Spiele und Community](#spiele-und-community)
- [Farming Idle](#farming-idle)
- [Formel 1](#formel-1)
- [Nützlich (Niederlande und Belgien)](#nützlich-niederlande-und-belgien)
- [Wetter, Sonne und Weltraum](#wetter-sonne-und-weltraum)
- [Spaß](#spaß)
- [Sport](#sport)
- [Verwaltung](#verwaltung)

## Grundlagen und Hilfe

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `ping` | `ping` | Schneller Test: der Bot antwortet 'Pong!' mit den Hops, dem Repeater, über den es kam, SNR, RSSI und Laufzeit. |
| `test`<br><sub>auch: t</sub> | `test [Satz]` | Verbindungsinfo deiner Nachricht: Route, Bytes pro Hop (1, 2 oder 3), SNR, RSSI und Uhrzeit. |
| `hello`<br><sub>auch: hi, hey, hola, bonjour, ...</sub> | `hello` | Grüßt zurück (im Roboterstil). Achtung: 'hallo' gehört nicht dazu. |
| `help` | `help  /  help 2  /  help dx` | Liste der Befehle pro Seite, oder Hilfe zu einem Befehl. |
| `helpall` | `helpall` | Die ganze Befehlsliste, jedes Mal die nächste Seite. |
| `cmd`<br><sub>auch: cmds, commands</sub> | `cmd` | Kurze Liste der verfügbaren Befehle. |
| `version`<br><sub>auch: ver</sub> | `version` | Welche Version des Bots läuft. |
| `contact` | `contact` | Kontaktdaten des Bots. |
| `channels`<br><sub>auch: channel</sub> | `channels [list\|#kanal]` | Übersicht der bekannten Hashtag-Kanäle. |
| `dm` | `dm` | Im Kanal getippt: der Bot schickt dir eine DM, damit du ihn ab dann privat nutzen kannst. |
| `info bot`<br><sub>auch: infobot</sub> | `info bot` | Was dieser Bot ist und was du für einen eigenen Bot brauchst. **DM** |
| `post`<br><sub>auch: mail</sub> | `post Bob bis Samstag`  /  `post @[Dirk Jan] rufst du an?`  /  `post` | Briefkasten: eine Nachricht für jemanden, der gerade nicht da ist. Sobald der Bot die Person wieder hört, schickt er sie per DM (7 Tage gültig, höchstens 3 wartende pro Absender). `post` allein zeigt, was von dir noch wartet. |
| `ha` | `ha`  /  `ha wohnzimmer temperatur`  /  `ha gartenlicht an` | Home Assistant über das Mesh, **nur für den Admin des Bots** (Schlüssel unter *Admin public keys*). Nur was auf der Karte *Ha_Command* steht: eine Zeile pro Entität mit dem Wort, das du nach `ha` tippst (z.B. `feest` für switch.feest_verlichting: `ha feest aan`). `ha feest` allein schaltet um; `ha feest status` zeigt nur den Zustand. Gruppen (Feld *Groups* auf der Karte): `ha tuin uit` schaltet alles in der Gruppe tuin aus. Nicht in `help`. **DM** |

## Mesh und Funk

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `pad` | `pad` | Die Route deiner Nachricht in einer Zeile: Hops, km und Repeater (? = Vermutung). |
| `sig`<br><sub>auch: signaal</sub> | `sig` | SNR, RSSI und Hops deiner Nachricht mit Urteil (gut/mittel/schwach). Praktisch beim Einstellen einer Antenne. |
| `path`<br><sub>auch: decode, route</sub> | `path  /  path 4a,c2,8c` | Lange Fassung der Route: jeder Repeater in einer eigenen Zeile. Lange Antworten bekommen (1/2), (2/2). Mit *Max hops shown* auf der Karte *path* ist es immer eine Nachricht: so viele Hops, oder weniger, wenn sie nicht passen, und "+N weitere Hops". |
| `trace`<br><sub>auch: tracer, tracert</sub> | `trace [pfad]` | Trace entlang eines Pfads (hin und zurück), mit dem Signal pro Schritt. Ohne Pfad: der Pfad deiner Nachricht hin und zurück. Lange Pfade (viele Hops) scheitern öfter; `tracer da,69` versucht ein kurzes Stück. |
| `discover` | `discover` | Die Repeater, die der Bot direkt hört (0 Hops), bestes Signal zuerst. Sendet selbst nichts über Funk. |
| `multitest`<br><sub>auch: mt</sub> | `multitest` | Hört 6 Sekunden zu und zeigt jede Route, über die deine Nachricht ankam. |
| `prefix`<br><sub>auch: lookup</sub> | `prefix 4a` | Welche Repeater ein bestimmtes Präfix haben, mit ihrem Standort. 🌐 |
| `meshkaart`<br><sub>auch: nodes</sub> | `meshkaart` | Wie viele Knoten, Repeater und Rooms der Bot hört (24 Stunden, 7 Tage, jemals). |
| `whois` | `whois <name oder schlüssel>` | Kontaktkarte eines bekannten Knotens, mit Level und Titel im Mesh-RPG. |
| `rptr` | `rptr  /  rptr buren  /  rptr accu 7d` | Status des Repeaters des Admins: Akku, Uptime, Airtime, Nachbarn. |
| `stats` | `stats [messages\|channels\|paths\|adverts]` | Statistik der letzten 24 Stunden. |
| `topu` | `topu  /  topu 7` | Top 5 der aktivsten Nutzer (24 Stunden oder N Tage), ohne Bots. |
| `topr` | `topr  /  topr 7` | Top 3 der meistbenutzten Repeater. |
| `topc` | `topc  /  topc 7` | Top 5 der meistgenutzten Befehle. |
| `uptime` | `uptime` | Wie lange der Bot schon läuft. |
| `advert` | `advert` | Der Bot sendet ein Flood-Advert, damit er wieder auf den Karten anderer erscheint (höchstens einmal pro Stunde). **DM** |
| `schedule` | `schedule` | Die nächsten geplanten Nachrichten und wie oft der Bot sich ankündigt. |

## Spiele und Community

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `dx` | `dx  /  dx top [week\|maand\|ooit]  /  dx ik` | DX-Jagd: Rekorde für die Nachricht mit den meisten Hops, pro Woche, Monat und aller Zeiten. |
| `xp`<br><sub>auch: level</sub> | `xp  /  xp <name>  /  xp top [week]` | Mesh-RPG: XP, Level und Titel. XP gibt es für Nachrichten, Befehle, Check-ins, Karma und DX. |
| `badge`<br><sub>auch: badges</sub> | `badge  /  badge <name>` | Mesh-RPG: die erreichten Meilensteine (Nachrichten, aktive Tage, Hops, Serien, Karma, Level). |
| `karma`<br><sub>auch: topkarma</sub> | `karma <name>  /  karma  /  karma top` | Jemandem mit einem Punkt danken (höchstens 3 pro Tag, nicht dir selbst oder einem Bot). |
| `checkin`<br><sub>auch: meld, inchecken</sub> | `checkin  /  checkin top` | Täglich einchecken und eine Serie aufbauen. |
| `voorspel` | `voorspel  /  voorspel nieuw Frage? \| ja \| nein  /  voorspel 1` | Tippspiel für jede Frage. Fragen und antworten per DM; 1 Punkt für eine richtige Antwort. |
| `peiling`<br><sub>auch: kies</sub> | `peiling Wo essen wir? \| pizza \| pommes  →  kies 2` | Umfrage mit mehreren Antworten im Kanal (2 bis 5), abstimmen mit kies <nr>. |
| `stem`<br><sub>auch: poll, ja, nee</sub> | `stem 15m heute Pizza?  →  ja / nee` | Ja/Nein-Abstimmung im Kanal. |
| `prikbord` | `prikbord  /  prikbord Pumpe zu verleihen  /  prikbord weg 3` | Schwarzes Brett: kurze Nachrichten, die 7 Tage bleiben. |
| `quiz` | `quiz` | Quizfrage im Kanal. |
| `hangman` | `hangman` | Galgenmännchen im Kanal. |
| `dice` | `dice 2d6` | Würfeln. |
| `roll` | `roll 100` | Zufallszahl von 1 bis zur Zahl. |
| `magic8` | `magic8 Bleibt es trocken?` | Die Magic-8-Kugel beantwortet eine Ja/Nein-Frage. |

## Farming Idle

Ein Bauernhofspiel, das du **per DM** mit dem Bot spielst (so weiß der Bot, dass du es bist). Tippe `farm` in einem
Kanal, dann schickt dir der Bot selbst eine DM; antworte dort mit `farm start`. Säe Pflanzen, ernte sie, verarbeite sie
in deiner Werkstatt zu etwas Wertvollerem, verkaufe, spare auf der Bank und steige von Level 1 auf 10.

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `farm` | `farm` | Dein Stand: Level, Münzen, Bank, was reif ist und wann der Rest so weit ist. **DM** |
| `farm start` | `farm start` | Starte deinen Hof: 4 Felder und 200 Münzen. **DM** |
| `farm shop`<br><sub>auch: winkel, seeds</sub> | `farm shop`  /  `farm shop tomaat`  /  `farm seeds tomaat 5` | Der Samenladen: was du auf deinem Level kaufen kannst (Preis, Wachstumszeit, Anzahl Ernten), alles über eine Pflanze, oder Samen für deine Scheune kaufen (später säen oder auf dem Markt verkaufen). **DM** |
| `farm sow`<br><sub>auch: plant, zaai</sub> | `farm sow tomato 4` | Auf deinen leeren Feldern säen. Deine eigenen Samen zuerst, den Rest kaufst du. **DM** |
| `farm harvest`<br><sub>auch: oogst</sub> | `farm harvest` | Alles Reife ernten; es kommt in deine Scheune. Eine Pflanze gibt mehrere Ernten (Tomate 10x) und wächst nach jeder wieder nach; erst wenn sie erschöpft ist, ist das Feld leer. **DM** |
| `farm clear`<br><sub>auch: ruim</sub> | `farm clear tomaat`  /  `farm clear 2`  /  `farm clear all` | Felder räumen, um etwas anderes zu säen (die Pflanzen sind weg). **DM** |
| `farm barn` | `farm barn` | Was in deiner Scheune liegt: Ernte, Produkte und Samen. **DM** |
| `farm sell` | `farm sell`  /  `farm sell jam` | Alles verkaufen, oder eine Sorte. **DM** |
| `farm make`<br><sub>auch: verwerk</sub> | `farm make soup 2` | In der Werkstatt ein Produkt aus deiner Ernte machen (siehe Tabelle). **DM** |
| `farm bank` | `farm bank`  /  `farm deposit 500`  /  `farm withdraw all` | Dein Erspartes: 1% Zinsen pro Tag (höchstens 500 pro Tag), sicher vor dem Taschendieb. **DM** |
| `farm upgrade` | `farm upgrade`  /  `farm upgrade greenhouse` | Ein zusätzliches Feld, ein besseres Gewächshaus (schneller), besserer Boden (größere Ernte) oder eine größere Werkstatt. **DM** |
| `farm give` | `farm give Alex 100` | Einem anderen Bauern Münzen geben. **DM** |
| `farm task` | `farm task` | Die Aufgabe des Tages (für alle gleich: ernten, herstellen oder verkaufen; wie viel, hängt von deinem Level ab) und dein Fortschritt. Belohnung: Münzen, Farm-XP und 5 Mesh-RPG-XP. **DM** |
| `farm market` | `farm market` | Was andere Bauern anbieten, und was der Markt selbst kauft (*Market buys*). Geht auch in `#games`. |
| `farm deliver` | `farm deliver jam 5` | An den Markt verkaufen, wenn er etwas sucht: du bekommst sofort den Marktpreis (oft mehr als mit `farm sell`). Zählt für eine Verkaufsaufgabe. **DM** |
| `farm offer` | `farm offer jam 3 60` | Ernte oder Produkte auf dem Markt anbieten (Anzahl, Preis pro Stück), 3 Tage gültig. **DM** |
| `farm buy`<br><sub>auch: cancel</sub> | `farm buy 2`  /  `farm cancel 2` | Angebot 2 vom Markt kaufen, oder dein eigenes Angebot zurückziehen. **DM** |
| `farm top` | `farm top` | Die reichsten Bauern (Münzen + Bank). Geht auch in `#games`. |
| `farm season`<br><sub>auch: seizoen</sub> | `farm season` | Die Saison (ein Monat, oder eine Woche, wenn der Admin das wählt): die Top 5 in Farm-XP dieser Saison, dein Platz und die restlichen Tage. Die Top 3 bekommen Münzen; das Ergebnis erscheint in `#games`. **DM** |

**Pflanzen und Produkte**

| Level | Pflanze | Samen | Wächst | Ertrag pro Ernte | Ernten | Wird zu |
|---|---|---|---|---|---|---|
| 1 | Tomate | 20 | 1 h | 2–4 × 3 | 10× | Tomatensuppe (4 Tomaten, 1 h), Pasta (8 Tomaten, 3 h) |
| 2 | Erdbeere | 60 | 2 h | 3–5 × 6 | 8× | Marmelade (5 Erdbeeren, 2 h) |
| 3 | Kürbis | 150 | 4 h | 1–2 × 40 | 6× | Kürbislaterne (1 Kürbis, 1 h) |
| 4 | Gras | 300 | 6 h | 2–3 × 50 | 5× | Joint (2 Gras, 1 h) |
| 5 | Traube | 500 | 8 h | 4–6 × 45 | 8× | Wein (6 Trauben, 12 h) |
| 6 | Sonnenblume | 800 | 10 h | 3–5 × 95 | 6× | Öl (3 Sonnenblumen, 4 h) |
| 7 | Apfel | 1200 | 12 h | 5–7 × 100 | 10× | Apfelkuchen (4 Äpfel, 3 h) |
| 8 | Hopfen | 2000 | 16 h | 4–6 × 210 | 8× | Bier (3 Hopfen, 8 h) |
| 9 | Kaffee | 3500 | 20 h | 3–5 × 430 | 8× | Espresso (2 Kaffee, 2 h) |
| 10 | Kakao | 6000 | 24 h | 3–5 × 700 | 8× | Schokolade (2 Kakao, 6 h) |

- Ertrag: Anzahl Stück × Verkaufspreis pro Stück. Nach der letzten Ernte ist die Pflanze verbraucht und das Feld leer.
- Jedes geerntete Stück hat 1% Chance auf einen **Samen**: ein kostenloser Samen für das nächste Mal.
- Dein Level steigt mit XP aus Ernten und Verarbeiten; jedes Level bringt eine neue Pflanze.
- Manchmal passiert beim Ernten etwas: eine **Rekordernte** (doppelt), ein **Sturm** (ein Feld verloren), ein
  **Taschendieb** (10% deiner Münzen, nicht der Bank) oder eine **Kontrolle**, wenn du Gras erntest.
- Jeden Morgen um 06:00 postet der Bot die Aufgabe des Tages in `#games`, um 12:00 was der Markt kauft (nur bei einem
  offenen Kaufauftrag) und um 14:00 eine Einladung zum Mitspielen (Karte *FarmDaily*).
- Ein Bot-Besitzer kann Pflanzen abschalten (Karte *farm*), zum Beispiel Gras.

## Formel 1

Funktioniert im Kanal `#f1` und per DM. Die Daten kommen aus der F1-Integration von Home Assistant (f1_sensor).

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `f1`<br><sub>auch: next</sub> | `f1` | Das nächste Rennen: Name, Ort und die Startzeiten des Wochenendes. **#f1** |
| `f1 standings`<br><sub>auch: stand, wk</sub> | `f1 standings` | Fahrerwertung (Top 10). **#f1** |
| `f1 constructors`<br><sub>auch: team, teams</sub> | `f1 constructors` | Konstrukteurswertung (Top 10). **#f1** |
| `f1 driver`<br><sub>auch: coureur</sub> | `f1 driver VER`  /  `f1 driver verstappen`  /  `f1 driver 1` | Ein Fahrer: Platz in der Wertung, Punkte, Siege, Team und Startnummer. **#f1** |
| `f1 result`<br><sub>auch: uitslag</sub> | `f1 result` | Ergebnis des letzten Rennens. **#f1** |
| `f1 sprint` | `f1 sprint` | Ergebnis des letzten Sprintrennens. **#f1** |
| `f1 weekend`<br><sub>auch: schedule, times</sub> | `f1 weekend` | Alle Sessions des nächsten Rennwochenendes in deiner Zeit: Training, Qualifying, Sprint und Rennen. **#f1** |
| `f1 grid`<br><sub>auch: start</sub> | `f1 grid` | Die Startaufstellung (Top 10) nach dem Qualifying; davor sagt der Bot, wann das Qualifying ist. **#f1** |
| `f1 calendar`<br><sub>auch: kalender, races</sub> | `f1 calendar` | Die nächsten Rennen mit Datum und Uhrzeit. **#f1** |
| `f1 live`<br><sub>auch: now, nu</sub> | `f1 live` | Während einer Session: welche Session, Runde, Flagge und die Spitze des Feldes. **#f1** |
| `f1 weather`<br><sub>auch: weer</sub> | `f1 weather` | Während einer Session: Luft- und Streckentemperatur, Luftfeuchtigkeit, Wind und ob es regnet. **#f1** |
| `f1 pit`<br><sub>auch: pitstops</sub> | `f1 pit` | Während einer Session: die letzten Boxenstopps mit Runde und Standzeit. **#f1** |
| `f1 predict`<br><sub>auch: voorspel</sub> | `f1 predict VER`  /  `f1 predict VER NOR LEC` | Tippe den Sieger, oder deine Top 3 in Reihenfolge, mit dem Drei-Buchstaben-Kürzel. **DM** |
| `f1 game`<br><sub>auch: spel, punten</sub> | `f1 game` | Stand des Tippspiels dieser Saison. **#f1** |
| `f1 me`<br><sub>auch: ik</sub> | `f1 me` | Deine eigenen Punkte, dein Platz und dein Tipp für das nächste Rennen. **DM** |

`f1 live`, `f1 weather` und `f1 pit` funktionieren nur während einer Session. Sonst sagt der Bot, wie lange es noch bis
zur nächsten Session dauert, zum Beispiel "Das Qualifying beginnt in 2:15 h".

**Das Tippspiel**
- Du tippst per DM an den Bot (die trägt deinen Schlüssel, so kann niemand in deinem Namen spielen).
- Du kannst deinen Tipp ändern, bis das erste Qualifying des Wochenendes beginnt; der letzte zählt.
- **Nur der Sieger** (`f1 predict VER`): richtig = **5 Punkte**, dein Fahrer wurde 2. oder 3. = **2 Punkte**.
- **Deine Top 3** (`f1 predict VER NOR LEC`): pro Fahrer auf dem richtigen Platz **5 Punkte**, in den Top 3, aber auf
  einem anderen Platz **2 Punkte**, und **3 Extrapunkte**, wenn alle drei genau stimmen. Also höchstens 18 Punkte pro Rennen.
- Die Punkte kommen nach dem Rennen dazu; `f1 game` zeigt den Stand. Jeder Bot kann die Punkte ändern (Karte *F1*).

## Nützlich (Niederlande und Belgien)

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `herinner`<br><sub>auch: remind</sub> | `herinner 30m pizza  /  herinner 18:30 antenne  /  herinner lijst` | Persönliche Erinnerung, du bekommst zur gewählten Zeit eine DM. **DM** |
| `noodnummers`<br><sub>auch: nood</sub> | `noodnummers` | 112 und die regionalen Hilfsnummern. Im Kanal gefragt, kommt die Antwort als DM. |
| `aed` | `aed Heerlen` | Die nächsten Defibrillatoren (AED). Im Kanal gefragt, kommt die Antwort als DM. 🌐 |
| `p2000` | `p2000`, `p2000 3`, `p2000 spoed`, `p2000 heerlen`, `p2000 vandaag` | Niederländische Einsatzmeldungen auf Anfrage: die neuesten, ein Ort, nur dringende, oder die Zahl der letzten 24 Stunden. Nur im P2000-Kanal und per DM (Karte **P2000**). 🌐 |
| `buien`<br><sub>auch: buienradar</sub> | `buien  /  buien Weert` | Regen in den nächsten 2 Stunden, pro 10 Minuten (Buienradar). 🌐 |
| `weerwaarschuwing`<br><sub>auch: gladheid</sub> | `weerwaarschuwing` | Aktuelle Wetterwarnung des KNMI. 🌐 |
| `beving` | `beving` | Aktuelle Erdbeben in und um die Niederlande (KNMI). 🌐 |
| `storing` | `storing kpn` | Störungen bei einem Telekomanbieter. 🌐 |
| `file` | `file Maastricht` | Staus und Unfälle in der Nähe eines Ortes. 🌐 |
| `wegwerk` | `wegwerk Sittard` | Baustellen in der Nähe eines Ortes. 🌐 |
| `ov` | `ov Heerlen station` | Nächste Abfahrten im öffentlichen Verkehr. 🌐 |
| `tanken` | `tanken` | Die landesweiten Durchschnittspreise für Kraftstoff heute (CBS). 🌐 |
| `laadpaal` | `laadpaal Kerkrade` | Ladestationen in der Nähe. 🌐 |
| `energieprijs` | `energieprijs` | Aktueller dynamischer Strompreis. 🌐 |
| `waterstand` | `waterstand` | Wasserstand der Maas. 🌐 |
| `straling` | `straling Maastricht` | Richtwert der Strahlung. 🌐 |
| `kenteken` | `kenteken HDJ-60-R` | Ein niederländisches Kennzeichen nachschlagen (RDW). Belgische und deutsche Kennzeichen gehen nicht (keine freie Quelle). 🌐 |
| `feestdag`<br><sub>auch: vandaag</sub> | `feestdag` | Feiertage in den Niederlanden und Belgien. |

## Wetter, Sonne und Weltraum

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `wx`<br><sub>auch: weather</sub> | `wx Heerlen  /  wx Heerlen 7d` | Wettervorhersage für einen Ort. 🌐 |
| `rain`<br><sub>auch: nowcast, snow</sub> | `rain Heerlen` | Wann es regnet oder schneit (auch außerhalb NL/BE). 🌐 |
| `aqi`<br><sub>auch: air, airquality</sub> | `aqi Maastricht` | Luftqualität für einen Ort. 🌐 |
| `sun` | `sun` | Sonnenaufgang und -untergang. |
| `moon` | `moon` | Mondphase und Mondauf-/-untergang. |
| `aurora`<br><sub>auch: kp</sub> | `aurora` | Polarlicht-Vorhersage (KP-Index). 🌐 |
| `solar` | `solar` | Sonnenaktivität und KW-Bänder. 🌐 |
| `hfcond` | `hfcond` | Ausbreitungsbedingungen auf Kurzwelle für Funkamateure. 🌐 |
| `solarforecast`<br><sub>auch: sf</sub> | `sf Heerlen 4000` | Erwarteter Ertrag von Solarmodulen. 🌐 |
| `satpass` | `satpass iss` | Wann ein Satellit vorbeizieht. 🌐 |
| `airplanes`<br><sub>auch: planes, aircraft</sub> | `airplanes`  /  `airplanes here`  /  `airplanes 50.9,5.9` | Flugzeuge über dem Bot (oder einem Ort), mit Höhe und Typ. Standardmäßig aus (Karte *airplanes*). Die Einheiten wählst du auf dieser Karte: metrisch, imperial oder Luftfahrt. 🌐 |
| `alert`<br><sub>auch: incident</sub> | `alert <ort>` | Aktive Notfalleinsätze (PulsePoint, vor allem USA). 🌐 |
| `gwx`<br><sub>auch: globalweather, gwxa</sub> | `gwx Tokyo`  /  `gwx Tokyo 3d` | Wetter für jeden Ort der Welt (Open-Meteo). Seit 1.7.0 mit eigener Karte *gwx*. 🌐 |

## Spaß

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `weetje`<br><sub>auch: wistje</sub> | `weetje` | Ein zufälliger Wissenshappen (auf Niederländisch). |
| `quote`<br><sub>auch: citaat</sub> | `quote` | Ein zufälliges Zitat. |
| `joke`<br><sub>auch: jokes</sub> | `joke` | Ein zufälliger Witz. 🌐 |
| `dadjoke` | `dadjoke` | Ein Flachwitz. 🌐 |
| `morse` | `morse SOS` | Text in Morsecode und zurück. |
| `sudo`<br><sub>auch: ls -la, rm -rf, ...</sub> | `sudo make coffee` | Tut so, als würdest du den Computer eines Schurken hacken. |
| `catfact`<br><sub>auch: cat, meow</sub> | `catfact` | Ein Katzenfakt (versteckter Befehl). 🌐 |

## Sport

Ergebnisse, Spielplan und Tabellen: Fußball (Niederlande, Europa, UEFA und FIFA), US-Sport (NFL, NBA, MLB, NHL, MLS, ...)
und NCAA. Jeder Befehl hat ein Wort in jeder Sprache. Standard-Teams, ein Team pro Kanal und welche Wettbewerbe der Bot
kennt, stehen auf der Karte *uitslag*. Daten von ESPN.

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `sports`<br><sub>auch: score, scores</sub> | `sports ajax` | Sportergebnisse und Spielplan. 🌐 |
| `uitslag`<br><sub>auch: result, results, ergebnis, resultat, resultado</sub> | `ergebnis bayern`, `ergebnis bundesliga` | Letztes Ergebnis oder Live-Stand eines Teams oder Wettbewerbs: Fußball (NL, Europa, UEFA), US-Sport und NCAA. Ohne etwas dahinter: die Teams auf der Karte *uitslag*, wo du auch Gruppen von Wettbewerben an- oder abschaltest. 🌐 |
| `programma`<br><sub>auch: fixtures, spielplan, calendrier, kampe, calendario</sub> | `spielplan bayern` | Nächste Spiele eines Teams (in jedem Wettbewerb) oder der nächste Spieltag eines Wettbewerbs. 🌐 |
| `stand`<br><sub>auch: standings, tabelle, classement, stilling, clasificacion</sub> | `tabelle bundesliga`, `tabelle dortmund` | Top 5 eines Wettbewerbs, oder wo ein Team steht; College: AP Top 25 und die Tabelle der Conference. Zwei Teams mit demselben Namen: den Wettbewerb dahinter setzen, z.B. `tabelle psv vrouwen eredivisie`. 🌐 |
| `wc`<br><sub>auch: worldcup</sub> | `wc`  /  `wc group A`  /  `wc germany` | Fußball-WM: Ergebnisse, Gruppentabellen und die Spiele eines Landes (nur während des Turniers). 🌐 |

## Verwaltung

Nur für den Admin des Bots: die Schlüssel unter *Admin public keys* (`admin_pubkeys`). Welche Befehle dazugehören,
steht in `admin_commands`; dies ist der Standard.

| Befehl | Beispiel | Was er macht |
|---|---|---|
| `status` | `status` | Zustand des Bots: Uptime, Funkgerät, Kontakte und Fehler. |
| `botlist`<br><sub>auch: botlijst</sub> | `botlist add <name>`  /  `botlist check <name>` | Einen Namen als Bot markieren, oder als niemals ein Bot. |
| `cleanup`<br><sub>auch: opschonen</sub> | `cleanup`  /  `cleanup stale now` | Die Kontaktliste des Funkgeräts aufräumen. |
| `reload`<br><sub>auch: reloadconfig, configreload</sub> | `reload` | Die Einstellungen ohne Neustart neu einlesen. **DM** |
| `channelpause`<br><sub>auch: channelresume</sub> | `channelpause`  /  `channelresume` | Die Antworten des Bots in Kanälen pausieren, oder wieder einschalten. **DM** |
| `repeater`<br><sub>auch: repeaters, rp</sub> | `repeater status` | Die Repeater in der Kontaktliste des Funkgeräts verwalten und aufräumen. **DM** |
| `neighbors`<br><sub>auch: neighbours</sub> | `neighbors` | Die direkten Nachbarn des Bots suchen (sendet eine Anfrage über Funk). **DM** |
| `webviewer`<br><sub>auch: web, viewer, wv</sub> | `webviewer status` | Die Verbindung mit dem Dashboard verwalten. **DM** |
| `feed`<br><sub>auch: feeds, rss</sub> | `feed subscribe rss <url> <kanal>` | RSS- und API-Feeds verwalten. **DM** |
| `announce` | `announce <trigger>` | Eine vorbereitete Mitteilung an Kanäle senden (wer auf der Announcements-Liste steht). **DM** |

Die **Begrüßung** (Karte *greeter*, standardmäßig aus) hat keinen Befehl: der Bot begrüßt neue Leute selbst bei ihrer
ersten Nachricht.

## Spiele, gut zu wissen

- **XP (Mesh-RPG):** 1 pro Nachricht (höchstens 20 pro Tag), 2 pro Befehl (höchstens 10 pro Tag), 5 pro Check-in, 10 pro Karmapunkt, den du bekommst, 5 pro Hop deines besten DX (bis 10 Hops, also höchstens 50). Was du im öffentlichen Kanal schreibst, zählt auch.
- **Spielekanal:** ein Bot kann die Spiele in einem Kanal halten (Karte *GamesChannel*). Der **Vip|HA|🤖**-Bot macht das: `quiz`, `hangman`, `stem`, `peiling`, `checkin`, `karma`, `voorspel`, `xp` und `dx` funktionieren in **`#games`** und per DM; in anderen Kanälen sagt dir der Bot, wo es hingeht. XP zählt in jedem Kanal weiter.
- **Bots spielen nicht mit**: sie stehen nicht in den Ranglisten, können im F1-Spiel nicht tippen, und `xp`, `dx` oder `badge` mit einem Botnamen antwortet, dass Bots nicht mitspielen.
- `voorspel`, `herinner` und `f1 voorspel` laufen per DM: die trägt deinen Schlüssel, so kann niemand in deinem Namen spielen.
