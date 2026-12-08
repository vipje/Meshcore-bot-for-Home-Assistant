# Kommandoer til MeshCore-botten

*[Nederlands](COMMANDS.md) · [English](COMMANDS.en.md) · [Deutsch](COMMANDS.de.md) · [Français](COMMANDS.fr.md) · [Dansk](COMMANDS.da.md) · [Español](COMMANDS.es.md)*

Sådan bruger **Vip|HA|🤖**-botten dem; din egen bot virker på samme måde, med de kanaler, du selv vælger.

Botten svarer på det sprog, du skriver på: hollandsk, engelsk, tysk, fransk, dansk eller spansk. Selve kommandoordene er
de samme på alle sprog (mange er hollandske, som `pad`, `buien` eller `herinner`).

**Sådan bruger du dem:** skriv kommandoen i `#bot` eller `#test`, eller send den til botten som DM. I den offentlige
kanal (kanal 0) svarer botten ikke på kommandoer. Mere om én kommando: `help <kommando>`, for eksempel `help dx`.

Tegn: **DM** = kun som direkte besked · **#f1** = i kanalen #f1 eller som DM · 🌐 = kræver internet

## Indhold

- [Grundlæggende og hjælp](#grundlæggende-og-hjælp)
- [Mesh og radio](#mesh-og-radio)
- [Spil og fællesskab](#spil-og-fællesskab)
- [Farming Idle](#farming-idle)
- [Formel 1](#formel-1)
- [Nyttigt (Holland og Belgien)](#nyttigt-holland-og-belgien)
- [Vejr, sol og rummet](#vejr-sol-og-rummet)
- [Sjov](#sjov)
- [Sport](#sport)
- [Administration](#administration)

## Grundlæggende og hjælp

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `ping` | `ping` | Hurtig test: botten svarer 'Pong!' med hop, den repeater beskeden kom via, SNR, RSSI og rejsetid. |
| `test`<br><sub>også: t</sub> | `test [sætning]` | Forbindelsesinfo for din besked: rute, bytes pr. hop (1, 2 eller 3), SNR, RSSI og tidspunkt. |
| `hello`<br><sub>også: hi, hey, hola, bonjour, ...</sub> | `hello` | Hilser tilbage (i robotstil). Bemærk: 'hallo' er ikke med. |
| `help` | `help  /  help 2  /  help dx` | Liste over kommandoer pr. side, eller hjælp til én kommando. |
| `helpall` | `helpall` | Hele kommandolisten, næste side hver gang. |
| `cmd`<br><sub>også: cmds, commands</sub> | `cmd` | Kort liste over de tilgængelige kommandoer. |
| `version`<br><sub>også: ver</sub> | `version` | Hvilken version af botten der kører. |
| `contact` | `contact` | Bottens kontaktoplysninger. |
| `channels`<br><sub>også: channel</sub> | `channels [list\|#kanal]` | Oversigt over kendte hashtag-kanaler. |
| `dm` | `dm` | Skrevet i en kanal: botten sender dig en DM, så du kan bruge den privat fremover. |
| `info bot`<br><sub>også: infobot</sub> | `info bot` | Hvad denne bot er, og hvad du skal bruge til din egen bot. **DM** |
| `post`<br><sub>også: mail</sub> | `post Bob vi ses lørdag`  /  `post @[Dirk Jan] ringer du?`  /  `post` | Postkasse: en besked til en, der ikke er der. Så snart botten hører personen igen, sender den beskeden som DM (gyldig i 7 dage, højst 3 ventende pr. afsender). `post` alene viser, hvad af dit der stadig venter. |
| `ha` | `ha`  /  `ha stue temperatur`  /  `ha havelys tænd` | Home Assistant via mesh, **kun for bottens administrator** (nøgle under *Admin public keys*). Kun det, der står på kortet *Ha_Command*: én linje pr. entitet med det ord, du skriver efter `ha` (f.eks. `feest` for switch.feest_verlichting: `ha feest aan`). `ha feest` alene skifter; `ha feest status` viser kun tilstanden. Grupper (feltet *Groups* på kortet): `ha tuin uit` slukker alt i gruppen tuin. Ikke i `help`. **DM** |

## Mesh og radio

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `pad` | `pad` | Din beskeds rute på én linje: hop, km og repeatere (? = gæt). |
| `sig`<br><sub>også: signaal</sub> | `sig` | SNR, RSSI og hop for din besked med en vurdering (god/middel/svag). Praktisk, når man justerer en antenne. |
| `path`<br><sub>også: decode, route</sub> | `path  /  path 4a,c2,8c` | Lang udgave af ruten: hver repeater på sin egen linje. Lange svar får (1/2), (2/2). Med *Max hops shown* på kortet *path* er det altid én besked: så mange hop, eller færre hvis de ikke kan være der, og "+N hop mere". |
| `trace`<br><sub>også: tracer, tracert</sub> | `trace [sti]` | Trace langs en sti (frem og tilbage), med signalet pr. trin. Uden sti: din beskeds sti frem og tilbage. Lange stier (mange hop) fejler oftere; `tracer da,69` prøver et kort stykke. |
| `discover` | `discover` | De repeatere, botten hører direkte (0 hop), bedste signal først. Sender ikke selv noget ud. |
| `multitest`<br><sub>også: mt</sub> | `multitest` | Lytter i 6 sekunder og viser hver rute, din besked kom ind ad. |
| `prefix`<br><sub>også: lookup</sub> | `prefix 4a` | Hvilke repeatere der har et bestemt præfiks, med placering. 🌐 |
| `meshkaart`<br><sub>også: nodes</sub> | `meshkaart` | Hvor mange noder, repeatere og rooms botten hører (24 timer, 7 dage, nogensinde). |
| `whois` | `whois <navn eller nøgle>` | Kontaktkort for en kendt node, med niveau og titel i Mesh RPG. |
| `rptr` | `rptr  /  rptr buren  /  rptr accu 7d` | Status for administratorens repeater: batteri, oppetid, sendetid, naboer. |
| `stats` | `stats [messages\|channels\|paths\|adverts]` | Statistik for de seneste 24 timer. |
| `topu` | `topu  /  topu 7` | Top 5 over de mest aktive brugere (24 timer eller N dage), uden bots. |
| `topr` | `topr  /  topr 7` | Top 3 over de travleste repeatere. |
| `topc` | `topc  /  topc 7` | Top 5 over de mest brugte kommandoer. |
| `uptime` | `uptime` | Hvor længe botten har kørt. |
| `advert` | `advert` | Botten sender en flood-advert, så den igen dukker op på andres kort (højst én gang i timen). **DM** |
| `schedule` | `schedule` | De kommende planlagte beskeder, og hvor ofte botten annoncerer sig. |

## Spil og fællesskab

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `dx` | `dx  /  dx top [week\|maand\|ooit]  /  dx ik` | DX-jagt: rekorder for beskeden med flest hop, pr. uge, måned og nogensinde. |
| `xp`<br><sub>også: level</sub> | `xp  /  xp <navn>  /  xp top [week]` | Mesh RPG: XP, niveau og titel. Du får XP for beskeder, kommandoer, check-ins, karma og DX. |
| `badge`<br><sub>også: badges</sub> | `badge  /  badge <navn>` | Mesh RPG: de milepæle, du har nået (beskeder, aktive dage, hop, stimer, karma, niveauer). |
| `karma`<br><sub>også: topkarma</sub> | `karma <navn>  /  karma  /  karma top` | Tak nogen med et point (højst 3 om dagen, ikke dig selv eller en bot). |
| `checkin`<br><sub>også: meld, inchecken</sub> | `checkin  /  checkin top` | Tjek ind hver dag og byg en stime op. |
| `voorspel` | `voorspel  /  voorspel nieuw Spørgsmål? \| ja \| nej  /  voorspel 1` | Gættespil om et hvilket som helst spørgsmål. Spørg og svar via DM; 1 point for et rigtigt svar. |
| `peiling`<br><sub>også: kies</sub> | `peiling Hvor spiser vi? \| pizza \| pommes frites  →  kies 2` | Afstemning med flere valg i en kanal (2 til 5), stem med kies <nr>. |
| `stem`<br><sub>også: poll, ja, nee</sub> | `stem 15m pizza i aften?  →  ja / nee` | Ja/nej-afstemning i en kanal. |
| `prikbord` | `prikbord  /  prikbord pumpe til udlån  /  prikbord weg 3` | Opslagstavle: korte beskeder, der bliver i 7 dage. |
| `quiz` | `quiz` | Quizspørgsmål i kanalen. |
| `hangman` | `hangman` | Hængemand i kanalen. |
| `dice` | `dice 2d6` | Slå med terninger. |
| `roll` | `roll 100` | Tilfældigt tal fra 1 til tallet. |
| `magic8` | `magic8 Bliver det tørvejr?` | Magic 8-kuglen svarer på et ja/nej-spørgsmål. |

## Farming Idle

Et landbrugsspil, du spiller **via DM** med botten (så botten ved, at det er dig). Skriv `farm` i en kanal, så sender
botten dig selv en DM; svar der med `farm start`. Så afgrøder, høst dem, forarbejd dem i dit værksted til noget, der er
mere værd, sælg, spar op i banken og gå fra niveau 1 til 10.

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `farm` | `farm` | Din status: niveau, mønter, bank, hvad der er modent, og hvornår resten er. **DM** |
| `farm start` | `farm start` | Start din gård: 4 marker og 200 mønter. **DM** |
| `farm shop`<br><sub>også: winkel, seeds</sub> | `farm shop`  /  `farm shop tomaat`  /  `farm seeds tomaat 5` | Frøbutikken: hvad du kan købe på dit niveau (pris, vækstid, antal høster), alt om én afgrøde, eller køb frø til din lade (så senere eller sælg på markedet). **DM** |
| `farm sow`<br><sub>også: plant, zaai</sub> | `farm sow tomato 4` | Så på dine tomme marker. Dine egne frø først, resten køber du. **DM** |
| `farm harvest`<br><sub>også: oogst</sub> | `farm harvest` | Høst alt, der er modent; det kommer i din lade. En plante giver flere høster (tomat 10x) og vokser igen efter hver; først når den er brugt op, er marken tom. **DM** |
| `farm clear`<br><sub>også: ruim</sub> | `farm clear tomaat`  /  `farm clear 2`  /  `farm clear all` | Ryd marker for at så noget andet (planterne går tabt). **DM** |
| `farm barn` | `farm barn` | Hvad der er i din lade: afgrøder, produkter og frø. **DM** |
| `farm sell` | `farm sell`  /  `farm sell jam` | Sælg alt, eller én slags. **DM** |
| `farm make`<br><sub>også: verwerk</sub> | `farm make soup 2` | Lav et produkt af dine afgrøder i værkstedet (se tabellen). **DM** |
| `farm bank` | `farm bank`  /  `farm deposit 500`  /  `farm withdraw all` | Din opsparing: 1 % rente om dagen (højst 500 om dagen), sikker mod lommetyven. **DM** |
| `farm upgrade` | `farm upgrade`  /  `farm upgrade greenhouse` | En ekstra mark, et bedre drivhus (hurtigere), bedre jord (større høst) eller et større værksted. **DM** |
| `farm give` | `farm give Alex 100` | Giv mønter til en anden landmand. **DM** |
| `farm task` | `farm task` | Dagens opgave (den samme for alle: høst, lav eller sælg; hvor meget afhænger af dit niveau) og dine fremskridt. Belønning: mønter, farm-XP og 5 Mesh RPG-XP. **DM** |
| `farm market` | `farm market` | Hvad andre landmænd sælger, og hvad markedet selv køber (*Market buys*). Virker også i `#games`. |
| `farm deliver` | `farm deliver jam 5` | Sælg til markedet, når det efterspørger noget: du får markedets pris med det samme (ofte mere end med `farm sell`). Tæller for en salgsopgave. **DM** |
| `farm offer` | `farm offer jam 3 60` | Sæt afgrøder eller produkter til salg på markedet (antal, pris pr. stk.), gyldigt i 3 dage. **DM** |
| `farm buy`<br><sub>også: cancel</sub> | `farm buy 2`  /  `farm cancel 2` | Køb tilbud 2 fra markedet, eller træk dit eget tilbud tilbage. **DM** |
| `farm top` | `farm top` | De rigeste landmænd (mønter + bank). Virker også i `#games`. |
| `farm season`<br><sub>også: seizoen</sub> | `farm season` | Sæsonen (en måned, eller en uge hvis administratoren vælger det): top 5 i farm-XP denne sæson, din plads og de resterende dage. Top 3 får mønter; resultatet slås op i `#games`. **DM** |

**Afgrøder og produkter**

| Niveau | Afgrøde | Frø | Vokser | Udbytte pr. høst | Høster | Bliver til |
|---|---|---|---|---|---|---|
| 1 | tomat | 20 | 1 t | 2–4 × 3 | 10× | tomatsuppe (4 tomater, 1 t), pasta (8 tomater, 3 t) |
| 2 | jordbær | 60 | 2 t | 3–5 × 6 | 8× | marmelade (5 jordbær, 2 t) |
| 3 | græskar | 150 | 4 t | 1–2 × 40 | 6× | græskarlygte (1 græskar, 1 t) |
| 4 | hash | 300 | 6 t | 2–3 × 50 | 5× | joint (2 hash, 1 t) |
| 5 | drue | 500 | 8 t | 4–6 × 45 | 8× | vin (6 druer, 12 t) |
| 6 | solsikke | 800 | 10 t | 3–5 × 95 | 6× | olie (3 solsikker, 4 t) |
| 7 | æble | 1200 | 12 t | 5–7 × 100 | 10× | æbletærte (4 æbler, 3 t) |
| 8 | humle | 2000 | 16 t | 4–6 × 210 | 8× | øl (3 humle, 8 t) |
| 9 | kaffe | 3500 | 20 t | 3–5 × 430 | 8× | espresso (2 kaffe, 2 t) |
| 10 | kakao | 6000 | 24 t | 3–5 × 700 | 8× | chokolade (2 kakao, 6 t) |

- Udbytte: antal stk. × salgspris pr. stk. Efter den sidste høst er planten brugt op, og marken er tom.
- Hvert høstet stykke har 1 % chance for et **frø**: et gratis frø til næste gang.
- Dit niveau stiger med XP fra høst og forarbejdning; hvert niveau giver en ny afgrøde.
- Nogle gange sker der noget ved høsten: en **rekordhøst** (dobbelt), en **storm** (én mark tabt), en **lommetyv**
  (10 % af dine mønter, ikke af banken) eller en **kontrol**, når du høster hash.
- Hver morgen kl. 06:00 slår botten dagens opgave op i `#games`, kl. 12:00 hvad markedet køber (kun når der er en åben
  købsordre) og kl. 14:00 en invitation til at være med (kortet *FarmDaily*).
- En botejer kan slå afgrøder fra (kortet *farm*), for eksempel hash.

## Formel 1

Virker i kanalen `#f1` og via DM. Dataene kommer fra Home Assistants F1-integration (f1_sensor).

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `f1`<br><sub>også: next</sub> | `f1` | Næste løb: navn, sted og weekendens starttider. **#f1** |
| `f1 standings`<br><sub>også: stand, wk</sub> | `f1 standings` | Kørermesterskabet (top 10). **#f1** |
| `f1 constructors`<br><sub>også: team, teams</sub> | `f1 constructors` | Konstruktørmesterskabet (top 10). **#f1** |
| `f1 driver`<br><sub>også: coureur</sub> | `f1 driver VER`  /  `f1 driver verstappen`  /  `f1 driver 1` | Én kører: placering i mesterskabet, point, sejre, team og startnummer. **#f1** |
| `f1 result`<br><sub>også: uitslag</sub> | `f1 result` | Resultatet af det seneste løb. **#f1** |
| `f1 sprint` | `f1 sprint` | Resultatet af det seneste sprintløb. **#f1** |
| `f1 weekend`<br><sub>også: schedule, times</sub> | `f1 weekend` | Alle sessioner i næste løbsweekend i din tid: træning, kvalifikation, sprint og løb. **#f1** |
| `f1 grid`<br><sub>også: start</sub> | `f1 grid` | Startopstillingen (top 10) efter kvalifikationen; før det siger botten, hvornår kvalifikationen er. **#f1** |
| `f1 calendar`<br><sub>også: kalender, races</sub> | `f1 calendar` | De kommende løb med dato og tid. **#f1** |
| `f1 live`<br><sub>også: now, nu</sub> | `f1 live` | Under en session: hvilken session, omgang, flag og feltets top. **#f1** |
| `f1 weather`<br><sub>også: weer</sub> | `f1 weather` | Under en session: luft- og banetemperatur, luftfugtighed, vind og om det regner. **#f1** |
| `f1 pit`<br><sub>også: pitstops</sub> | `f1 pit` | Under en session: de seneste pitstop med omgang og holdetid. **#f1** |
| `f1 predict`<br><sub>også: voorspel</sub> | `f1 predict VER`  /  `f1 predict VER NOR LEC` | Gæt vinderen, eller din top 3 i rækkefølge, med koden på tre bogstaver. **DM** |
| `f1 game`<br><sub>også: spel, punten</sub> | `f1 game` | Stillingen i gættespillet denne sæson. **#f1** |
| `f1 me`<br><sub>også: ik</sub> | `f1 me` | Dine egne point, din plads og dit gæt på næste løb. **DM** |

`f1 live`, `f1 weather` og `f1 pit` virker kun under en session. Ellers siger botten, hvor længe der er til næste
session, for eksempel "Kvalifikationen starter om 2:15 t".

**Gættespillet**
- Du gætter via DM til botten (den bærer din nøgle, så ingen kan spille i dit navn).
- Du kan ændre dit gæt, indtil weekendens første kvalifikation starter; det sidste tæller.
- **Kun vinderen** (`f1 predict VER`): rigtigt = **5 point**, din kører blev nr. 2 eller 3 = **2 point**.
- **Din top 3** (`f1 predict VER NOR LEC`): pr. kører på den rigtige plads **5 point**, i top 3 men på en anden plads
  **2 point**, og **3 ekstra point**, når alle tre er helt rigtige. Altså højst 18 point pr. løb.
- Pointene lægges til efter løbet; `f1 game` viser stillingen. Hver bot kan ændre pointene (kortet *F1*).

## Nyttigt (Holland og Belgien)

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `herinner`<br><sub>også: remind</sub> | `herinner 30m pizza  /  herinner 18:30 antenne  /  herinner lijst` | Personlig påmindelse, du får en DM på det tidspunkt, du valgte. **DM** |
| `noodnummers`<br><sub>også: nood</sub> | `noodnummers` | 112 og de regionale hjælpenumre. Spurgt i en kanal kommer svaret som DM. |
| `aed` | `aed Heerlen` | De nærmeste hjertestartere (AED). Spurgt i en kanal kommer svaret som DM. 🌐 |
| `p2000` | `p2000`, `p2000 3`, `p2000 spoed`, `p2000 heerlen`, `p2000 vandaag` | Hollandske meldinger fra beredskabet på forespørgsel: de seneste, et sted, kun hastende, eller antallet på 24 timer. Kun i P2000-kanalen og via DM (kortet **P2000**). 🌐 |
| `buien`<br><sub>også: buienradar</sub> | `buien  /  buien Weert` | Regn de næste 2 timer, pr. 10 minutter (Buienradar). 🌐 |
| `weerwaarschuwing`<br><sub>også: gladheid</sub> | `weerwaarschuwing` | Aktuel vejrvarsling fra KNMI. 🌐 |
| `beving` | `beving` | Nylige jordskælv i og omkring Holland (KNMI). 🌐 |
| `storing` | `storing kpn` | Driftsforstyrrelser hos et teleselskab. 🌐 |
| `file` | `file Maastricht` | Køer og ulykker nær et sted. 🌐 |
| `wegwerk` | `wegwerk Sittard` | Vejarbejde nær et sted. 🌐 |
| `ov` | `ov Heerlen station` | Næste afgange med offentlig transport. 🌐 |
| `tanken` | `tanken` | Dagens landsdækkende gennemsnitspriser på brændstof (CBS). 🌐 |
| `laadpaal` | `laadpaal Kerkrade` | Ladestandere i nærheden. 🌐 |
| `energieprijs` | `energieprijs` | Aktuel dynamisk elpris. 🌐 |
| `waterstand` | `waterstand` | Vandstanden i Maas-floden. 🌐 |
| `straling` | `straling Maastricht` | Vejledende strålingsniveau. 🌐 |
| `kenteken` | `kenteken HDJ-60-R` | Slå en hollandsk nummerplade op (RDW). Belgiske og tyske plader understøttes ikke (ingen gratis kilde). 🌐 |
| `feestdag`<br><sub>også: vandaag</sub> | `feestdag` | Helligdage i Holland og Belgien. |

## Vejr, sol og rummet

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `wx`<br><sub>også: weather</sub> | `wx Heerlen  /  wx Heerlen 7d` | Vejrudsigt for et sted. 🌐 |
| `rain`<br><sub>også: nowcast, snow</sub> | `rain Heerlen` | Hvornår det regner eller sner (også uden for NL/BE). 🌐 |
| `aqi`<br><sub>også: air, airquality</sub> | `aqi Maastricht` | Luftkvalitet for et sted. 🌐 |
| `sun` | `sun` | Solopgang og solnedgang. |
| `moon` | `moon` | Månefase og måneopgang/-nedgang. |
| `aurora`<br><sub>også: kp</sub> | `aurora` | Prognose for nordlys (KP-indeks). 🌐 |
| `solar` | `solar` | Solaktivitet og HF-bånd. 🌐 |
| `hfcond` | `hfcond` | HF-forhold for radioamatører. 🌐 |
| `solarforecast`<br><sub>også: sf</sub> | `sf Heerlen 4000` | Forventet udbytte fra solpaneler. 🌐 |
| `satpass` | `satpass iss` | Hvornår en satellit passerer. 🌐 |
| `airplanes`<br><sub>også: planes, aircraft</sub> | `airplanes`  /  `airplanes here`  /  `airplanes 50.9,5.9` | Fly over botten (eller et sted), med højde og type. Slået fra som standard (kortet *airplanes*). Enhederne vælges på det kort: metrisk, imperial eller luftfart. 🌐 |
| `alert`<br><sub>også: incident</sub> | `alert <sted>` | Aktive nødudrykninger (PulsePoint, mest USA). 🌐 |
| `gwx`<br><sub>også: globalweather, gwxa</sub> | `gwx Tokyo`  /  `gwx Tokyo 3d` | Vejr for ethvert sted i verden (Open-Meteo). Har sit eget kort *gwx* siden 1.7.0. 🌐 |

## Sjov

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `weetje`<br><sub>også: wistje</sub> | `weetje` | En tilfældig fun fact (på hollandsk). |
| `quote`<br><sub>også: citaat</sub> | `quote` | Et tilfældigt citat. |
| `joke`<br><sub>også: jokes</sub> | `joke` | En tilfældig vittighed. 🌐 |
| `dadjoke` | `dadjoke` | En far-joke. 🌐 |
| `morse` | `morse SOS` | Tekst til morsekode og tilbage. |
| `sudo`<br><sub>også: ls -la, rm -rf, ...</sub> | `sudo make coffee` | Lader som om, du hacker en skurks computer. |
| `catfact`<br><sub>også: cat, meow</sub> | `catfact` | Et faktum om katte (skjult kommando). 🌐 |

## Sport

Resultater, kampprogram og stillinger: fodbold (Holland, Europa, UEFA og FIFA), amerikansk sport (NFL, NBA, MLB, NHL,
MLS, ...) og NCAA. Hver kommando har et ord på hvert sprog. Standardhold, et hold pr. kanal og hvilke turneringer botten
kender, står på kortet *uitslag*. Data fra ESPN.

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `sports`<br><sub>også: score, scores</sub> | `sports ajax` | Sportsresultater og kampprogram. 🌐 |
| `uitslag`<br><sub>også: result, results, ergebnis, resultat, resultado</sub> | `resultat fck`, `resultat superliga` | Seneste resultat eller live-stilling for et hold eller en turnering: fodbold (NL, Europa, UEFA), amerikansk sport og NCAA. Uden noget efter: holdene på kortet *uitslag*, hvor du også slår grupper af turneringer til eller fra. 🌐 |
| `programma`<br><sub>også: fixtures, spielplan, calendrier, kampe, calendario</sub> | `kampe fck` | Næste kampe for et hold (i alle turneringer) eller næste runde i en turnering. 🌐 |
| `stand`<br><sub>også: standings, tabelle, classement, stilling, clasificacion</sub> | `stilling superliga`, `stilling brøndby` | Top 5 i en turnering, eller hvor et hold står; college: AP Top 25 og konferencens stilling. To hold med samme navn: skriv turneringen efter, f.eks. `stilling psv vrouwen eredivisie`. 🌐 |
| `wc`<br><sub>også: worldcup</sub> | `wc`  /  `wc group A`  /  `wc denmark` | VM i fodbold: resultater, gruppestillinger og et lands kampe (kun under turneringen). 🌐 |

## Administration

Kun for bottens administrator: nøglerne under *Admin public keys* (`admin_pubkeys`). Hvilke kommandoer der hører til,
står i `admin_commands`; dette er standarden.

| Kommando | Eksempel | Hvad den gør |
|---|---|---|
| `status` | `status` | Bottens tilstand: oppetid, radio, kontakter og fejl. |
| `botlist`<br><sub>også: botlijst</sub> | `botlist add <navn>`  /  `botlist check <navn>` | Markér et navn som bot, eller som aldrig en bot. |
| `cleanup`<br><sub>også: opschonen</sub> | `cleanup`  /  `cleanup stale now` | Ryd op i radioens kontaktliste. |
| `reload`<br><sub>også: reloadconfig, configreload</sub> | `reload` | Læs indstillingerne igen uden genstart. **DM** |
| `channelpause`<br><sub>også: channelresume</sub> | `channelpause`  /  `channelresume` | Sæt bottens svar i kanaler på pause, eller genoptag dem. **DM** |
| `repeater`<br><sub>også: repeaters, rp</sub> | `repeater status` | Administrér og ryd op i repeaterne i radioens kontaktliste. **DM** |
| `neighbors`<br><sub>også: neighbours</sub> | `neighbors` | Find bottens direkte naboer (sender en forespørgsel ud). **DM** |
| `webviewer`<br><sub>også: web, viewer, wv</sub> | `webviewer status` | Administrér forbindelsen til dashboardet. **DM** |
| `feed`<br><sub>også: feeds, rss</sub> | `feed subscribe rss <url> <kanal>` | Administrér RSS- og API-feeds. **DM** |
| `announce` | `announce <trigger>` | Send en forberedt meddelelse til kanaler (den, der står på announcements-listen). **DM** |

**Velkomsten** (kortet *greeter*, slået fra som standard) har ingen kommando: botten byder selv nye folk velkommen ved
deres første besked.

## Spil, godt at vide

- **XP (Mesh RPG):** 1 pr. besked (højst 20 om dagen), 2 pr. kommando (højst 10 om dagen), 5 pr. check-in, 10 pr. karmapoint, du får, 5 pr. hop i dit bedste DX (op til 10 hop, altså højst 50). Det, du skriver i den offentlige kanal, tæller også.
- **Spilkanal:** en bot kan holde spillene i én kanal (kortet *GamesChannel*). **Vip|HA|🤖**-botten gør det: `quiz`, `hangman`, `stem`, `peiling`, `checkin`, `karma`, `voorspel`, `xp` og `dx` virker i **`#games`** og via DM; i andre kanaler fortæller botten, hvor du skal hen. XP tæller videre i alle kanaler.
- **Bots er ikke med**: de står ikke på ranglisterne, kan ikke gætte i F1-spillet, og `xp`, `dx` eller `badge` med et botnavn svarer, at bots ikke er med.
- `voorspel`, `herinner` og `f1 voorspel` går via DM: den bærer din nøgle, så ingen kan spille i dit navn.
