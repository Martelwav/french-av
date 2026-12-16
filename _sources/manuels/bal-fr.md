---
title: Manuel de BAL · La Boîte A Live
product: BAL
version: 1.7.0
lead: Hôte de plugins audio pour le spectacle vivant : racks d'effets, snapshots, pilotage MIDI / OSC / timecode, télécommande sur téléphone, lecteur de sons, enregistrement multipiste. Ce manuel couvre l'installation, la prise en main et toutes les fonctions.
---

## Avant de commencer {#demarrer}

### Ce qu'il faut

- **Windows 10 ou 11** (64 bits) ou **macOS**.
- Une carte son (ASIO recommandé sous Windows), ou plusieurs.
- Vos plugins **VST3** (et **AU** sur Mac), si vous en utilisez. Les VST2 ne sont pas pris en charge.

### Installer sous Windows

1. Lancez **Installer BAL 1.7.0.exe**. Aucun droit administrateur n'est nécessaire, et ASIO est inclus.
2. Si Windows affiche « Windows a protégé votre ordinateur », cliquez sur **Informations complémentaires**, puis **Exécuter quand même** (le logiciel n'est pas signé numériquement).

### Installer sur Mac

1. Ouvrez l'archive et glissez **La Boite A Live** dans Applications.
2. Au premier lancement : Réglages Système › Confidentialité et sécurité › **Ouvrir quand même**.
3. Autorisez l'**accès au micro** : macOS le demande pour toutes les entrées audio.

### Langue

BAL est en **français** ou en **anglais** : bouton **EN · English** en bas à droite, ou Réglages › Affichage › Langue. Le changement est immédiat, sans redémarrer ni couper le son.

### Session de démonstration

Une session d'exemple (racks, snapshots, cue list, pads et sons) est fournie : sous Windows dans `Documents\BAL\Exemples\Demo_Concert.bal`, sur Mac dans l'archive.

### Sauvegarde et reprise automatique

BAL redémarre **exactement là où il en était** : racks, réglages des plugins, mutes, snapshot en cours, cue en attente, onglet et rack affichés. C'est vrai même après un plantage ou une coupure de courant, modifications non enregistrées comprises.

- La sauvegarde automatique se fait 3 s après chaque changement et toutes les 30 s. Elle n'écrase jamais votre fichier `.bal` : seule la commande **Enregistrer** le fait.
- Rien ne se relance tout seul au redémarrage : le lecteur, l'horloge et le multipiste restent à l'arrêt.
- Si vous quittez en choisissant « Ne pas enregistrer », BAL rouvre la dernière version enregistrée.
- **Menu › Revenir à la version enregistrée** annule les modifications en cours ; **Menu › Récupérer la sauvegarde automatique…** rouvre la dernière sauvegarde automatique ou la précédente.

### Préparer sans carte son

On peut préparer une session chez soi, sans la carte son du concert. BAL passe en **mode préparation (sans carte son)** : tout reste modifiable et le routage prévu est conservé. À l'arrivée sur place, si des entrées ou des sorties manquent sur la carte branchée, un bandeau les liste avec les racks qui les utilisent.

> **Avant tout usage en spectacle :** BAL est jeune. Faites une répétition technique complète avec votre matériel.

## Prise en main {#prise-en-main}

![La fenêtre principale : liste des racks, chaîne de plugins, snapshots et timeline](assets/manuels/bal-main.jpg)

1. **Réglages › Audio** : choisissez le driver (ASIO, WASAPI, CoreAudio…) et la carte son. Vous pouvez ajouter plusieurs moteurs, un par carte son.
2. Onglet **Racks d'effets** (Ctrl/Cmd+1) : **Ajouter un rack**, choisissez le moteur et le nombre de canaux, puis routez les entrées et les sorties dans l'en-tête du rack.
3. **Ajouter un plugin** (bouton dégradé bleu / violet dans l'en-tête du rack, ou case « + » au bout de la chaîne).
4. Démutez le rack : un nouveau rack est créé **muet**, pour éviter un larsen.
5. **Stockez** vos snapshots à droite, puis rappelez-les avec PRÉC. / SUIV.

La fenêtre principale a trois vues en haut : **Racks d'effets**, **Lecteur audio** et **Multipiste**. En bas, la timeline (automations et cues), les mappings MIDI / OSC, les performances et le journal.

## Racks et plugins {#racks}

### Les racks

Un rack est une chaîne de plugins, en mono, stéréo ou jusqu'à 8 canaux, reliée à n'importe quelles entrées et sorties de la carte. Chaque rack a son gain d'entrée et de sortie, un gros bouton **MUTE** et ses vumètres.

- La liste de gauche montre chaque rack avec sa latence et sa charge processeur.
- **Entrées de** (en-tête du rack) : un rack peut prendre ses entrées sur un autre moteur, c'est-à-dire une autre carte son (voir [Plusieurs cartes son](#cartes)).
- Bouton **Éditeurs** : ouvre toutes les fenêtres de plugins de la chaîne.
- Bouton **Câblage** : vue des fils entrées › chaîne › sorties ; glissez pour brancher.
- **Sorties multiples** : un canal du rack, même mono, peut alimenter plusieurs sorties (menu à cases dans l'en-tête du rack, ou plusieurs fils dans la vue Câblage).

![Vue câblage](assets/manuels/bal-cablage.jpg)

### Presets de racks et de chaînes

Enregistrez un rack entier (clic droit sur le rack › **Enregistrer comme preset**) ou une suite de plugins (clic droit sur un plugin › **Enregistrer comme preset de chaîne**), avec tous leurs réglages, dans un fichier `.balrack`. Pour les rappeler : **Ajouter un rack › Depuis un preset**, **Ajouter un plugin › Presets**, ou glissez un fichier `.balrack` sur le rack. Les presets sont rangés dans `Documents/BAL/Presets`.

### Ajouter un plugin

1. Sélectionnez un rack, puis **Ajouter un plugin**.
2. Choisissez dans la liste : **Banque BAL** (les 10 plugins inclus) ou vos plugins classés par fabricant.
3. Pour voir vos VST3 / AU la première fois : **Menu › Plugins : scanner / gérer › Scanner**. Le scan se fait dans un process séparé : un plugin qui plante au scan est simplement mis de côté.

Le plugin s'ajoute en fin de chaîne. Glissez son titre pour changer l'ordre ; le menu ▾ permet de l'insérer avant un autre, de le remplacer à chaud (sans coupure) ou de le supprimer. La croix le retire, avec confirmation.

### Sur chaque plugin

- **BYP** (bypass), **MUTE**, **SOLO** (isolement).
- **Gain d'entrée**, **gain de sortie** et **dry / wet** (mélange). Double-clic = 0 dB.
- **Éditeur** : ouvre l'interface du plugin. Tirez le bord droit d'un plugin pour **intégrer son éditeur** dans le rack.
- Menu ▾ : mode mono / stéréo, routing, paramètres, sandbox.

![Éditeur intégré dans le rack](assets/manuels/bal-editeur-integre.jpg)

### Mono, stéréo et routing

BAL négocie automatiquement le format avec chaque plugin : un plugin mono dans un rack stéréo devient 2 instances liées (dual mono, réglages synchronisés), un plugin stéréo dans un rack mono reçoit l'entrée dupliquée. Vous pouvez forcer Stéréo ou Dual mono.

Le **routing par plugin** (menu ▾) choisit quels canaux du rack entrent dans le plugin et où repartent ses sorties ; un canal non routé reste sec.

### Traitement parallèle et latence

- Clic droit sur un plugin › **Traitement parallèle** › Branche A, B, C ou D.
- Bouton **Compens.** : compensation de latence (désactivée par défaut) pour les branches parallèles et le dry / wet.

### Sandbox : la sécurité anti-crash

Par défaut, les plugins tournent directement dans BAL (latence et processeur minimum). Pour un plugin tiers peu fiable, activez la **sandbox** : clic droit sur le plugin › Sandbox (ou Réglages › Plugins pour le réglage par défaut).

Un plugin en sandbox tourne dans son propre process. **S'il plante, se bloque ou prend trop de temps, son emplacement laisse passer le son sec instantanément** : l'audio ne s'arrête jamais. Le plugin est relancé et son état restauré automatiquement (environ 0,3 s). Après 5 plantages en une minute, il reste désactivé. La sandbox coûte un peu de processeur et de latence.

## La banque de plugins BAL {#banque}

Dix plugins inclus, sans latence sauf mention.

![Quelques plugins de la banque BAL](assets/manuels/bal-plugins-1.jpg)

| Plugin | Rôle |
|---|---|
| **EQ8** | Égaliseur paramétrique 8 bandes : cloche, plateaux, coupe-haut / bas 12 à 48 dB/oct, notch, passe-bande. Points déplaçables sur la courbe, double-clic pour ajouter une bande, analyseur de spectre. |
| **DynEQ4** | Égaliseur dynamique 4 bandes : seuil, ratio, plage ±24 dB, modes au-dessus / en dessous, analyseur de spectre. |
| **Comp** | Compresseur : genou doux, crête ou RMS, filtre passe-haut de détection, gain automatique, mix parallèle, lien stéréo. |
| **MultiComp** | Compresseur 4 bandes, somme parfaitement plate, solo / bypass par bande. |
| **DeEsser** | Dé-esseur en bande partagée ou large bande, écoute de la détection. |
| **Gate** | Porte de bruit : seuil, plage, hystérésis, maintien, filtres de clé, écoute de la clé. |
| **AntiLarsen** | Détecte les larsens et pose des filtres étroits qui se creusent progressivement ; gel, relâchement optionnel. |
| **DeFeed** | Réducteur de larsens et de résonances large bande, de 100 Hz à 16 kHz : réaction en 12 ms, les notes tenues avec vibrato ne sont pas creusées. Environ 5 ms de latence, ou mode **Notches** sans latence. |
| **Exciter** | Ajoute des harmoniques sur les aigus (latence de 3 échantillons). |
| **BusComp** | Compresseur de bus « glue » à crans, relâchement automatique, vumètre à aiguille. |

> **DeFeed** est un algorithme original de la même famille que les réducteurs de larsen commerciaux, pas une copie : testez-le et réglez-le sur votre système.

## Mode LIVE {#live}

Le **cadenas** dans la barre du haut verrouille l'édition pendant le spectacle : un clic pour verrouiller, **maintenir 1 s** pour déverrouiller (raccourci Ctrl/Cmd+L).

- Tout reste jouable : GO, pads, snapshots, MIDI / OSC, multipiste, MUTE et BYPASS, volumes des racks.
- L'édition est bloquée, et un message s'affiche en cas de tentative. Les fenêtres des plugins passent en lecture seule.
- Si BAL a été quitté verrouillé, il redémarre en LIVE.

## Snapshots {#snapshots}

Un snapshot mémorise l'état des racks et des plugins.

- **Stocker** (Ctrl/Cmd+T), **Mettre à jour**, **Rappeler**, **Renommer**, réordonner.
- Rappel avec ou sans l'**état complet des plugins** (case à cocher).
- Chaque snapshot peut porter une **note** (« Passer en voix lead 2 »), affichée en gros au rappel.
- Navigation **PRÉC. / SUIV.** (← / →, Page↑ / Page↓). Clic droit sur ces boutons pour les assigner à un pédalier MIDI.
- Un **Program Change** MIDI n rappelle le snapshot n ; aussi par OSC et par cues timecode.

## Pilotage MIDI et OSC {#midi-osc}

### Learn

Clic droit sur n'importe quel bouton ou potard (bypass, mute, solo, gains, mix, paramètre de plugin, snapshots, transport) › **MIDI / OSC Learn**, puis bougez un contrôleur (CC, note en bascule, pitch bend) ou envoyez un message OSC. Échap annule un learn en cours.

« Learn : dernier réglage touché » (fenêtre Paramètres d'un plugin) : touchez un réglage dans l'interface du plugin, BAL le retrouve.

BAL renvoie l'état (voyants, faders motorisés) vers une sortie MIDI et / ou un hôte OSC.

### Adresses OSC (port 9000)

Les numéros commencent à 1.

```
/bal/snapshot/recall <n | "nom">   /bal/snapshot/next   /bal/snapshot/prev
/bal/rack/<r>/mute <0|1>   /bal/rack/<r>/ingain <dB>   /bal/rack/<r>/outgain <dB>
/bal/rack/<r>/slot/<s>/bypass|mute|solo <0|1>   /bal/rack/<r>/slot/<s>/mix <0..1>
/bal/rack/<r>/slot/<s>/ingain|outgain <dB>   /bal/rack/<r>/slot/<s>/param/<p> <0..1>
/bal/cue/go   /bal/cue/stop   /bal/cue/<n>/go   /bal/pad/<n>
/bal/transport/play   /bal/transport/stop   /bal/transport/locate "hh:mm:ss:ff"
```

## Timecode, automations et cues {#timecode}

### Sources de timecode

Cliquez sur l'afficheur de timecode pour choisir :

- **LTC**, décodé sur n'importe quelle entrée audio (24, 25, 29,97 ou 30 i/s, détecté automatiquement) ;
- **MTC** (MIDI) ;
- l'**horloge interne** (barre d'espace = lecture / stop, hors onglet Lecteur).

En cas de perte du signal, BAL continue en roue libre pendant une durée réglable, puis fige la position : aucun cue n'est redéclenché. Un décalage de début de spectacle est réglable.

### Automations

N'importe quel réglage de n'importe quel plugin, ainsi que les gains et les bypass, peut être automatisé. Bouton **+ Automation** de la timeline (Rack › Plugin › Paramètre), ou **+ Dernier touché** pour le dernier réglage manipulé. Ensuite :

- **à la souris** dans la timeline : clic = point, glisser = déplacer, double-clic = supprimer ; la valeur s'affiche sous la souris ;
- **en enregistrant** (REC automation) les mouvements faits dans BAL, dans les interfaces des plugins, en MIDI ou en OSC, pendant que le timecode défile.

L'opérateur garde toujours la main sur une commande qu'il touche. Outil Sélection (ou Maj + glisser), grille magnétique, Copier / Couper / Coller / Effacer (Ctrl/Cmd + C / X / V, Suppr, Ctrl/Cmd+D pour dupliquer).

### Cues

**+ Cue** pose le snapshot sélectionné à la position courante : il sera rappelé quand le timecode passera ce point (en avançant uniquement).

## Lecteur audio : cue list et pads {#lecteur}

![Le lecteur audio : cue list, inspecteur et 16 pads](assets/manuels/bal-player.jpg)

Onglet **Lecteur audio** (Ctrl/Cmd+2). **Ajouter des sons**, ou glissez vos fichiers (WAV, AIFF, FLAC, MP3, OGG) dans la liste.

### Cue list

- **GO** (barre d'espace) lance le cue en attente, puis passe au suivant. **STOP TOUT** (Échap) arrête tout avec un fondu d'1 s.
- Chaque cue a sa **sortie** (paire stéréo ou sortie mono, sur le moteur de votre choix), son volume, ses fondus d'entrée et de sortie, sa boucle et son enchaînement : **auto-continue** (part avec le suivant) ou **auto-follow** (le suivant part à la fin).
- Un cue peut aussi rappeler un snapshot au GO, et a sa couleur.
- Chaque cue peut porter une **note** (« Attendre le top régie »), affichée en gros quand il est en attente et au GO. La ligne « Ensuite » rappelle le cue suivant.
- Départ instantané : le début de chaque son est gardé en mémoire.

### Inspecteur

Un clic sur un cue l'ouvre dans l'inspecteur ; double-clic ou Entrée le met en attente (standby).

- La **forme d'onde** montre les repères **E** (entrée) et **S** (sortie) : glissez-les pour ne jouer qu'une partie du son. Double-clic ou « Tout le fichier » pour revenir au fichier entier.
- **EQ · Comp** : égaliseur 3 bandes, passe-haut et compresseur par cue.
- **Assigner** : déclencher le cue par une touche du clavier, le MIDI ou l'OSC.

### 16 pads

Clic pour jouer ; clic droit › **Réglages du pad**. Trois modes : **bascule** (appui = lecture / stop), **one-shot** ou **relance**. Chaque pad a son learn MIDI / OSC, pratique avec les pads d'un contrôleur.

**Fenêtre séparée** ouvre le lecteur dans sa propre fenêtre (sur un 2e écran) ; fermez-la pour le rattacher.

### Cue list en tableur

Le bouton **CSV** du lecteur exporte et importe la cue list au format tableur (Excel, LibreOffice, Google Sheets) :

- **Exporter la cue list (CSV)** ;
- **Importer : remplacer la cue list**, ou **Importer : ajouter à la fin** ;
- **Créer un modèle vide à remplir**, pour préparer la cue list dans un tableur et l'importer ensuite.

Le fichier doit avoir au moins une colonne Nom ou Fichier.

## Télécommande sur téléphone ou tablette {#telecommande}

Un téléphone ou une tablette sur le même Wi-Fi pilote BAL depuis son navigateur, sans application à installer.

1. **Menu › Télécommande (téléphone / tablette)…**, puis **Activer la télécommande (téléphone / tablette)**.
2. Sur le téléphone, ouvrez l'adresse affichée (par défaut sur le port 8080), ou scannez le **QR code** avec l'appareil photo.
3. Astuce : « Ajouter à l'écran d'accueil » en fait une vraie appli plein écran.

Quatre pages : **Lecteur** (GO, STOP, cue list), **Pads**, **Snapshots** et **Racks** (MUTE). Les notes des cues et des snapshots s'affichent en gros. La fenêtre de BAL indique les appareils connectés.

> **Sécurité :** la télécommande n'est accessible que sur le réseau local. Sur un réseau partagé (public, festival), mettez un **code PIN**. Rouvrir le son d'un rack depuis la télécommande demande une confirmation.

## Multipiste : balance virtuelle {#multipiste}

![L'onglet Multipiste (BAL 1.5)](assets/manuels/bal-multipiste.jpg)

Onglet **Multipiste** (Ctrl/Cmd+3) : enregistrez le groupe pendant la balance ou le concert, puis renvoyez les pistes vers la console pour faire la balance sans les musiciens.

1. Choisissez le **moteur** (la carte son du groupe), le **nombre de pistes** (1 à 64) et le **format** (WAV 24 bits ou 32 bits flottant).
2. Pour chaque piste : son **nom** (Grosse caisse, Basse DI, Voix lead…), l'**entrée** de la carte son enregistrée, et la **sortie** utilisée en lecture. Le nom est inscrit dans chaque fichier WAV : il réapparaît dans Reaper, Pro Tools, Audition…
3. **Armez** les pistes (bouton REC de chaque piste), nommez la prise si vous voulez, puis **REC**. Chaque prise est un dossier daté dans `Documents/BAL/Multipistes` (bouton « Dossier » pour changer).
4. **Balance virtuelle** : choisissez la prise dans « Prise à relire », puis **LECTURE** : chaque piste repart sur sa sortie de carte son, vers la console. Mute / Solo par piste.
5. **Timeline de la prise** : forme d'onde, clic pour se déplacer, glisser dans la moitié basse pour choisir une portion puis **BOUCLE**. **Marqueurs** : bouton ou touche M, double-clic pour renommer, clic droit pour supprimer, Alt+flèches pour aller au précédent / suivant. Marqueurs et boucle sont gardés avec la prise.

Raccourcis : Ctrl/Cmd+Alt+R enregistrer / arrêter, Ctrl/Cmd+Alt+P ou Espace (dans l'onglet) lecture / stop.

## Plusieurs cartes son {#cartes}

Chaque **moteur** ouvre sa propre carte son et son propre driver (ASIO, WASAPI, DirectSound sous Windows ; CoreAudio sur Mac). Chaque rack est rattaché à un moteur.

Deux cartes son n'ont jamais exactement la même horloge. BAL relie les moteurs par un **pont d'horloge** qui corrige l'écart en continu, sans clic ni décrochage, même entre 44,1 et 48 kHz. Un rack peut ainsi prendre ses entrées sur une carte et sortir sur une autre (en-tête du rack › **Entrées de**).

Si un moteur a son entrée et sa sortie sur deux périphériques différents, le bandeau d'alerte propose **Synchroniser** : BAL le sépare en deux moteurs reliés par ce pont.

> **ASIO :** la plupart des drivers ASIO n'autorisent qu'un seul périphérique ouvert à la fois.

## Performances et surveillance {#perf}

![Résumé des performances en bas de la fenêtre](assets/manuels/bal-perf.jpg)

- **Pour chaque chaîne** : latence de la chaîne, latence totale entrée › sortie et charge processeur, dans la liste des racks, l'en-tête du rack et l'onglet **Performances**.
- **Pour chaque plugin** : latence et charge processeur sur sa tranche.
- **Par moteur et au total**, avec un résumé permanent en bas de la fenêtre.

### Alertes des moteurs audio

- Bandeau **rouge** clignotant : une carte son est déconnectée ou ne répond plus. BAL tente de la rouvrir toutes les 2 s.
- Bandeau **orange** : moteur instable (décrochages dans les 10 dernières secondes, ou processeur au-delà de 90 %).
- Le bouton **Réglages audio** du bandeau ouvre directement le choix de la carte son.

## Affichage et raccourcis {#affichage}

Réglages › Affichage : taille de l'interface, taille du texte, langue (français / anglais), et mode **Daylight** (clair) pour la lumière du jour.

![Mode Daylight](assets/manuels/bal-daylight.jpg)

Tous les raccourcis sont modifiables dans Réglages › Raccourcis. Par défaut :

| Raccourci | Action |
|---|---|
| Ctrl/Cmd+S · Ctrl/Cmd+O | Enregistrer · ouvrir |
| Ctrl/Cmd+T | Stocker un snapshot |
| Ctrl/Cmd+L | Mode LIVE (verrouiller) |
| → / Page↓ · ← / Page↑ | Snapshot suivant · précédent |
| Ctrl/Cmd+1 · 2 · 3 | Racks d'effets · Lecteur audio · Multipiste |
| Ctrl/Cmd+M | Mute du rack affiché |
| Ctrl/Cmd+E | Ouvrir tous les éditeurs |
| Ctrl/Cmd+W | Vue câblage |
| Ctrl/Cmd+Maj+R | Ajouter un rack |
| Ctrl/Cmd+Maj+L | Mode clair / sombre |
| Espace (Lecteur) | GO |
| Échap (Lecteur) | Stop tout (fondu 1 s) |
| Espace (ailleurs) | Lecture / stop de l'horloge interne |
| Échap (ailleurs) | Annuler un learn |

## Limites connues {#limites}

- Pas de **VST2** (Steinberg ne distribue plus son kit) ; VST3, AU (Mac) et LV2 sont pris en charge.
- Pas de compensation de latence **entre** racks : chaque rack est une chaîne indépendante.
- Plugins en sandbox : leur fenêtre d'édition appartient au process sandbox.
- Les versions Windows et Mac n'ont pas encore été éprouvées en conditions de scène : faites une répétition technique complète avant tout usage en live.
