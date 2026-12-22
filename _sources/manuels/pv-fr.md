---
title: Manuel de Point Vidéo
product: Point Vidéo
version: 3.2.1
updated: Mis à jour le 22 décembre 2026
lead: Lecture vidéo de régie pour conférences, concerts et événements, sous Windows et Mac. Ce manuel couvre l'installation, la préparation d'un show, le direct et tous les réglages.
---

## Avant de commencer {#demarrer}

### Ce qu'il faut

- **Windows 10 ou 11** (64 bits), ou un **Mac** Apple Silicon (M1 à M5) ou Intel, sous macOS 12 ou plus récent.
- Un écran de régie, et un ou plusieurs écrans de sortie (vidéoprojecteur, écran LED, téléviseur…).
- Pour la sortie réseau NDI : **NDI Tools** (gratuit, ndi.video).

### Installer sous Windows

1. Lancez **Installer Point Video 3.2.1.exe** (dans le zip Windows).
2. Si Windows affiche « Windows a protégé votre ordinateur », cliquez sur **Informations complémentaires**, puis **Exécuter quand même**. Ce message vient du fait que le logiciel n'est pas signé numériquement.
3. L'installateur demande sa langue (français ou anglais). L'installation ne demande pas de droits administrateur ; elle crée un raccourci sur le Bureau et dans le menu Démarrer, et associe les fichiers de show `.pvshow`.

Pour désinstaller : Paramètres Windows › Applications, ou « Désinstaller Point Vidéo » dans le menu Démarrer.

### Installer sur Mac

1. Choisissez la bonne version : menu Pomme › À propos de ce Mac. Ligne « Puce » = **Apple Silicon** ; « Processeur Intel » = **Intel**.
2. Décompressez le zip, puis glissez **Point Vidéo** dans le dossier Applications (sur le disque, l'appli s'appelle « Point Video.app » ; mettez une ancienne « Point Vidéo » à la corbeille, les réglages sont conservés).
3. Au premier lancement, macOS bloque le logiciel une fois (il n'est pas signé par Apple). Ouvrez Réglages Système › Confidentialité et sécurité, puis **Ouvrir quand même** en bas de la page. Sur les anciens macOS : clic droit sur l'app › Ouvrir.
4. Acceptez les demandes d'autorisation :
   - **Enregistrement de l'écran**, pour afficher la vidéo des sorties dans la fenêtre principale (retour Master). Relancez Point Vidéo après l'avoir acceptée.
   - **Réseau local**, pour le mélangeur (ATEM ou GoStream), l'OSC, le HTTP et le PC de secours.

> **Sur Mac :** la touche ⌘ remplace Ctrl dans tous les raccourcis. La résolution des écrans se règle dans Réglages Système › Écrans, et le nombre de canaux d'une carte son multicanal dans Configuration audio et MIDI.

### Mettre à jour

Paramètres › **Mise à jour** › **Rechercher une mise à jour** interroge le site French AV. Si une version plus récente existe, Point Vidéo affiche ses nouveautés et propose **Télécharger la mise à jour** (le fichier est contrôlé), puis l'installation :

- **Windows** : Point Vidéo se ferme et l'installateur de la nouvelle version s'ouvre ; suivez ses étapes.
- **Mac** : Point Vidéo se ferme, remplace l'appli au même endroit et se rouvre. Si l'appli est dans un dossier protégé, la nouvelle version s'affiche dans le Finder : glissez-la dans Applications.

Les réglages et les shows sont conservés. La mise à jour est refusée en mode live et pendant une lecture ; un show non enregistré est proposé à l'enregistrement avant. Par défaut, Point Vidéo vérifie aussi discrètement au démarrage (option à décocher, sans effet hors ligne). Sur Mac, le menu Point Vidéo contient aussi « Rechercher une mise à jour… ».

### Langue

À l'ouverture, Point Vidéo demande la langue : **English** ou **Français**. Cochez « Ne plus demander » pour garder ce choix. Vous pouvez aussi changer de langue dans Paramètres › Apparence : Point Vidéo redémarre et reprend le show en cours tel quel.

### Mode simple ou avancé

En haut à gauche, le sélecteur **Simple / Avancé** :

- **Simple** garde l'essentiel : une seule sortie, la liste ou les pads, le fondu, la boucle, l'action de fin et le volume.
- **Avancé** ouvre tout le reste : plusieurs sorties, retour Master, audio avancé, cadrage, mélangeur ATEM ou GoStream, retour plateau, télécommandes, PC de secours.

Passer en simple ne supprime rien : tout revient en repassant en avancé.

## L'essentiel en 2 minutes {#essentiel}

![Fenêtre principale de Point Vidéo (illustration)](assets/manuels/pv-main-fr.jpg)

1. **Glissez** des vidéos, images ou sons dans la liste.
2. Le cue sélectionné est le **suivant** : il est préchargé et repéré par un voyant vert.
3. **GO** (barre d'espace) le lance. Le cue à l'antenne a un voyant rouge ; la sélection passe au cue d'après.
4. **Échap** fait un fondu au noir, **Maj+Échap** une coupe au noir.

Le grand compteur affiche le **temps restant** du cue à l'antenne, boucles comprises : il passe à l'orange sous 10 s et au rouge sous 5 s.

### Raccourcis clavier

| Touche | Action |
|---|---|
| Espace | GO |
| Échap · Maj+Échap | Fondu au noir · coupe au noir |
| P | Pause et reprise |
| ↑ ↓ | Cue précédent ou suivant |
| 1 … 0 | Pads 1 à 10 (vue Pads) |
| M | Retour Master |
| Ctrl+L | Mode live (cadenas) |
| Ctrl+Z · Ctrl+Y | Annuler · rétablir |
| Ctrl+S · Ctrl+O · Ctrl+N | Enregistrer · ouvrir · nouveau show |

## Préparer le show {#preparer}

### Liste ou pads

En haut, **Liste / Pads**. La vue Pads affiche les cues en grosses touches : un clic lance le pad tout de suite, et les touches 1 à 0 lancent les pads 1 à 10. Le crayon d'un pad le sélectionne pour le régler.

![Vue pads (illustration)](assets/manuels/pv-pads-fr.jpg)

### Comptes à rebours et séparateurs

Le menu **Ajouter des médias ▾** ajoute aussi :

- un **compte à rebours** : une durée, ou jusqu'à une heure précise, avec un texte au-dessus, posé sur l'image de fond ;
- un **séparateur de partie**, pour découper un long show.

### Couleurs et notes de régie

Chaque cue peut avoir une **couleur** et une **note de régie**. La note du cue suivant s'affiche en orange au-dessus du bouton GO : pratique pour « Attendre le signal du régisseur ».

### Image de fond

L'image de fond s'affiche quand rien ne joue (logo, visuel d'attente). Bouton **Fond** en haut (la première fois, il demande l'image), ou menu **Show ▾ › Image de fond…**. Avec plusieurs sorties, chaque sortie a la sienne, dans Paramètres › Sorties. L'image est enregistrée avec le show.

### Vérifier le show

Menu **Show ▾ › Vérifier le show** : fichiers introuvables, formats lourds, mélangeur non connecté, image de fond manquante, durée totale… **À faire avant chaque show.**

### Annuler, enregistrer, récupérer

- **Annuler / rétablir** : Ctrl+Z et Ctrl+Y (ou menu Show), jusqu'à 100 modifications. Désactivé en mode live.
- **Sauvegarde automatique** 3 secondes après chaque modification et toutes les minutes. Si le PC ou le logiciel plante, Point Vidéo propose de récupérer le show au redémarrage.
- L'enregistrement est sûr : le fichier n'est jamais à moitié écrit, et la version précédente est gardée à côté (`.pvshow.bak`).

> **Déplacer un show sur un autre ordinateur :** copiez le fichier `.pvshow` **et** les médias.

## Réglages d'un cue {#cue}

Sélectionnez un cue : ses réglages s'affichent à côté de l'aperçu.

- **Fondu d'entrée** (image et son). 0 = coupe sèche.
- **Boucle** : aucune, infinie, ou un nombre de lectures (3 = joué 3 fois).
- **À la fin** : figer la dernière image, fondu au noir, ou enchaîner le cue suivant.
- **Points de début et de fin**, pour ne jouer qu'une partie du média.
- **Cadrage** : rognage en % et ajustement à l'écran (adapter, remplir, étirer). En mode avancé, **Cadrer à la souris** sous l'aperçu : déplacez le cadre et tirez ses poignées directement dans l'image.
- **Touche de lancement** : cliquez dans la case puis appuyez sur une lettre (sauf P et M), une touche F1 à F12 ou Maj + chiffre. La lettre est celle écrite sur votre clavier (AZERTY ou autre). Cette touche lance le cue directement, même en mode live. Retour arrière pour l'effacer.
- **Commandes du mélangeur** (ATEM ou GoStream) au lancement et à la fin du cue (voir [Mélangeur vidéo](#atem)).

### Son du cue

- **Volume** de 0 à 200 % (modifiable en direct), **fondu audio d'entrée** et **fondu audio de sortie**.
- **Audio avancé…** :
  - égaliseur paramétrique **4 bandes** (grave et aigu en plateau, deux bandes en cloche) avec sa courbe : déplacez les points à la souris (fréquence à l'horizontale, gain à la verticale, molette pour la largeur Q) ;
  - **compresseur** : seuil réglable, ratio 8:1, vumètre de réduction de gain.
- Les réglages s'appliquent en direct pendant la lecture.

### ProRes et formats pro

ProRes, DNxHD/HR, HEVC, MXF… sont **lus directement**, transparence (alpha) comprise. Un badge orange signale une lecture directe, plus gourmande : un clic dessus propose une **copie H.264** plus légère, et le cue reste jouable pendant la conversion.

## En direct {#direct}

### Mode live (cadenas)

Le **cadenas** (Ctrl+L) verrouille toute l'édition. Il reste : lancer, pause, noir, sélection, volume et retour Master. La mire et le bouton Fond sont masqués. Un liseré rouge en haut rappelle que le mode live est actif, et le déverrouillage demande une confirmation.

### Le bas de l'écran

- Programme en cours, temps restant, transport.
- Charge du processeur : vert, orange au-delà de 60 %, rouge au-delà de 85 %.
- Vumètres gauche et droite, voyants du mélangeur (ATEM ou GoStream) et du PC de secours.
- En mode édition, **la barre de progression est cliquable** : un clic ou un glisser avance ou recule dans le cue à l'antenne (désactivé en mode live).

### Protections automatiques

- Une seule fenêtre Point Vidéo à la fois : le relancer ramène la fenêtre déjà ouverte.
- Si une sortie plante, elle se relance seule et reprend la vidéo là où elle en était. Si la fenêtre de régie plante, elle se recharge sans couper les sorties et retrouve le show, le volume et le mode live.
- Un fichier lâché par erreur sur une sortie ne remplace pas l'image. Le clavier revient toujours à la régie : Espace = GO marche même après un clic sur une sortie.
- Un même cue lancé deux fois en moins de 0,3 s (double appui, contrôleur qui rebondit) n'est lancé qu'une fois.
- **Carte son débranchée** : alerte, le son passe par la carte par défaut, puis revient seul au rebranchement.
- **Écran déconnecté** : alerte rouge en haut à droite avec les sorties concernées. Elles sont replacées sur un autre écran ou en fenêtre, puis reviennent seules à la reconnexion (alerte verte).

## Sorties et image {#sorties}

![Quatre sorties (illustration)](assets/manuels/pv-outs-fr.jpg)

Dans **Paramètres › Diffusion** :

- **Miroir** : toutes les sorties montrent la même chose.
- **Éclaté** : chaque cue choisit sa ou ses sorties ; plusieurs médias peuvent jouer en même temps sur des écrans différents.

Jusqu'à **4 sorties**. Pour chacune, dans Paramètres › Sorties : l'écran, l'image de fond, et en mode avancé :

- **Trapèze** : pour un vidéoprojecteur posé de biais. La mire s'affiche sur la sortie ; faites glisser les 4 coins (ou réglage fin aux flèches) jusqu'aux coins de l'écran.
- **NDI** : la sortie est aussi diffusée sur le réseau (sans le son, à 30 images/s) sous le nom « Point Vidéo - nom de la sortie ». NDI Tools doit être installé.
- **Retour Master** (touche M) : la vidéo de chaque sortie dans la fenêtre principale.

Paramètres › Avancé : résolution et fréquence des écrans de sortie (retour automatique sans confirmation), images par seconde du retour Master.

## Mapping vidéo (bêta) {#mapping}

Paramètres › Diffusion › **Mapping (bêta)**, en mode avancé, puis **Ouvrir les réglages du mapping** (ou le bouton Mapping en haut). Une composition est répartie sur **jusqu'à 4 projecteurs** ; la vidéo n'est décodée qu'une fois et une seule fenêtre couvre tous les projecteurs, qui restent parfaitement synchronisés.

- **Assistant** : nombre de projecteurs, disposition (en ligne, en colonne, 2 × 2, indépendants), résolution et recouvrement → la composition, les zones, les fondus et les écrans sont calculés.
- Pour chaque projecteur : écran, zone de la composition, rotation et miroirs, **fondus de recouvrement** (courbe, gamma, niveau du noir).
- **Déformation** par grille (de 2 × 2 = trapèze jusqu'à 9 × 9 pour une surface bombée), **masques**, mire et repères. Tout s'applique en direct et reste enregistré sur l'ordinateur (le mapping dépend de la salle, pas du show).
- Les projecteurs doivent avoir la même fréquence et la même échelle d'affichage (100 %) ; sur Mac, « Les écrans disposent d'espaces distincts » doit être désactivé. Point Vidéo le vérifie en haut des réglages du mapping et propose de corriger.
- L'écran de la régie n'est jamais utilisé comme projecteur. **Ctrl+Maj+F12** (Cmd+Maj+F12) masque ou réaffiche toutes les sorties.

## Son {#son}

Paramètres › Son : la carte son de sortie. En mode avancé, **stéréo ou mono**, et **sur quelles sorties de la carte** (ex. sorties 3 et 4, ou sortie 5 en mono), pour les cartes à nombreuses sorties.

**Muet master** : cliquez sur la valeur du volume, en haut de la régie, pour couper le son de toutes les sorties sans perdre le réglage du volume (« MUET » s'affiche en rouge) ; recliquez ou touchez le volume pour le rétablir. Aussi depuis Companion, le N4 Pro, le HTTP (`/mute/toggle`) ou l'OSC (`/pv/mute`).

> **Windows :** si la carte n'annonce que 2 canaux, réglez son format sur 4, 6 ou 8 canaux dans les paramètres son de Windows.

## Retour plateau {#plateau}

![Retour plateau (illustration)](assets/manuels/pv-stage-fr.jpg)

Paramètres › Retour plateau (mode avancé) : une fenêtre pour un écran retour ou une TV au pupitre, avec le **temps restant en très gros**, l'heure et le nom du cue. Elle s'ouvre sur l'écran choisi (jamais celui d'une sortie vidéo ; sans écran dédié, elle s'ouvre en fenêtre sur l'écran de régie).

Le panneau « Retour plateau » de la fenêtre principale envoie un **message aux intervenants** (« Plus que 5 minutes »), qui peut clignoter.

## Pilotage à distance {#pilotage}

### Clavier et Stream Deck

Paramètres › Télécommande : des **raccourcis globaux**, qui marchent même quand Point Vidéo n'est pas au premier plan, pour Cue précédent, Cue suivant, Lecture, Pause, Stop.

Sur un **Stream Deck** : action « Raccourci clavier » avec une touche F13 à F24, puis la même touche dans Point Vidéo. Des icônes prêtes sont fournies dans le dossier « Icones Stream Deck (FR) » (et EN).

### Téléphone ou tablette

Un téléphone ou une tablette sur le même Wi-Fi pilote Point Vidéo depuis son navigateur, sans application à installer. Bouton **TÉLÉCOMMANDE** en bas de la fenêtre, puis **Activer la télécommande (téléphone / tablette)**, et scanner le **QR code** avec l'appareil photo (port 8080 par défaut). « Ajouter à l'écran d'accueil » en fait une vraie appli plein écran.

Trois pages : **Lecteur** (GO, pause, noir, coupe, cue à l'antenne avec temps restant et barre pour aller à un endroit du cue, cue suivant, notes en gros), **Cues** (liste ou pads : toucher un cue le prépare pour le prochain GO, ▶ le lance tout de suite) et **Réglages** (volume, mode live, mire, fond).

> **Sécurité :** accessible uniquement depuis le réseau local. Sur un réseau partagé, mettre un **code PIN**. En mode live, la télécommande respecte le verrou.

### HTTP (Bitfocus Companion)

Activez l'option HTTP, puis appelez (requête GET) :

```
/go   /pause   /stop   /next   /prev   /cut   /cue/3
/select/3   /seek/10   /seek/-10   /seek/pct/50   /volume/80   /volume/up
/live/toggle   /test/toggle   /bg/toggle   /mute/toggle   /state
/pvseek/0.5   /pvseek/-0.04   /pvseek/pct/50   /pvstart   /pvend
/in   /out   /inout/clear   /cuevol/80   /blackfade/1.5   /section/next   /section/prev
```

`/pvseek` déplace la position dans la timeline du **cue sélectionné** (l'aperçu de la régie), `/in` et `/out` y posent le début et la fin (comme « Début ici » et « Fin ici »), `/cuevol` règle le volume du cue sélectionné (0 à 200 %), `/blackfade` la durée du fondu au noir, `/section` saute à la partie suivante ou précédente de la liste.

Sur un Stream Deck : action « Site web » avec l'option « Requête GET en arrière-plan ». Avancer dans un cue, régler le début, la fin, le volume du cue ou le fondu au noir est refusé en mode live ; le muet reste possible.

### Module Companion et Mirabox N4 Pro

Le dossier « Companion » du zip contient le module **Point Vidéo** pour Companion 3.4 ou plus récent (Modules › Importer un module), à relier à l'adresse IP du PC Point Vidéo, port 7333. Il affiche le cue à l'antenne, le cue suivant et le temps restant. Quitter le logiciel Mirabox et activer « Mirabox Stream Dock » dans Companion › Surfaces. Préréglages pour les molettes de la barre tactile du **Mirabox N4 Pro** (tourner / appuyer) :

| Molette | Tourner | Appuyer |
|---|---|---|
| Cues | cue précédent / suivant | GO |
| Parties | partie précédente / suivante de la liste | GO |
| Défilement | ±2 s ou ±10 s dans le cue à l'antenne | pause |
| Image par image | ±0,04 s dans le cue à l'antenne | pause |
| Aller à | choisir un endroit du cue (repère blanc) | y aller |
| Timeline du cue | ±0,5 s dans le cue sélectionné | Début ici |
| Timeline fine | ±1 image dans le cue sélectionné | Fin ici |
| Volume master | ±2 % | muet (ou 100 %) |
| Volume du cue | ±2 % sur le cue sélectionné | 100 % |
| Fondu au noir | durée ±0,1 s | Noir |

Sur les touches de la timeline, une barre montre le début (vert), la fin (rouge) et la position (blanc). Les 10 touches reçoivent GO, pause, noir, muet, les cues avec leur nom (rouge à l'antenne, vert = prochain GO) et les touches Début ici, Fin ici, Effacer, aller au début ou à la fin réglés. Module **1.1.0** à réimporter avec la 3.2.1.

### OSC

Pour une console lumière, QLab, TouchOSC…, sur le port UDP choisi (8000 par défaut) :

```
/pv/go   /pv/pause   /pv/stop   /pv/next   /pv/prev   /pv/cut   /pv/cue 3
/pv/mute   /pv/pvseek 0.5   /pv/in   /pv/out   /pv/cuevol 80   /pv/blackfade 1.5   /pv/section 1
```

### MIDI

Choisissez l'appareil, puis **apprenez** une touche ou un bouton pour chaque action. Option : un Program Change lance le cue correspondant.

## Mélangeur vidéo (ATEM, GoStream) {#atem}

Point Vidéo pilote un mélangeur **Blackmagic ATEM** ou **OSEE GoStream** (Duet, Duet 8 ISO, Deck).

1. Paramètres › Mélangeur vidéo : cochez **Piloter un mélangeur vidéo**, choisissez le type, puis l'**adresse IP** (et le **bus M/E** pour un ATEM). Le GoStream est joint sur le port 19010, comme avec Companion ; Companion et Point Vidéo peuvent être connectés en même temps (à vérifier sur votre mélangeur avant le show).
2. Dans chaque cue, **Commandes du mélangeur…** : au lancement et/ou à la fin, choisissez l'entrée, la transition (coupe, transition auto, preview seulement), l'audio (activer l'audio de l'entrée, ou AFV) et un délai.

La commande de fin est envoyée quand le cue se termine, ou quand on fait Noir pendant qu'il joue. Sur un GoStream, les entrées proposées sont les entrées 1 à 4, les lecteurs média, les couleurs, la mire et le noir ; la transition auto utilise le type et la durée réglés sur le mélangeur. Le voyant en bas de la fenêtre est vert quand le mélangeur est connecté.

## PC de secours {#secours}

Deux ordinateurs jouent le même show en même temps : si le principal tombe, le secours continue.

1. Copiez le même show (fichier `.pvshow` et médias) sur les deux ordinateurs.
2. Sur l'un choisissez **PC principal**, sur l'autre **PC de secours**, et indiquez l'adresse IP de l'autre ordinateur.
3. Autorisez le port **UDP 7400** dans le pare-feu.

Le secours joue la même chose en même temps et se recale tout seul. Voyant en bas : **vert** = relié, **orange** = shows différents, **rouge** = liaison perdue. **Prendre la main** rend le secours autonome.

## Performances et dépannage {#perf}

La vidéo à l'antenne est toujours prioritaire sur la fenêtre de régie, l'aperçu et les conversions.

| Usage | Charge |
|---|---|
| H.264 / VP9 | très faible (carte graphique) |
| ProRes 1080p en direct | ½ à 1 cœur par flux |
| ProRes 4K en direct | 2 à 4 cœurs : préférez la copie H.264 |
| Égaliseur, compresseur | négligeable |
| Retour Master | faible |
| Miroir sur N sorties | chaque sortie décode : charge × N |

- Pendant qu'une vidéo joue, le cue suivant n'est pas préchargé (ouvrir un décodeur pourrait faire saccader l'image à l'antenne) : il se précharge dès que la sortie est libre. Sinon, il démarre environ 0,2 s après le GO. Une option dans Paramètres › Avancé permet de précharger quand même.
- L'aperçu montre une image fixe avec une barre pour se déplacer ; **Lire l'aperçu** charge la vraie vidéo à la demande. L'aperçu est toujours muet : seul le cue à l'antenne s'entend.

### Avant un premier show

Faites une répétition sur l'ordinateur de régie, avec le vrai vidéoprojecteur et tout le matériel utilisé (mélangeur ATEM ou GoStream, Stream Deck, N4 Pro, MIDI, NDI, PC de secours). Lancez **Vérifier le show**, puis passez en **mode live**.
