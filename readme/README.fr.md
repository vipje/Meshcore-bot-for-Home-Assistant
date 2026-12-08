# Bot MeshCore pour Home Assistant

[![tests](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/actions/workflows/tests.yml)

*[English](../README.md) · [Nederlands](README.nl.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Dansk](README.da.md) · [Español](README.es.md)*

> **Basé sur [agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot)** d'Adam Gessaman et d'autres (MIT).
> Ce dépôt en fait des add-ons Home Assistant et y ajoute ses propres commandes, jeux et une couche Home Assistant.
> Il ne fait pas officiellement partie de ce projet ; voir [Merci](#merci).

Des add-ons Home Assistant pour un mesh MeshCore : un **bot** avec plus de 80 commandes (météo, trafic, transports en
commun, numéros d'urgence, jeux, F1, sport, ...) et un **proxy** pour que le bot et l'intégration
[meshcore-ha](https://github.com/meshcore-dev/meshcore-ha) puissent partager la même radio USB. Beaucoup de commandes
supplémentaires utilisent des données ouvertes néerlandaises et belges ; le bot répond en néerlandais, anglais, allemand,
français, danois ou espagnol.

| Add-on | Ce qu'il fait |
|---|---|
| [MeshCore Proxy](../meshcore-proxy/) | Partage une radio (USB, ou un companion WiFi) via TCP, pour que meshcore-ha et le bot puissent l'utiliser en même temps. |
| [MeshCore Bot](../meshcore-bot/) | [agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot) en add-on : tous les réglages dans Home Assistant et sur le tableau de bord, un tableau de bord dans la barre latérale de HA, room server, webhook, notifications et beaucoup de commandes et jeux en plus. |

```
                    ┌──────────────┐
  radio USB ──────► │ MeshCore     │ ◄────── meshcore-ha (intégration, optionnelle)
                    │ Proxy :5010  │ ◄────── MeshCore Bot (add-on)
                    └──────────────┘
```

## Ce qu'il vous faut

- **Home Assistant OS ou Supervised** (les add-ons ont besoin du Supervisor).
- **Une radio MeshCore avec le firmware companion** : en USB sur la machine qui fait tourner Home Assistant, ou un
  companion WiFi sur votre réseau (pratique quand Home Assistant tourne dans Proxmox ou une autre VM ; voir INSTALL.md).
  Avec une antenne pour votre bande (868 MHz en Europe). Par exemple le
  [Seeed XIAO ESP32S3 + Wio-SX1262](https://www.seeedstudio.com/XIAO-ESP32S3-for-Meshtastic-LoRa-with-3D-Printed-Enclosure-p-6314.html)
  avec le firmware du [projet MeshCore](https://github.com/meshcore-dev/MeshCore).
- **En option**, pour des fonctions en plus (désactivées par défaut, à activer partie par partie sur la page *Plugins* du
  tableau de bord) : [meshcore-ha](https://github.com/meshcore-dev/meshcore-ha) (état de votre répéteur, `rptr`),
  l'intégration HACS *f1_sensor* (le canal F1 et le jeu de pronostics), votre propre room server (notifications et chat).

## Installation en bref

Cliquez sur le bouton pour ajouter ce dépôt à votre Home Assistant, ou suivez l'étape 1 :

[![Ajouter le dépôt à Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fvipje%2FMeshcore-bot-for-Home-Assistant)

1. Dans Home Assistant : **Paramètres → Modules complémentaires → Boutique → ⋮ → Dépôts**, ajoutez
   `https://github.com/vipje/Meshcore-bot-for-Home-Assistant`.
2. Installez **MeshCore Proxy**, choisissez votre radio sous *Serial port* et démarrez-le.
3. Installez **MeshCore Bot**, renseignez au moins le nom du bot et votre propre *Admin public key*, et démarrez-le.
4. Ouvrez le tableau de bord dans la barre latérale de HA et suivez l'**assistant de configuration** (la bannière en
   haut, ou *Settings → Setup*) : les canaux où le bot répond (lus depuis votre radio), quels groupes de commandes sont
   actifs, et quelques extras, sur une seule page. Tout s'affine ensuite sur la page *Plugins*.

**Pas à pas, avec explications : [INSTALL.md](../INSTALL.md)** (en anglais ; en néerlandais : [INSTALL.nl.md](../INSTALL.nl.md)).
Toutes les options sont dans l'onglet **Documentation** de chaque add-on.

## Captures d'écran

*Plugins* : une carte par commande et service (ici l'indication du canal public)

![Plugins](../docs/images/plugins.png)

*Jeux* : tous les classements, sans les bots (noms floutés ici)

![Jeux](../docs/images/games.png)

*Radar des canaux* : quels canaux hashtag sont actifs autour du bot

![Radar des canaux](../docs/images/radar.png)

## Partager le mesh avec d'autres bots

Un mesh, c'est du temps d'antenne partagé. Quand plusieurs bots servent la même région, ils ne doivent couvrir ni les
gens ni les uns les autres. Cet add-on est fait pour cela :

- **Reconnaissable.** Le nom du bot finit toujours par `|🤖` (`MeshCore` devient `MeshCore|🤖`), tout le monde voit qu'un message vient d'un bot.
- **Reconnaît les autres bots** à l'emoji robot ou au mot "bot" dans leur nom (`Name|🤖`, `DX1ABC-BOT`, `Echobot` ;
  `Botond` ou `Abbott` restent des personnes). Vous pouvez aussi marquer des noms à la main sur la page *Bots* du tableau de bord.
- **Ne répond jamais à un autre bot.** Les commandes tapées par un autre bot dans un canal sont ignorées, deux bots ne
  peuvent donc pas se répondre sans fin. L'accueil ne salue jamais les bots, et les bots sont exclus des classements et des jeux.
- **Laisse le canal public aux gens.** Vous pouvez faire d'un canal animé un "canal d'indication" (carte *ChannelHint*) :
  les commandes n'y tournent pas. Celui qui tape une commande reçoit un court renvoi vers vos canaux de bot. Le bot
  attend d'abord 15 à 23 secondes et ne dit rien si un autre bot a déjà réagi.
- **Répond au plus toutes les 4 secondes** au total, et découpe les longues réponses avec une pause.
- **Seul le bot le plus proche répond.** Quand plusieurs bots de cet add-on (avec le réseau de bots activé) entendent la
  même commande d'information (`test`, `ping`, `path`, `trace`, `wx`, ...), seul le plus proche de l'expéditeur répond.

Ce qu'il **ne** fait **pas** : quand votre bot et un bot d'un autre type écoutent le même canal de commandes, les deux
répondent. Avant de commencer, demandez donc dans votre région quels canaux sont déjà servis par un bot, et donnez à
votre bot ses propres canaux (par exemple `#bot`, `#test`) ou mettez-vous d'accord avec l'autre propriétaire.

## Réseau de bots

Les bots qui utilisent cet add-on peuvent partager ce que leur radio entend (nœuds entendus, charge du mesh, noms de
canaux) par internet, sans temps d'antenne et à n'importe quelle distance. C'est désactivé par défaut : pour participer,
activez la carte **BotNetwork** sur la page Plugins du tableau de bord et redémarrez l'add-on (désactivez-la pour
quitter). Ce qui est partagé : des nombres (nœuds entendus, messages, commandes), les réglages radio, la version de
l'add-on, les noms des bots et les noms des canaux hashtag - jamais le contenu des messages, les noms des personnes ou
des clés. Présentez-vous si vous voulez avec le formulaire **Join the bot network**
([nouvelle issue](https://github.com/vipje/Meshcore-bot-for-Home-Assistant/issues/new/choose)), pour que d'autres
ajoutent votre bot à leur liste de confiance.

## Comptage des installations

Pour savoir combien d'installations tournent, le bot envoie **une fois par jour un message anonyme** au serveur du
mainteneur (`mqtt.vipje.nl`, le même que pour le réseau de bots) : un nombre aléatoire créé au premier démarrage, la
version de l'add-on, la date, la langue du bot, le type de processeur (par ex. aarch64), la façon dont le bot joint la
radio (série, BLE ou TCP) et quelles cartes sont activées ou non (leurs noms comme dans l'add-on, par ex. P2000), depuis
combien de jours l'installation tourne, et combien d'erreurs et d'avertissements le bot a enregistrés hier (seulement
les deux nombres). Rien d'autre - ni le nom de votre bot, ni des clés, des canaux, l'adresse de votre radio, votre
position ou quoi que ce soit du mesh - et aucun temps d'antenne. Comme pour toute connexion internet, le serveur voit
votre adresse IP. C'est **activé par défaut** ; désactivez la carte **InstallCount** sur la page Plugins du tableau de
bord pour ne rien envoyer du tout.

## Commandes

La liste complète des commandes est dans **[COMMANDS.fr.md](../commands/COMMANDS.fr.md)** (aussi en
[Nederlands](../commands/COMMANDS.md), [English](../commands/COMMANDS.en.md), [Deutsch](../commands/COMMANDS.de.md), [Dansk](../commands/COMMANDS.da.md) et
[Español](../commands/COMMANDS.es.md)). Sur le mesh, vous pouvez aussi taper `help` : le bot envoie le lien vers cette liste, et
`help <commande>` explique une commande.

Les variables utilisables dans la réponse de `test` et dans les réponses à mots-clés (`{sender}`, `{snr}`,
`{hops_label}`, ...) sont dans **[PLACEHOLDERS.en.md](../PLACEHOLDERS.en.md)** (en néerlandais : [PLACEHOLDERS.md](../PLACEHOLDERS.md)).

## Merci

Ce projet s'appuie sur le travail d'autres :

- **[agessaman/meshcore-bot](https://github.com/agessaman/meshcore-bot)** d'Adam Gessaman et d'autres (MIT) : le bot
  lui-même, avec ses commandes, son tableau de bord et tous ses réglages (`config.ini.example`). Cet add-on utilise une
  version fixe (v1.3.0) et l'adapte à la construction avec de petits patchs documentés (`meshcore-bot/local_patches/`).
  Les questions sur le bot lui-même vont là-bas ; celles sur ces add-ons ici.
- **[MeshCore](https://github.com/meshcore-dev/MeshCore)** : le firmware et le protocole du réseau mesh, et les
  bibliothèques Python [meshcore_py](https://github.com/meshcore-dev/meshcore_py) et
  [meshcore-cli](https://github.com/meshcore-dev/meshcore-cli) que le bot utilise pour parler à la radio.
- **[meshcore-ha](https://github.com/meshcore-dev/meshcore-ha)** et **[MeshCore Chat](https://github.com/mwolter805/meshcore-ha-chat)** :
  l'intégration Home Assistant et le panneau de chat avec lesquels ces add-ons fonctionnent.
- **Données ouvertes** pour les commandes en plus : RDW (plaques), NDW (embouteillages et travaux), OVapi (transports en
  commun), KNMI (alertes météo, séismes), Rijkswaterstaat (niveaux d'eau), CBS (prix des carburants), EnergyZero (prix
  de l'électricité), Buienradar (pluie), OpenStreetMap / Overpass (DAE, bornes de recharge), Safecast (radiation),
  Nager.Date (jours fériés), Open Trivia DB (quiz), Storingradar (pannes) et ESPN (sport).
- **Traduction espagnole** par [Watanakas](https://github.com/Watanakas).

Licence : MIT, voir [LICENSE](../LICENSE). Le bot d'origine a sa propre licence MIT.
