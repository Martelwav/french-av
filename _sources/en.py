"""Génère la version anglaise (site/en/*.html) à partir des pages françaises."""
import re
from pathlib import Path

SITE = Path("/home/claude/site")
EN = SITE / "en"
EN.mkdir(exist_ok=True)

T = {
# --- titres, méta
"FAV · French AV · Point Vidéo & BAL, logiciels de régie gratuits": "FAV · French AV · Point Vidéo & BAL, free show-control software",
"Site vitrine sombre de deux logiciels de régie gratuits et open source, Point Vidéo (lecture vidéo) et BAL (hôte de plugins audio). Aperçus animés de leur interface, listes de fonctions et boutons de téléchargement Windows et Mac. Ressemble à une page produit de logiciel.":
 "Dark showcase site for two free, open-source show-control programs, Point Vidéo (video playback) and BAL (audio plugin host). Animated previews of their interface, feature lists and Windows and Mac download buttons. Looks like a software product page.",
"Point Vidéo (lecture vidéo de régie) et BAL – La Boîte A Live (hôte de plugins audio pour le live). Gratuits, pour Windows et Mac.":
 "Point Vidéo (show video playback) and BAL – La Boîte A Live (audio plugin host for live shows). Free, for Windows and Mac.",
"Point Vidéo · lecture vidéo de régie · French AV": "Point Vidéo · show video playback · French AV",
"Point Vidéo : liste de cues, GO instantané, fondus, jusqu'à 4 sorties, retour plateau, ATEM, Stream Deck, PC de secours. Gratuit, Windows et Mac.":
 "Point Vidéo: cue list, instant GO, fades, up to 4 outputs, stage display, ATEM, Stream Deck, backup computer. Free, Windows and Mac.",
"BAL · La Boîte A Live · hôte de plugins pour le live · French AV": "BAL · La Boîte A Live · plugin host for live shows · French AV",
"BAL : racks de plugins VST3/AU en sandbox, snapshots, MIDI/OSC/timecode, lecteur audio avec cue list et 16 pads, multi-cartes son. Gratuit et open source.":
 "BAL: sandboxed VST3/AU plugin racks, snapshots, MIDI/OSC/timecode, audio player with cue list and 16 pads, multiple audio interfaces. Free and open source.",
"FAV · French AV, accueil": "FAV · French AV, home",
# --- navigation, pied de page
"Accueil": "Home",
"Télécharger": "Download",
"Remarques": "Feedback",
# --- accueil
"Logiciels de régie · gratuits · open source · Windows & Mac": "Show-control software · free · open source · Windows & Mac",
"L'image et le son,": "Picture and sound,",
"prêts pour le live.": "ready for the show.",
"Deux logiciels pensés par des techniciens du spectacle et de l'événementiel :": "Two programs built by stage and live-event technicians:",
"pour envoyer vos vidéos à l'écran,": "to put your videos on screen,",
"pour faire tourner vos plugins audio sur scène.": "to run your audio plugins on stage.",
"Lecture vidéo de régie pour conférences, concerts et événements.": "Show video playback for conferences, concerts and events.",
"Découvrir": "Discover",
"Hôte de plugins audio et lecteur de sons pour le spectacle vivant.": "Audio plugin host and sound player for live shows.",
"Pourquoi ces outils": "Why these tools",
"Faits pour le jour J": "Built for show day",
"Des interfaces lisibles dans le noir d'une régie, des réglages qui ne surprennent pas, et la sécurité avant tout.": "Interfaces you can read in a dark control room, settings with no surprises, and safety first.",
"Sûrs en direct": "Safe when live",
"Mode live verrouillé, sauvegarde automatique, PC de secours pour Point Vidéo, plugins isolés en sandbox pour BAL.": "Locked live mode, auto-save, backup computer for Point Vidéo, sandboxed plugins for BAL.",
"Pilotables": "Remote-controllable",
"Clavier, Stream Deck, MIDI, OSC, HTTP pour Companion, timecode : ils s'intègrent à votre régie.": "Keyboard, Stream Deck, MIDI, OSC, HTTP for Companion, timecode: they fit into your control setup.",
"Gratuits et open source": "Free and open source",
"Sans abonnement ni compte, pour Windows et Mac. Le code des deux logiciels est ouvert : Point Vidéo en GPLv3, BAL en AGPLv3.": "No subscription, no account, for Windows and Mac. Both are open source: Point Vidéo under GPLv3, BAL under AGPLv3.",
"Téléchargement": "Download",
"Installez-les en deux minutes": "Install them in two minutes",
# --- remarques
"Un bug ? Une idée ?": "Found a bug? Got an idea?",
"Dites-le-nous : chaque remarque est lue et aide à améliorer les logiciels. Il suffit d'un compte GitHub gratuit.": "Tell us: every message is read and helps improve the software. All you need is a free GitHub account.",
"Signaler un bug": "Report a bug",
"Décrire le problème rencontré": "Describe the problem",
"Proposer une idée": "Suggest an idea",
"Une fonction, une amélioration": "A feature, an improvement",
"Voir les remarques": "See feedback",
"Bugs et idées déjà envoyés": "Bugs and ideas already sent",
# --- aperçu Point Vidéo
"Show · 6 cues": "Show · 6 cues",
"Liste": "List",
"Suivant": "Next",
"● Antenne": "● On air",
"Temps restant": "Time remaining",
"Note :": "Note:",
"Sortie 1 · 1920×1080 · 50 Hz": "Output 1 · 1920×1080 · 50 Hz",
"Concert de gala.pvshow – Point Vidéo": "Gala concert.pvshow – Point Vidéo",
# --- aperçu BAL
"Racks d'effets": "Effect racks",
"Lecteur": "Player",
"Performances": "Performance",
"Voix lead": "Lead vocal",
"Choeurs": "Backing vocals",
"Retours": "Monitors",
"Banque BAL": "BAL bank",
"Plugin tiers · VST3": "Third-party · VST3",
"Plugin planté": "Plugin crashed",
"isolé dans sa sandbox": "isolated in its sandbox",
"le son continue · redémarrage…": "audio keeps playing · restarting…",
"+ Ajouter": "+ Add",
"un plugin": "a plugin",
"Entrée": "Input",
"Latence de la chaîne": "Chain latency",
"5,1 ms · entrée → sortie 7,8 ms": "5.1 ms · input → output 7.8 ms",
"5,1 ms": "5.1 ms", "1,3 ms": "1.3 ms", "0,7 ms": "0.7 ms",
"Sortie": "Output",
"Couplet": "Verse", "Refrain": "Chorus", "Ballade": "Ballad", "Rappel": "Encore",
# --- page Point Vidéo
"Lecture vidéo de régie": "Show video playback",
"Préparez vos vidéos, images et sons, puis lancez-les à l'écran d'une touche : fondus, boucles et temps restant toujours sous les yeux. Simple quand il faut, complet quand il le faut.":
 "Prepare your videos, images and sounds, then send them to the screen with one key: fades, loops and time remaining always in view. Simple when you need it, complete when you need it.",
"Français · English": "English · Français",
"Télécharger Point Vidéo": "Download Point Vidéo",
"Voir les fonctions": "See the features",
"La fenêtre principale : cue suivant en bleu, cue à l'antenne en orange, temps restant et GO.": "The main window: next cue in blue, on-air cue in orange, time remaining and GO.",
"Lecture": "Playback",
"Un GO, et c'est parti.": "One GO, and you're on.",
"Le cue suivant est préchargé : il part instantanément, avec son fondu enchaîné image et son. Le temps restant passe à l'orange puis au rouge à l'approche de la fin.":
 "The next cue is preloaded: it starts instantly, with a picture and sound crossfade. Time remaining turns orange, then red, as the end approaches.",
"Fondus enchaînés, fondu ou coupe au noir": "Crossfades, fade or cut to black",
"Boucles sans coupure, fin de clip au choix": "Seamless loops, choice of end-of-clip action",
"ProRes, DNxHD, HEVC, MXF lus directement, alpha conservé": "ProRes, DNxHD, HEVC, MXF played directly, alpha kept",
"Note de régie affichée au-dessus du GO": "Operator note shown above GO",
"de délai au GO : le cue suivant est déjà chargé": "delay on GO: the next cue is already loaded",
"sorties vidéo, en miroir ou en éclaté": "video outputs, mirrored or independent",
"annulations possibles (Ctrl+Z)": "undo steps (Ctrl+Z)",
"langues : français et anglais": "languages: English and French",
"Vue pads": "Pads view",
"Des grosses touches pour le direct.": "Big buttons for live use.",
"Passez de la liste aux pads pour lancer jingles, logos et comptes à rebours à la volée, au clavier (1 à 0), au Stream Deck ou en MIDI.":
 "Switch from the list to pads to fire jingles, logos and countdowns on the fly, from the keyboard (1 to 0), a Stream Deck or MIDI.",
"Couleur et touche personnalisée par cue": "Custom colour and key per cue",
"Compte à rebours sur l'image de fond": "Countdown over the background image",
"Séparateurs pour découper un long show": "Separators to split a long show",
"Vue pads – Point Vidéo": "Pads view – Point Vidéo",
"Touches 1 à 0 du clavier · Stream Deck · MIDI": "Keys 1 to 0 · Stream Deck · MIDI",
"Vue pads : chaque pad montre sa progression.": "Pads view: each pad shows its progress.",
"Retour plateau": "Stage display",
"L'intervenant sait où il en est.": "The speaker always knows where they stand.",
"Un écran pour la scène : temps restant géant, heure, et messages de la régie qui peuvent clignoter pour attirer l'œil.":
 "A screen for the stage: giant time remaining, clock, and messages from the control room that can flash to catch the eye.",
"Temps restant lisible de loin": "Time remaining readable from afar",
"Messages tapés depuis la régie": "Messages typed from the control room",
"Orange puis rouge à l'approche de la fin": "Orange, then red as the end approaches",
"Intervenant · Salle A": "Speaker · Room A",
"Retour plateau, tel que le voit l'intervenant.": "Stage display, as the speaker sees it.",
"Sorties et image": "Outputs and picture",
"Plusieurs écrans, un seul show.": "Several screens, one show.",
"Jusqu'à quatre sorties, chacune avec son image de fond, son cadrage et sa correction de trapèze pour un vidéoprojecteur de biais.":
 "Up to four outputs, each with its own background image, framing and keystone correction for an off-axis projector.",
"Miroir ou éclaté (médias différents par écran)": "Mirrored or independent (different media per screen)",
"Sortie réseau NDI": "NDI network output",
"Mire de calage, retour Master dans la fenêtre principale": "Test pattern, Master preview in the main window",
"Sortie 1 · Écran central": "Output 1 · Centre screen",
"Sortie 2 · Vidéoprojecteur": "Output 2 · Projector",
"Sortie 3 · Écran lointain": "Output 3 · Delay screen",
"Sortie 4 · Retour": "Output 4 · Return",
"● TRAPÈZE": "● KEYSTONE", "● MIROIR": "● MIRROR", "● FOND": "● BACKGROUND",
"Quatre sorties, dont une avec correction de trapèze (4 coins).": "Four outputs, one with keystone correction (4 corners).",
"Et aussi": "And more",
"Tout ce qu'il faut en régie": "Everything a control room needs",
"Son": "Sound",
"Choix de la carte son et des canaux, volume et fondus par cue, égaliseur 4 bandes, compresseur, vumètres.": "Choice of audio interface and channels, per-cue volume and fades, 4-band EQ, compressor, meters.",
"Pilotage": "Control",
"Clavier, Stream Deck (icônes fournies), HTTP pour Bitfocus Companion, OSC, MIDI avec apprentissage.": "Keyboard, Stream Deck (icons included), HTTP for Bitfocus Companion, OSC, MIDI with learn.",
"Mélangeur ATEM": "ATEM switcher",
"Mélangeurs ATEM et GoStream": "ATEM and GoStream switchers",
"ATEM ou OSEE GoStream (Duet, Deck) : choix de l'entrée, coupe ou transition auto, audio, au lancement et à la fin de chaque cue.": "ATEM or OSEE GoStream (Duet, Deck): input selection, cut or auto transition, audio, at the start and end of each cue.",
"Choix de l'entrée, coupe ou transition auto, audio : au lancement et à la fin de chaque cue.": "Input selection, cut or auto transition, audio: at the start and end of each cue.",
"PC de secours": "Backup computer",
"Il joue la même chose que le principal, se recale tout seul, et « Prendre la main » en un clic.": "It plays the same thing as the main computer, stays in sync on its own, and takes over in one click.",
"Vérification du show": "Show check",
"Fichiers introuvables, formats lourds, ATEM, image de fond, durée totale : tout est contrôlé avant de commencer.": "Missing files, heavy formats, ATEM, background image, total length: everything is checked before you start.",
"Sauvegarde automatique": "Auto-save",
"Après chaque modification, récupération après plantage, sortie relancée seule là où elle en était.": "After every change, crash recovery, an output restarts on its own right where it was.",
"Gratuit et open source (licence GPLv3). Installation sans droits administrateur. Le zip Windows contient aussi le mode d'emploi (FR/EN) et les icônes Stream Deck. La sortie NDI utilise NDI Tools, à installer séparément.":
 "Free and open source (GPLv3 licence). No admin rights needed to install. The Windows zip also includes the user guide (EN/FR) and Stream Deck icons. NDI output uses NDI Tools, installed separately.",
"Premier lancement : un avertissement Windows ou Mac ?": "First launch: a Windows or Mac warning?",
": le logiciel n'est pas signé. Si « Windows a protégé votre ordinateur » s'affiche, cliquez sur « Informations complémentaires » puis « Exécuter quand même ».":
 ": the software is not signed. If “Windows protected your PC” appears, click “More info”, then “Run anyway”.",
": décompressez le zip, puis glissez Point Vidéo dans Applications. Au premier lancement, ouvrez Réglages Système › Confidentialité et sécurité › « Ouvrir quand même ». Choisissez la version Apple Silicon (M1 à M4) ou Intel selon votre Mac.":
 ": unzip, then drag Point Vidéo into Applications. On first launch, open System Settings › Privacy & Security › “Open Anyway”. Pick the Apple Silicon (M1 to M4) or Intel version to match your Mac.",
# --- à propos
"À propos": "About",
"À propos · FAV · French AV": "About · FAV · French AV",
"FAV · French AV : des techniciens de l'audiovisuel qui créent des logiciels de régie gratuits et open source, et les partagent avec tout le monde.":
 "FAV · French AV: audiovisual technicians who build free, open-source show-control software and share it with everyone.",
"Des techniciens,": "By technicians,",
"pour les techniciens.": "for technicians.",
"Issus du monde de l'audiovisuel et de tous horizons, nous sommes des techniciens qui voulons nous faciliter la vie en régie, et partager nos outils avec tout le monde, le plus simplement du monde.":
 "We come from the audiovisual world and from all walks of life: technicians who want to make life easier in the control room, and share our tools with everyone, as simply as possible.",
"Le projet": "The project",
"Un outil nous manque ? On le construit.": "Missing a tool? We build it.",
"Son, vidéo, lumière, plateau, événementiel : sur le terrain, on passe notre temps à jongler avec des logiciels trop chers, trop compliqués ou pas pensés pour le direct. Alors nous avons commencé à créer les nôtres, ceux dont nous avions besoin le jour J.":
 "Sound, video, lighting, stage, events: in the field, we spend our time juggling software that is too expensive, too complicated or not built for live use. So we started making our own, the ones we needed on show day.",
"Puisqu'ils nous rendent service, autant qu'ils servent à tout le monde. Nos logiciels sont": "Since they help us, they might as well help everyone. Our software is",
"gratuits": "free",
", sans compte ni abonnement, et leur code est": ", with no account or subscription, and the code is",
"ouvert": "open",
": chacun peut les utiliser, les vérifier et les améliorer.": ": anyone can use it, check it and improve it.",
"Gratuit pour tous": "Free for everyone",
"Pas de licence, pas d'abonnement, pas de compte à créer. On télécharge, on installe, on travaille.": "No licence, no subscription, no account to create. Download, install, get to work.",
"Open source": "Open source",
"Le code de chaque logiciel est public sur GitHub. Il reste libre, et chacun peut proposer des améliorations.": "Every program's code is public on GitHub. It stays free, and anyone can suggest improvements.",
"Pensé pour le direct": "Built for live use",
"Des interfaces lisibles dans le noir d'une régie, et la sécurité avant tout : rien ne doit lâcher pendant le show.": "Interfaces you can read in a dark control room, and safety first: nothing should fail during the show.",
"La communauté": "The community",
"Plus vous serez nombreux, plus nos logiciels seront forts": "The more of you there are, the stronger our software gets",
"Chaque utilisateur, chaque bug signalé et chaque idée rendent les outils plus solides pour tout le monde. Voici comment nous aider :": "Every user, every bug report and every idea makes the tools more solid for everyone. Here is how to help:",
"Utilisez-les": "Use them",
"Téléchargez Point Vidéo et BAL, et emmenez-les sur vos prestations.": "Download Point Vidéo and BAL, and take them to your gigs.",
"Signalez un bug": "Report a bug",
"Quelque chose ne marche pas comme prévu ? Dites-le-nous.": "Something not working as expected? Tell us.",
"Proposez une idée": "Suggest an idea",
"Une fonction qui vous manque en régie ? On l'écoute.": "A feature you miss in the control room? We're listening.",
"Partagez": "Share",
"Suivez @fav_french.av et parlez-en autour de vous.": "Follow @fav_french.av and spread the word.",
"Contribuez au code": "Contribute code",
"Développeur ? Les dépôts GitHub sont ouverts aux contributions.": "Developer? The GitHub repositories are open to contributions.",
"Fabriqué avec": "Made with",
"Nos logiciels sont imaginés et testés par French AV, et développés avec Claude, l'intelligence artificielle d'Anthropic. Nous apportons le terrain, les besoins et les retours ; Claude écrit le code avec nous.":
 "Our software is imagined and tested by French AV, and developed with Claude, Anthropic's AI. We bring the field experience, the needs and the feedback; Claude writes the code with us.",
"Bien sûr, c'est français.": "Of course, it's French.",
"Oui oui, baguette ! 🥖": "Oui oui, baguette! 🥖",
"Conçus en France, en français d'abord, et traduits en anglais pour partager au-delà des frontières.": "Designed in France, in French first, and translated into English to share beyond borders.",
# --- vraies captures
"La régie de Point Vidéo en direct": "Point Vidéo's control window, live",
"BAL en direct : racks, snapshots et lecteur": "BAL live: racks, snapshots and player",
"La vraie régie de Point Vidéo : GO, fondus, retour Master et vue pads.": "The real Point Vidéo control window: GO, fades, Master monitor and pads view.",
"Vue pads de Point Vidéo": "Point Vidéo pads view",
"Vue pads, avec le retour Master en haut à gauche.": "Pads view, with the Master monitor at the top left.",
"Retour plateau de Point Vidéo": "Point Vidéo stage display",
"Miroir, éclaté (médias différents par écran) ou mapping (bêta) sur jusqu'à 4 projecteurs": "Mirror, split (different media per screen) or mapping (beta) across up to 4 projectors",
"Paramètres de diffusion de Point Vidéo": "Point Vidéo playout settings",
"Paramètres › Diffusion : miroir, éclaté ou mapping.": "Settings › Playout: mirror, split or mapping.",
"La vraie interface de BAL : racks, automations, snapshots et lecteur.": "BAL's real interface: racks, automation, snapshots and player.",
"Lecteur audio de BAL": "BAL audio player",
"Onglet Performances de BAL": "BAL Performance tab",
"L'onglet Performances, carte son à 64 échantillons.": "The Performance tab, audio interface at 64 samples.",
"L'onglet Multipiste.": "The Multitrack tab.",
# --- manuels
"Lire en ligne": "Read online",
"Télécharger le PDF": "Download the PDF",
"Manuel de Point Vidéo": "Point Vidéo user guide",
"Manuel de BAL": "BAL user guide",
"Multipiste": "Multitrack",
"La balance virtuelle, sans les musiciens.": "Virtual sound check, without the band.",
"Enregistrez jusqu'à 64 pistes pendant la balance ou le concert, puis renvoyez-les vers la console comme si le groupe jouait : la balance se fait au calme, sans les musiciens.":
 "Record up to 64 tracks during sound check or the show, then send them back to the console as if the band were playing: do the sound check in peace, without the musicians.",
"1 à 64 pistes en WAV 24 ou 32 bits": "1 to 64 tracks in 24- or 32-bit WAV",
"Nom de chaque piste inscrit dans le fichier": "Each track's name written into the file",
"Relecture vers la console, boucle et marqueurs": "Playback to the console, loop and markers",
"Multipiste – La Boîte A Live": "Multitrack – La Boîte A Live",
"capture réelle": "real screenshot",
"Onglet Multipiste de BAL": "BAL Multitrack tab",
"L'onglet Multipiste (capture de BAL 1.5).": "The Multitrack tab (BAL 1.5 screenshot).",
"Bypass, mute, solo, gains in / out, dry/wet, traitement parallèle": "Bypass, mute, solo, gains in / out, dry/wet, parallel processing",
# --- page BAL
"Hôte de plugins pour le spectacle vivant": "Plugin host for live shows",
"Vos plugins audio sur scène, sans stress : racks d'effets protégés contre les plantages, snapshots, pilotage MIDI, OSC et timecode, et un lecteur de sons avec cue list et pads.":
 "Your audio plugins on stage, stress-free: crash-proof effect racks, snapshots, MIDI, OSC and timecode control, and a sound player with cue list and pads.",
"Windows & Mac bientôt": "Windows & Mac coming soon",
"Mode LIVE verrouillé et presets de racks": "Locked LIVE mode and rack presets",
"Télécharger BAL": "Download BAL",
"Code source": "Source code",
"Un rack d'effets : quand le plugin tiers plante, il est isolé et le son continue.": "An effect rack: when the third-party plugin crashes, it is isolated and the audio keeps going.",
"Des chaînes de plugins qui tiennent la route.": "Plugin chains you can rely on.",
"Chaque rack prend ses entrées, enchaîne ses plugins et part vers ses sorties. Pour un plugin tiers capricieux, activez la sandbox : s'il plante, le son continue.":
 "Each rack takes its inputs, runs its plugins and feeds its outputs. For a temperamental third-party plugin, turn on the sandbox: if it crashes, the audio keeps going.",
"VST3 (et AU sur Mac), glisser pour réordonner": "VST3 (and AU on Mac), drag to reorder",
"Snapshots rappelables en direct, MIDI learn, OSC": "Snapshots recalled live, MIDI learn, OSC",
"Timecode et automations enregistrées en direct": "Timecode and automation recorded live",
"Égaliseurs paramétrique et dynamique.": "Parametric and dynamic EQs.",
"Compresseurs, multibande et de bus.": "Compressors, multiband and bus.",
"Anti-larsen, environ 5 ms de latence.": "Feedback suppression, about 5 ms latency.",
"Les outils du quotidien, vérifiés par la mesure.": "Everyday tools, verified by measurement.",
"La banque BAL : 10 plugins inclus.": "The BAL bank: 10 plugins included.",
"Lecteur audio": "Audio player",
"Une cue list et 16 pads, comme en régie son.": "A cue list and 16 pads, like a sound desk.",
"Lancez musiques, ambiances et effets sur les sorties de votre choix. Chaque son a son volume, ses fondus, sa boucle et son enchaînement.":
 "Fire music, ambiences and effects to the outputs of your choice. Each sound has its own volume, fades, loop and follow action.",
"GO à la barre d'espace": "GO on the space bar",
"Forme d'onde avec points d'entrée et de sortie": "Waveform with in and out points",
"Pads en bascule, one-shot ou relance": "Pads in toggle, one-shot or retrigger mode",
"Fenêtre séparée pour un second écran": "Separate window for a second screen",
"Lecteur audio – La Boîte A Live": "Audio player – La Boîte A Live",
"Cue list · GO = Espace": "Cue list · GO = Space",
"Musique d'entrée": "Walk-in music", "Annonce off": "Voice-over", "Ambiance pluie": "Rain ambience", "Tonnerre": "Thunder",
"Inspecteur · points d'entrée et de sortie": "Inspector · in and out points",
"La cue list, l'inspecteur et les pads.": "The cue list, the inspector and the pads.",
"Sous contrôle": "Under control",
"La latence et le processeur, à l'œil.": "Latency and CPU at a glance.",
"Latence de chaque chaîne et du trajet entrée → sortie, charge du processeur par plugin, par chaîne et au total : vous savez toujours où vous en êtes.":
 "Latency of each chain and of the input → output path, CPU load per plugin, per chain and overall: you always know where you stand.",
"Onglet Performances dédié": "Dedicated Performance tab",
"Indicateurs permanents en bas de la fenêtre": "Always-on indicators at the bottom of the window",
"Compensation de latence au choix": "Optional latency compensation",
"Performances – La Boîte A Live": "Performance – La Boîte A Live",
"Total · moteur RME 48 kHz / 64 éch.": "Total · RME engine 48 kHz / 64 samples",
"L'onglet Performances.": "The Performance tab.",
"Multi-cartes son": "Multiple audio interfaces",
"Deux cartes son, zéro clic.": "Two audio interfaces, zero clicks.",
"Utilisez plusieurs cartes son en même temps. Leurs horloges ne sont jamais parfaitement identiques : BAL corrige la dérive en continu, sans clic ni décrochage, même entre 44,1 et 48 kHz.":
 "Use several audio interfaces at once. Their clocks are never exactly the same: BAL corrects the drift continuously, with no clicks or dropouts, even between 44.1 and 48 kHz.",
"Un moteur par carte son": "One engine per audio interface",
"Corrections de quelques ppm, inaudibles": "Corrections of a few ppm, inaudible",
"Carte son A": "Interface A", "Carte son B": "Interface B",
"Entrées · 48 000 Hz": "Inputs · 48,000 Hz", "Sorties · 44 100 Hz": "Outputs · 44,100 Hz",
"Pont d'horloge": "Clock bridge", "corrigé en continu": "corrected continuously",
"Un pont d'horloge entre deux cartes son.": "A clock bridge between two audio interfaces.",
"Gratuit et open source (licence AGPLv3). Installation sans droits administrateur. Une session de démo est fournie. Pas de VST2. Interface en français ou en anglais.":
 "Free and open source (AGPLv3 licence). No admin rights needed to install. A demo session is included. No VST2. Interface in English or French.",
": glissez « La Boite A Live » dans Applications, puis Réglages Système › Confidentialité et sécurité › « Ouvrir quand même ». Autorisez l'accès au micro pour les entrées audio.":
 ": drag “La Boite A Live” into Applications, then System Settings › Privacy & Security › “Open Anyway”. Allow microphone access for audio inputs.",
}

def esc(s):  # les pages contiennent & sous forme &amp;
    return s.replace("&", "&amp;")

used = set()
def tr_text(m):
    raw = m.group(1)
    key = raw.strip()
    k2 = key.replace("&amp;", "&")
    if k2 in T:
        used.add(k2)
        return ">" + raw.replace(key, esc(T[k2])) + "<"
    return m.group(0)

def tr_attr(m):
    name, val = m.group(1), m.group(2)
    v2 = val.replace("&amp;", "&")
    if v2 in T:
        used.add(v2)
        return f'{name}="{esc(T[v2])}"'
    return m.group(0)

PAGES = {"index.html": "index.html", "point-video.html": "point-video.html", "bal.html": "bal.html", "a-propos.html": "a-propos.html"}
for name in PAGES:
    h = (SITE / name).read_text(encoding="utf-8")
    # chemins des ressources
    h = h.replace('href="assets/', 'href="../assets/').replace('src="assets/', 'src="../assets/')
    h = h.replace('<html lang="fr">', '<html lang="en">')
    # texte et attributs
    h = re.sub(r">([^<>]+)<", tr_text, h)
    h = re.sub(r'\b(alt|aria-label|content|title)="([^"]*)"', tr_attr, h)
    # ponctuation anglaise après un mot en gras
    h = h.replace("</b> : ", "</b>: ")
    # liens vers les manuels anglais
    h = h.replace('href="manuel-point-video.html"', 'href="manual-point-video.html"').replace('href="manuel-bal.html"', 'href="manual-bal.html"')
    h = h.replace('Manuel-Point-Video-3.1.0.pdf', 'Point-Video-3.1.0-User-Guide.pdf').replace('Manuel-BAL-1.7.0.pdf', 'BAL-1.7.0-User-Guide.pdf')
    # formulaires de remarques en anglais
    h = h.replace('data-issue="bug"', 'data-issue="bug-en"').replace('data-issue="suggestion"', 'data-issue="suggestion-en"')
    # sélecteur de langue et liens alternatifs
    h = h.replace('<a class="ig"', f'<a class="lang" href="../{name}" hreflang="fr" lang="fr" title="Version française">FR</a>\n    <a class="ig"', 1)
    h = h.replace("</head>", f'<link rel="alternate" hreflang="fr" href="https://martelwav.github.io/french-av/{name}">\n<link rel="alternate" hreflang="en" href="https://martelwav.github.io/french-av/en/{name}">\n</head>', 1)
    (EN / name).write_text(h, encoding="utf-8")

    # page française : lien vers l'anglais
    f = (SITE / name).read_text(encoding="utf-8")
    if 'class="lang"' not in f:
        f = f.replace('<a class="ig"', f'<a class="lang" href="en/{name}" hreflang="en" lang="en" title="English version">EN</a>\n    <a class="ig"', 1)
        f = f.replace("</head>", f'<link rel="alternate" hreflang="fr" href="https://martelwav.github.io/french-av/{name}">\n<link rel="alternate" hreflang="en" href="https://martelwav.github.io/french-av/en/{name}">\n</head>', 1)
        (SITE / name).write_text(f, encoding="utf-8")

missing = [k for k in T if k not in used]
print("non utilisées :", missing)
