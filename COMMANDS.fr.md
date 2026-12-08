# Commandes du bot MeshCore

*[Nederlands](COMMANDS.md) · [English](COMMANDS.en.md) · [Deutsch](COMMANDS.de.md) · [Français](COMMANDS.fr.md) · [Dansk](COMMANDS.da.md) · [Español](COMMANDS.es.md)*

Voici comment le bot **Vip|HA|🤖** les utilise ; votre propre bot fonctionne de la même façon, avec les canaux que vous
choisissez.

Le bot répond dans la langue dans laquelle vous écrivez : néerlandais, anglais, allemand, français, danois ou espagnol.
Les mots des commandes restent les mêmes dans toutes les langues (beaucoup sont en néerlandais, comme `pad`, `buien` ou
`herinner`).

**Comment les utiliser :** tapez la commande dans `#bot` ou `#test`, ou envoyez-la au bot en DM. Dans le canal public
(canal 0), le bot ne répond pas aux commandes. Plus d'infos sur une commande : `help <commande>`, par exemple `help dx`.

Signes : **DM** = uniquement en message direct · **#f1** = dans le canal #f1 ou en DM · 🌐 = a besoin d'internet

## Sommaire

- [Bases et aide](#bases-et-aide)
- [Mesh et radio](#mesh-et-radio)
- [Jeux et communauté](#jeux-et-communauté)
- [Farming Idle](#farming-idle)
- [Formule 1](#formule-1)
- [Pratique (Pays-Bas et Belgique)](#pratique-pays-bas-et-belgique)
- [Météo, soleil et espace](#météo-soleil-et-espace)
- [Pour rire](#pour-rire)
- [Sport](#sport)
- [Administration](#administration)

## Bases et aide

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `ping` | `ping` | Test rapide : le bot répond 'Pong!' avec les sauts, le répéteur par lequel c'est passé, le SNR, le RSSI et le temps de trajet. |
| `test`<br><sub>aussi : t</sub> | `test [phrase]` | Infos de connexion de votre message : route, octets par saut (1, 2 ou 3), SNR, RSSI et heure. |
| `hello`<br><sub>aussi : hi, hey, hola, bonjour, ...</sub> | `hello` | Vous salue en retour (style robot). Attention : 'hallo' n'en fait pas partie. |
| `help` | `help  /  help 2  /  help dx` | Liste des commandes par page, ou aide sur une commande. |
| `helpall` | `helpall` | La liste complète des commandes, la page suivante à chaque fois. |
| `cmd`<br><sub>aussi : cmds, commands</sub> | `cmd` | Courte liste des commandes disponibles. |
| `version`<br><sub>aussi : ver</sub> | `version` | Quelle version du bot tourne. |
| `contact` | `contact` | Coordonnées du bot. |
| `channels`<br><sub>aussi : channel</sub> | `channels [list\|#canal]` | Aperçu des canaux hashtag connus. |
| `dm` | `dm` | Tapée dans un canal : le bot vous envoie un DM, pour l'utiliser en privé ensuite. |
| `info bot`<br><sub>aussi : infobot</sub> | `info bot` | Ce qu'est ce bot et ce qu'il vous faut pour avoir le vôtre. **DM** |
| `post`<br><sub>aussi : mail</sub> | `post Bob à samedi`  /  `post @[Dirk Jan] tu m'appelles ?`  /  `post` | Boîte aux lettres : un message pour quelqu'un qui n'est pas là. Dès que le bot entend de nouveau cette personne, il le lui envoie en DM (valable 7 jours, au plus 3 en attente par expéditeur). `post` seul montre ce qui attend encore de votre part. |
| `ha` | `ha`  /  `ha salon température`  /  `ha lumière jardin on` | Home Assistant par le mesh, **uniquement pour l'administrateur du bot** (clé dans *Admin public keys*). Seulement ce qui est sur la carte *Ha_Command* : une ligne par entité avec le mot que vous tapez après `ha` (par ex. `feest` pour switch.feest_verlichting : `ha feest aan`). `ha feest` seul bascule ; `ha feest status` montre seulement l'état. Groupes (champ *Groups* sur la carte) : `ha tuin uit` éteint tout le groupe tuin. Pas dans `help`. **DM** |

## Mesh et radio

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `pad` | `pad` | La route de votre message en une ligne : sauts, km et répéteurs (? = estimation). |
| `sig`<br><sub>aussi : signaal</sub> | `sig` | SNR, RSSI et sauts de votre message avec un verdict (bon/moyen/faible). Pratique pour régler une antenne. |
| `path`<br><sub>aussi : decode, route</sub> | `path  /  path 4a,c2,8c` | Version longue de la route : chaque répéteur sur sa propre ligne. Les longues réponses reçoivent (1/2), (2/2). Avec *Max hops shown* sur la carte *path*, c'est toujours un seul message : ce nombre de sauts, ou moins s'ils ne tiennent pas, et "+N sauts de plus". |
| `trace`<br><sub>aussi : tracer, tracert</sub> | `trace [chemin]` | Trace le long d'un chemin (aller et retour), avec le signal à chaque étape. Sans chemin : le chemin de votre message aller-retour. Les longs chemins (beaucoup de sauts) échouent plus souvent ; `tracer da,69` essaie un court tronçon. |
| `discover` | `discover` | Les répéteurs que le bot entend directement (0 saut), meilleur signal en premier. N'émet rien lui-même. |
| `multitest`<br><sub>aussi : mt</sub> | `multitest` | Écoute pendant 6 secondes et montre chaque route par laquelle votre message est arrivé. |
| `prefix`<br><sub>aussi : lookup</sub> | `prefix 4a` | Quels répéteurs ont un préfixe donné, avec leur emplacement. 🌐 |
| `meshkaart`<br><sub>aussi : nodes</sub> | `meshkaart` | Combien de nœuds, répéteurs et rooms le bot entend (24 heures, 7 jours, depuis toujours). |
| `whois` | `whois <nom ou clé>` | Fiche d'un nœud connu, avec niveau et titre dans le Mesh RPG. |
| `rptr` | `rptr  /  rptr buren  /  rptr accu 7d` | État du répéteur de l'administrateur : batterie, uptime, temps d'antenne, voisins. |
| `stats` | `stats [messages\|channels\|paths\|adverts]` | Statistiques des dernières 24 heures. |
| `topu` | `topu  /  topu 7` | Top 5 des utilisateurs les plus actifs (24 heures ou N jours), sans les bots. |
| `topr` | `topr  /  topr 7` | Top 3 des répéteurs les plus chargés. |
| `topc` | `topc  /  topc 7` | Top 5 des commandes les plus utilisées. |
| `uptime` | `uptime` | Depuis combien de temps le bot tourne. |
| `advert` | `advert` | Le bot envoie un advert en flood, pour réapparaître sur les cartes des autres (au plus une fois par heure). **DM** |
| `schedule` | `schedule` | Les prochains messages planifiés et la fréquence à laquelle le bot s'annonce. |

## Jeux et communauté

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `dx` | `dx  /  dx top [week\|maand\|ooit]  /  dx ik` | Chasse au DX : records du message avec le plus de sauts, par semaine, mois et depuis toujours. |
| `xp`<br><sub>aussi : level</sub> | `xp  /  xp <nom>  /  xp top [week]` | Mesh RPG : XP, niveau et titre. On gagne de l'XP avec les messages, commandes, check-ins, karma et DX. |
| `badge`<br><sub>aussi : badges</sub> | `badge  /  badge <nom>` | Mesh RPG : les étapes atteintes (messages, jours actifs, sauts, séries, karma, niveaux). |
| `karma`<br><sub>aussi : topkarma</sub> | `karma <nom>  /  karma  /  karma top` | Remercier quelqu'un avec un point (3 par jour au plus, pas vous-même ni un bot). |
| `checkin`<br><sub>aussi : meld, inchecken</sub> | `checkin  /  checkin top` | Pointer chaque jour et construire une série. |
| `voorspel` | `voorspel  /  voorspel nieuw Question ? \| oui \| non  /  voorspel 1` | Jeu de pronostics pour n'importe quelle question. Poser et répondre en DM ; 1 point par bonne réponse. |
| `peiling`<br><sub>aussi : kies</sub> | `peiling On mange où ? \| pizza \| frites  →  kies 2` | Sondage à choix multiples dans un canal (2 à 5 choix), votez avec kies <nr>. |
| `stem`<br><sub>aussi : poll, ja, nee</sub> | `stem 15m pizza ce soir ?  →  ja / nee` | Vote oui/non dans un canal. |
| `prikbord` | `prikbord  /  prikbord pompe à prêter  /  prikbord weg 3` | Tableau d'affichage : de courts messages qui restent 7 jours. |
| `quiz` | `quiz` | Question de quiz dans le canal. |
| `hangman` | `hangman` | Le pendu dans le canal. |
| `dice` | `dice 2d6` | Lancer des dés. |
| `roll` | `roll 100` | Nombre au hasard de 1 jusqu'au nombre. |
| `magic8` | `magic8 Va-t-il faire sec ?` | La boule magique répond à une question oui/non. |

## Farming Idle

Un jeu de ferme auquel vous jouez **en DM** avec le bot (ainsi le bot sait que c'est vous). Tapez `farm` dans un canal et
le bot vous envoie lui-même un DM ; répondez-y avec `farm start`. Semez, récoltez, transformez dans votre atelier en
quelque chose qui vaut plus, vendez, épargnez à la banque et passez du niveau 1 au niveau 10.

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `farm` | `farm` | Votre situation : niveau, pièces, banque, ce qui est mûr et quand le reste le sera. **DM** |
| `farm start` | `farm start` | Démarrez votre ferme : 4 champs et 200 pièces. **DM** |
| `farm shop`<br><sub>aussi : winkel, seeds</sub> | `farm shop`  /  `farm shop tomaat`  /  `farm seeds tomaat 5` | Le magasin de graines : ce que vous pouvez acheter à votre niveau (prix, temps de pousse, nombre de récoltes), tout sur une culture, ou acheter des graines pour votre grange (semer plus tard ou vendre au marché). **DM** |
| `farm sow`<br><sub>aussi : plant, zaai</sub> | `farm sow tomato 4` | Semer sur vos champs vides. Vos propres graines d'abord, vous achetez le reste. **DM** |
| `farm harvest`<br><sub>aussi : oogst</sub> | `farm harvest` | Récolter tout ce qui est mûr ; cela va dans votre grange. Une plante donne plusieurs récoltes (tomate 10x) et repousse après chacune ; le champ n'est vide que lorsqu'elle est épuisée. **DM** |
| `farm clear`<br><sub>aussi : ruim</sub> | `farm clear tomaat`  /  `farm clear 2`  /  `farm clear all` | Vider des champs pour semer autre chose (les plantes sont perdues). **DM** |
| `farm barn` | `farm barn` | Ce qu'il y a dans votre grange : récoltes, produits et graines. **DM** |
| `farm sell` | `farm sell`  /  `farm sell jam` | Tout vendre, ou une seule sorte. **DM** |
| `farm make`<br><sub>aussi : verwerk</sub> | `farm make soup 2` | Fabriquer un produit avec vos récoltes à l'atelier (voir le tableau). **DM** |
| `farm bank` | `farm bank`  /  `farm deposit 500`  /  `farm withdraw all` | Votre épargne : 1 % d'intérêts par jour (500 au plus par jour), à l'abri du pickpocket. **DM** |
| `farm upgrade` | `farm upgrade`  /  `farm upgrade greenhouse` | Un champ de plus, une meilleure serre (plus rapide), un meilleur sol (plus grosses récoltes) ou un atelier plus grand. **DM** |
| `farm give` | `farm give Alex 100` | Donner des pièces à un autre fermier. **DM** |
| `farm task` | `farm task` | La tâche du jour (la même pour tous : récolter, fabriquer ou vendre ; la quantité dépend de votre niveau) et votre avancement. Récompense : pièces, XP de ferme et 5 XP Mesh RPG. **DM** |
| `farm market` | `farm market` | Ce que les autres fermiers proposent, et ce que le marché achète lui-même (*Market buys*). Marche aussi dans `#games`. |
| `farm deliver` | `farm deliver jam 5` | Vendre au marché quand il demande quelque chose : vous recevez tout de suite le prix du marché (souvent plus qu'avec `farm sell`). Compte pour une tâche de vente. **DM** |
| `farm offer` | `farm offer jam 3 60` | Proposer des récoltes ou des produits au marché (nombre, prix à l'unité), valable 3 jours. **DM** |
| `farm buy`<br><sub>aussi : cancel</sub> | `farm buy 2`  /  `farm cancel 2` | Acheter l'offre 2 du marché, ou retirer votre propre offre. **DM** |
| `farm top` | `farm top` | Les fermiers les plus riches (pièces + banque). Marche aussi dans `#games`. |
| `farm season`<br><sub>aussi : seizoen</sub> | `farm season` | La saison (un mois, ou une semaine si l'administrateur le choisit) : le top 5 en XP de ferme de cette saison, votre place et les jours restants. Le top 3 reçoit des pièces ; le résultat est publié dans `#games`. **DM** |

**Cultures et produits**

| Niveau | Culture | Graine | Pousse | Rendement par récolte | Récoltes | Devient |
|---|---|---|---|---|---|---|
| 1 | tomate | 20 | 1 h | 2–4 × 3 | 10× | soupe de tomates (4 tomates, 1 h), pâtes (8 tomates, 3 h) |
| 2 | fraise | 60 | 2 h | 3–5 × 6 | 8× | confiture (5 fraises, 2 h) |
| 3 | citrouille | 150 | 4 h | 1–2 × 40 | 6× | lanterne d'Halloween (1 citrouille, 1 h) |
| 4 | herbe | 300 | 6 h | 2–3 × 50 | 5× | joint (2 herbe, 1 h) |
| 5 | raisin | 500 | 8 h | 4–6 × 45 | 8× | vin (6 raisins, 12 h) |
| 6 | tournesol | 800 | 10 h | 3–5 × 95 | 6× | huile (3 tournesols, 4 h) |
| 7 | pomme | 1200 | 12 h | 5–7 × 100 | 10× | tarte aux pommes (4 pommes, 3 h) |
| 8 | houblon | 2000 | 16 h | 4–6 × 210 | 8× | bière (3 houblon, 8 h) |
| 9 | café | 3500 | 20 h | 3–5 × 430 | 8× | espresso (2 café, 2 h) |
| 10 | cacao | 6000 | 24 h | 3–5 × 700 | 8× | chocolat (2 cacao, 6 h) |

- Rendement : nombre de pièces × prix de vente à la pièce. Après la dernière récolte, la plante est épuisée et le champ est vide.
- Chaque pièce récoltée a 1 % de chance de donner une **graine** : une graine gratuite pour la prochaine fois.
- Votre niveau monte avec l'XP des récoltes et de la transformation ; chaque niveau apporte une nouvelle culture.
- Parfois il se passe quelque chose à la récolte : une **récolte record** (double), une **tempête** (un champ perdu), un
  **pickpocket** (10 % de vos pièces, pas de la banque) ou un **contrôle** quand vous récoltez de l'herbe.
- Chaque matin à 06:00, le bot publie la tâche du jour dans `#games`, à 12:00 ce que le marché achète (seulement s'il y a
  une commande ouverte) et à 14:00 une invitation à jouer (carte *FarmDaily*).
- Le propriétaire d'un bot peut désactiver des cultures (carte *farm*), par exemple l'herbe.

## Formule 1

Fonctionne dans le canal `#f1` et en DM. Les données viennent de l'intégration F1 de Home Assistant (f1_sensor).

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `f1`<br><sub>aussi : next</sub> | `f1` | La prochaine course : nom, lieu et horaires du week-end. **#f1** |
| `f1 standings`<br><sub>aussi : stand, wk</sub> | `f1 standings` | Classement des pilotes (top 10). **#f1** |
| `f1 constructors`<br><sub>aussi : team, teams</sub> | `f1 constructors` | Classement des constructeurs (top 10). **#f1** |
| `f1 driver`<br><sub>aussi : coureur</sub> | `f1 driver VER`  /  `f1 driver verstappen`  /  `f1 driver 1` | Un pilote : place au championnat, points, victoires, équipe et numéro. **#f1** |
| `f1 result`<br><sub>aussi : uitslag</sub> | `f1 result` | Résultat de la dernière course. **#f1** |
| `f1 sprint` | `f1 sprint` | Résultat de la dernière course sprint. **#f1** |
| `f1 weekend`<br><sub>aussi : schedule, times</sub> | `f1 weekend` | Toutes les séances du prochain week-end de course à votre heure : essais, qualifications, sprint et course. **#f1** |
| `f1 grid`<br><sub>aussi : start</sub> | `f1 grid` | La grille de départ (top 10) après les qualifications ; avant, le bot dit quand elles ont lieu. **#f1** |
| `f1 calendar`<br><sub>aussi : kalender, races</sub> | `f1 calendar` | Les prochaines courses avec date et heure. **#f1** |
| `f1 live`<br><sub>aussi : now, nu</sub> | `f1 live` | Pendant une séance : quelle séance, tour, drapeau et la tête de course. **#f1** |
| `f1 weather`<br><sub>aussi : weer</sub> | `f1 weather` | Pendant une séance : température de l'air et de la piste, humidité, vent et s'il pleut. **#f1** |
| `f1 pit`<br><sub>aussi : pitstops</sub> | `f1 pit` | Pendant une séance : les derniers arrêts au stand avec tour et durée. **#f1** |
| `f1 predict`<br><sub>aussi : voorspel</sub> | `f1 predict VER`  /  `f1 predict VER NOR LEC` | Pronostiquez le vainqueur, ou votre top 3 dans l'ordre, avec le code à trois lettres. **DM** |
| `f1 game`<br><sub>aussi : spel, punten</sub> | `f1 game` | Classement du jeu de pronostics de cette saison. **#f1** |
| `f1 me`<br><sub>aussi : ik</sub> | `f1 me` | Vos points, votre place et votre pronostic pour la prochaine course. **DM** |

`f1 live`, `f1 weather` et `f1 pit` ne marchent que pendant une séance. Sinon, le bot dit dans combien de temps la
prochaine séance commence, par exemple "Les qualifications commencent dans 2:15 h".

**Le jeu de pronostics**
- Vous pronostiquez en DM au bot (il porte votre clé, personne ne peut donc jouer à votre place).
- Vous pouvez changer votre pronostic jusqu'au début de la première séance de qualification du week-end ; le dernier compte.
- **Vainqueur seul** (`f1 predict VER`) : juste = **5 points**, votre pilote 2e ou 3e = **2 points**.
- **Votre top 3** (`f1 predict VER NOR LEC`) : par pilote à la bonne place **5 points**, dans le top 3 mais à une autre
  place **2 points**, et **3 points en plus** si les trois sont exactement justes. Donc 18 points au plus par course.
- Les points sont ajoutés après la course ; `f1 game` montre le classement. Chaque bot peut changer les points (carte *F1*).

## Pratique (Pays-Bas et Belgique)

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `herinner`<br><sub>aussi : remind</sub> | `herinner 30m pizza  /  herinner 18:30 antenne  /  herinner lijst` | Rappel personnel, vous recevez un DM à l'heure choisie. **DM** |
| `noodnummers`<br><sub>aussi : nood</sub> | `noodnummers` | Le 112 et les numéros d'aide régionaux. Demandé dans un canal, la réponse arrive en DM. |
| `aed` | `aed Heerlen` | Les défibrillateurs (DAE) les plus proches. Demandé dans un canal, la réponse arrive en DM. 🌐 |
| `p2000` | `p2000`, `p2000 3`, `p2000 spoed`, `p2000 heerlen`, `p2000 vandaag` | Messages des services de secours néerlandais à la demande : les derniers, un lieu, seulement les urgents, ou le nombre sur 24 heures. Seulement dans le canal P2000 et en DM (carte **P2000**). 🌐 |
| `buien`<br><sub>aussi : buienradar</sub> | `buien  /  buien Weert` | La pluie des 2 prochaines heures, par 10 minutes (Buienradar). 🌐 |
| `weerwaarschuwing`<br><sub>aussi : gladheid</sub> | `weerwaarschuwing` | Alerte météo actuelle du KNMI. 🌐 |
| `beving` | `beving` | Séismes récents aux Pays-Bas et autour (KNMI). 🌐 |
| `storing` | `storing kpn` | Pannes chez un opérateur télécom. 🌐 |
| `file` | `file Maastricht` | Embouteillages et accidents près d'un lieu. 🌐 |
| `wegwerk` | `wegwerk Sittard` | Travaux routiers près d'un lieu. 🌐 |
| `ov` | `ov Heerlen station` | Prochains départs en transports en commun. 🌐 |
| `tanken` | `tanken` | Les prix moyens nationaux des carburants aujourd'hui (CBS). 🌐 |
| `laadpaal` | `laadpaal Kerkrade` | Bornes de recharge à proximité. 🌐 |
| `energieprijs` | `energieprijs` | Prix dynamique actuel de l'électricité. 🌐 |
| `waterstand` | `waterstand` | Niveau de la Meuse. 🌐 |
| `straling` | `straling Maastricht` | Niveau indicatif de radiation. 🌐 |
| `kenteken` | `kenteken HDJ-60-R` | Consulter une plaque d'immatriculation néerlandaise (RDW). Les plaques belges et allemandes ne sont pas prises en charge (pas de source gratuite). 🌐 |
| `feestdag`<br><sub>aussi : vandaag</sub> | `feestdag` | Jours fériés aux Pays-Bas et en Belgique. |

## Météo, soleil et espace

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `wx`<br><sub>aussi : weather</sub> | `wx Heerlen  /  wx Heerlen 7d` | Prévisions météo pour un lieu. 🌐 |
| `rain`<br><sub>aussi : nowcast, snow</sub> | `rain Heerlen` | Quand il va pleuvoir ou neiger (aussi hors NL/BE). 🌐 |
| `aqi`<br><sub>aussi : air, airquality</sub> | `aqi Maastricht` | Qualité de l'air pour un lieu. 🌐 |
| `sun` | `sun` | Lever et coucher du soleil. |
| `moon` | `moon` | Phase de la lune et lever/coucher de la lune. |
| `aurora`<br><sub>aussi : kp</sub> | `aurora` | Prévision d'aurores boréales (indice KP). 🌐 |
| `solar` | `solar` | Activité solaire et bandes HF. 🌐 |
| `hfcond` | `hfcond` | Conditions de propagation HF pour les radioamateurs. 🌐 |
| `solarforecast`<br><sub>aussi : sf</sub> | `sf Heerlen 4000` | Production attendue de panneaux solaires. 🌐 |
| `satpass` | `satpass iss` | Quand un satellite passe au-dessus. 🌐 |
| `airplanes`<br><sub>aussi : planes, aircraft</sub> | `airplanes`  /  `airplanes here`  /  `airplanes 50.9,5.9` | Les avions au-dessus du bot (ou d'un lieu), avec altitude et type. Désactivé par défaut (carte *airplanes*). Les unités se choisissent sur cette carte : métrique, impérial ou aviation. 🌐 |
| `alert`<br><sub>aussi : incident</sub> | `alert <lieu>` | Interventions d'urgence en cours (PulsePoint, surtout aux États-Unis). 🌐 |
| `gwx`<br><sub>aussi : globalweather, gwxa</sub> | `gwx Tokyo`  /  `gwx Tokyo 3d` | Météo pour n'importe quel lieu du monde (Open-Meteo). Avec sa propre carte *gwx* depuis 1.7.0. 🌐 |

## Pour rire

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `weetje`<br><sub>aussi : wistje</sub> | `weetje` | Une anecdote au hasard (en néerlandais). |
| `quote`<br><sub>aussi : citaat</sub> | `quote` | Une citation au hasard. |
| `joke`<br><sub>aussi : jokes</sub> | `joke` | Une blague au hasard. 🌐 |
| `dadjoke` | `dadjoke` | Une blague à papa. 🌐 |
| `morse` | `morse SOS` | Texte en morse et inversement. |
| `sudo`<br><sub>aussi : ls -la, rm -rf, ...</sub> | `sudo make coffee` | Fait semblant que vous piratez l'ordinateur d'un méchant. |
| `catfact`<br><sub>aussi : cat, meow</sub> | `catfact` | Un fait sur les chats (commande cachée). 🌐 |

## Sport

Résultats, calendrier et classements : football (Pays-Bas, Europe, UEFA et FIFA), sports américains (NFL, NBA, MLB, NHL,
MLS, ...) et NCAA. Chaque commande a un mot dans chaque langue. Équipes par défaut, une équipe par canal et les
compétitions que le bot connaît se règlent sur la carte *uitslag*. Données d'ESPN.

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `sports`<br><sub>aussi : score, scores</sub> | `sports ajax` | Résultats et calendrier sportifs. 🌐 |
| `uitslag`<br><sub>aussi : result, results, ergebnis, resultat, resultado</sub> | `resultat psg`, `resultat ligue 1` | Dernier résultat ou score en direct d'une équipe ou d'une compétition : football (NL, Europe, UEFA), sports américains et NCAA. Sans rien derrière : les équipes de la carte *uitslag*, où vous activez ou désactivez aussi des groupes de compétitions. 🌐 |
| `programma`<br><sub>aussi : fixtures, spielplan, calendrier, kampe, calendario</sub> | `calendrier psg` | Prochains matchs d'une équipe (dans toutes les compétitions) ou la prochaine journée d'une compétition. 🌐 |
| `stand`<br><sub>aussi : standings, tabelle, classement, stilling, clasificacion</sub> | `classement ligue 1`, `classement lyon` | Top 5 d'une compétition, ou la place d'une équipe ; universitaire : AP Top 25 et le classement de la conférence. Deux équipes du même nom : ajoutez la compétition, par ex. `classement psv vrouwen eredivisie`. 🌐 |
| `wc`<br><sub>aussi : worldcup</sub> | `wc`  /  `wc group A`  /  `wc france` | Coupe du monde de football : résultats, classements des groupes et matchs d'un pays (seulement pendant le tournoi). 🌐 |

## Administration

Uniquement pour l'administrateur du bot : les clés sous *Admin public keys* (`admin_pubkeys`). Les commandes concernées
sont dans `admin_commands` ; voici la valeur par défaut.

| Commande | Exemple | Ce qu'elle fait |
|---|---|---|
| `status` | `status` | État du bot : uptime, radio, contacts et erreurs. |
| `botlist`<br><sub>aussi : botlijst</sub> | `botlist add <nom>`  /  `botlist check <nom>` | Marquer un nom comme bot, ou comme jamais un bot. |
| `cleanup`<br><sub>aussi : opschonen</sub> | `cleanup`  /  `cleanup stale now` | Nettoyer la liste de contacts de la radio. |
| `reload`<br><sub>aussi : reloadconfig, configreload</sub> | `reload` | Relire les réglages sans redémarrer. **DM** |
| `channelpause`<br><sub>aussi : channelresume</sub> | `channelpause`  /  `channelresume` | Mettre en pause les réponses du bot dans les canaux, ou les reprendre. **DM** |
| `repeater`<br><sub>aussi : repeaters, rp</sub> | `repeater status` | Gérer et nettoyer les répéteurs dans la liste de contacts de la radio. **DM** |
| `neighbors`<br><sub>aussi : neighbours</sub> | `neighbors` | Chercher les voisins directs du bot (envoie une demande sur les ondes). **DM** |
| `webviewer`<br><sub>aussi : web, viewer, wv</sub> | `webviewer status` | Gérer le lien avec le tableau de bord. **DM** |
| `feed`<br><sub>aussi : feeds, rss</sub> | `feed subscribe rss <url> <canal>` | Gérer les flux RSS et API. **DM** |
| `announce` | `announce <trigger>` | Envoyer une annonce préparée aux canaux (pour qui est sur la liste des annonces). **DM** |

L'**accueil** (carte *greeter*, désactivé par défaut) n'a pas de commande : le bot accueille lui-même les nouveaux à leur
premier message.

## Jeux, bon à savoir

- **XP (Mesh RPG) :** 1 par message (20 par jour au plus), 2 par commande (10 par jour au plus), 5 par check-in, 10 par point de karma reçu, 5 par saut de votre meilleur DX (jusqu'à 10 sauts, donc 50 au plus). Ce que vous écrivez dans le canal public compte aussi.
- **Canal de jeux :** un bot peut garder les jeux dans un seul canal (carte *GamesChannel*). Le bot **Vip|HA|🤖** le fait : `quiz`, `hangman`, `stem`, `peiling`, `checkin`, `karma`, `voorspel`, `xp` et `dx` marchent dans **`#games`** et en DM ; dans les autres canaux, le bot vous dit où aller. L'XP continue de compter dans tous les canaux.
- **Les bots ne participent pas** : ils ne sont pas dans les classements, ne peuvent pas pronostiquer au jeu F1, et `xp`, `dx` ou `badge` avec le nom d'un bot répond que les bots ne participent pas.
- `voorspel`, `herinner` et `f1 voorspel` passent par DM : il porte votre clé, personne ne peut donc jouer à votre place.
