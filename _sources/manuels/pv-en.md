---
title: Point Vidéo user guide
product: Point Vidéo
version: 3.2.1
updated: Updated 22 December 2026
lead: Show video playback for conferences, concerts and events, on Windows and Mac. This guide covers installation, preparing a show, running it live and every setting.
---

## Getting started {#demarrer}

### What you need

- **Windows 10 or 11** (64-bit), or a **Mac** with Apple Silicon (M1 to M5) or Intel, running macOS 12 or later.
- A control screen, and one or more output screens (projector, LED wall, TV…).
- For NDI network output: **NDI Tools** (free, ndi.video).

### Installing on Windows

1. Run **Installer Point Video 3.2.1.exe** (in the Windows zip).
2. If Windows shows “Windows protected your PC”, click **More info**, then **Run anyway**. This appears because the software is not digitally signed.
3. The installer asks for its language (French or English). Installation needs no administrator rights; it creates shortcuts on the Desktop and in the Start menu, and associates `.pvshow` show files.

To uninstall: Windows Settings › Apps, or “Uninstall Point Vidéo” in the Start menu.

### Installing on Mac

1. Pick the right version: Apple menu › About This Mac. “Chip” line = **Apple Silicon**; “Processor … Intel” = **Intel**.
2. Unzip, then drag **Point Vidéo** into the Applications folder (on disk the app is called “Point Video.app”; move an old “Point Vidéo” to the Trash, settings are kept).
3. On first launch, macOS blocks the app once (it is not signed by Apple). Open System Settings › Privacy & Security, then **Open Anyway** at the bottom of the page. On older macOS: right-click the app › Open.
4. Accept the permission requests:
   - **Screen Recording**, to show the outputs' video in the main window (Master monitor). Restart Point Vidéo after allowing it.
   - **Local network**, for the switcher (ATEM or GoStream), OSC, HTTP and the backup computer.

> **On Mac:** the ⌘ key replaces Ctrl in every shortcut. Screen resolution is set in System Settings › Displays, and the channel count of a multichannel sound card in Audio MIDI Setup.

### Updating

Settings › **Update** › **Check for updates** asks the French AV website. If a newer version exists, Point Vidéo shows what's new and offers **Download the update** (the file is verified), then the installation:

- **Windows**: Point Vidéo closes and the new version's installer opens; follow its steps.
- **Mac**: Point Vidéo closes, replaces the app in the same place and reopens. If the app is in a protected folder, the new version is shown in the Finder: drag it into Applications.

Settings and shows are kept. Updating is refused in live mode and during playback; an unsaved show is offered for saving first. By default Point Vidéo also checks quietly at startup (can be turned off, no effect when offline). On Mac, the Point Vidéo menu also has “Check for Updates…”.

### Language

At launch, Point Vidéo asks for the language: **English** or **Français**. Tick “Don't ask again” to keep that choice. You can also change it in Settings › Appearance: Point Vidéo restarts and picks the current show up exactly where it was.

### Simple or advanced mode

At the top left, the **Simple / Advanced** switch:

- **Simple** keeps the essentials: a single output, the list or pads, fade, loop, end action and volume.
- **Advanced** opens everything else: several outputs, Master monitor, advanced audio, framing, ATEM or GoStream switcher, stage display, remote controls, backup computer.

Switching to simple deletes nothing: everything comes back in advanced mode.

## The essentials in 2 minutes {#essentiel}

![Point Vidéo main window (illustration)](assets/manuels/pv-main-en.jpg)

1. **Drag** videos, images or sounds into the list.
2. The selected cue is the **next** one: it is preloaded and marked by a green light.
3. **GO** (space bar) plays it. The cue on air has a red light; the selection moves to the following cue.
4. **Esc** fades to black, **Shift+Esc** cuts to black.

The big counter shows the **time remaining** of the cue on air, loops included: it turns orange under 10 s and red under 5 s.

### Keyboard shortcuts

| Key | Action |
|---|---|
| Space | GO |
| Esc · Shift+Esc | Fade to black · cut to black |
| P | Pause and resume |
| ↑ ↓ | Previous or next cue |
| 1 … 0 | Pads 1 to 10 (Pads view) |
| M | Master monitor |
| Ctrl+L | Live mode (padlock) |
| Ctrl+Z · Ctrl+Y | Undo · redo |
| Ctrl+S · Ctrl+O · Ctrl+N | Save · open · new show |

## Preparing the show {#preparer}

### List or pads

At the top, **List / Pads**. The Pads view shows cues as large buttons: a click plays the pad straight away, and keys 1 to 0 play pads 1 to 10. The pencil on a pad selects it for editing.

![Pads view (illustration)](assets/manuels/pv-pads-en.jpg)

### Countdowns and dividers

The **Add media ▾** menu also adds:

- a **countdown**: a duration, or until a set time, with text above it, shown over the background image;
- a **section divider**, to split a long show.

### Colours and operator notes

Each cue can have a **colour** and an **operator note**. The next cue's note shows in orange above the GO button: handy for “Wait for the stage manager's cue”.

### Background image

The background image shows when nothing is playing (logo, holding slide). **Background** button at the top (the first time, it asks for the image), or **Show ▾ › Background image…**. With several outputs, each output has its own, in Settings › Outputs. The image is saved with the show.

### Checking the show

**Show ▾ › Check the show**: missing files, heavy formats, switcher not connected, missing background image, total duration… **Do it before every show.**

### Undo, save, recover

- **Undo / redo**: Ctrl+Z and Ctrl+Y (or the Show menu), up to 100 changes. Disabled in live mode.
- **Automatic backup** 3 seconds after each change and every minute. If the computer or the software crashes, Point Vidéo offers to recover the show at the next launch.
- Saving is safe: the file is never half written, and the previous version is kept next to it (`.pvshow.bak`).

> **Moving a show to another computer:** copy the `.pvshow` file **and** the media.

## Cue settings {#cue}

Select a cue: its settings appear next to the preview.

- **Fade in** (picture and sound). 0 = hard cut.
- **Loop**: none, infinite, or a number of plays (3 = played 3 times).
- **At the end**: hold the last frame, fade to black, or play the next cue.
- **Start and end points**, to play only part of the media.
- **Framing**: crop in % and fit to screen (fit, fill, stretch). In advanced mode, **Crop with the mouse** under the preview: move the frame and drag its handles directly in the picture.
- **Trigger key**: click the box then press a letter (except P and M), a key from F1 to F12 or Shift + digit. The letter is the one printed on your keyboard, whatever its layout. That key plays the cue directly, even in live mode. Backspace clears it.
- **Switcher commands** (ATEM or GoStream) when the cue starts and ends (see [Video switcher](#atem)).

### Cue audio

- **Volume** from 0 to 200% (adjustable live), **audio fade in** and **audio fade out**.
- **Advanced audio…**:
  - **4-band** parametric equaliser (low and high shelves, two bell bands) with its curve: drag the points with the mouse (frequency horizontally, gain vertically, mouse wheel for Q width);
  - **compressor**: adjustable threshold, 8:1 ratio, gain reduction meter.
- Settings apply live during playback.

### ProRes and pro formats

ProRes, DNxHD/HR, HEVC, MXF… **play directly**, alpha included. An orange badge flags direct playback, which is heavier: clicking it offers a lighter **H.264 copy**, and the cue stays playable while it converts.

## Running the show {#direct}

### Live mode (padlock)

The **padlock** (Ctrl+L) locks all editing. You can still play, pause, go to black, select, change the volume and use the Master monitor. The test pattern and Background button are hidden. A red line at the top reminds you that live mode is on, and unlocking asks for confirmation.

### The bottom of the screen

- Current program, time remaining, transport.
- Processor load: green, orange above 60 %, red above 85 %.
- Left and right meters, switcher (ATEM or GoStream) and backup computer lights.
- In edit mode, **the progress bar is clickable**: click or drag to move forwards or backwards in the cue on air (disabled in live mode).

### Automatic safeguards

- Only one Point Vidéo window at a time: launching it again brings the open window to the front.
- If an output crashes, it restarts by itself and resumes the video where it was. If the control window crashes, it reloads without cutting the outputs and gets back the show, the volume and live mode.
- A file dropped by mistake on an output does not replace the picture. The keyboard always comes back to the control window: Space = GO works even after clicking an output.
- The same cue triggered twice within 0.3 s (double press, bouncing controller) only plays once.
- **Sound card unplugged**: alert, sound goes to the default device, then comes back by itself when plugged in again.
- **Screen disconnected**: red alert at the top right with the affected outputs. They move to another screen or a window, then come back by themselves on reconnection (green alert).

## Outputs and picture {#sorties}

![Four outputs (illustration)](assets/manuels/pv-outs-en.jpg)

In **Settings › Playout**:

- **Mirror**: all outputs show the same thing.
- **Split**: each cue chooses its output(s); several media can play at once on different screens.

Up to **4 outputs**. For each one, in Settings › Outputs: the screen, the background image, and in advanced mode:

- **Keystone**: for a projector set at an angle. The test pattern shows on the output; drag the 4 corners (or fine-tune with the arrows) onto the corners of the screen.
- **NDI**: the output is also sent over the network (without sound, at 30 frames/s) as “Point Vidéo - output name”. NDI Tools must be installed.
- **Master monitor** (M key): each output's video in the main window.

Settings › Advanced: resolution and refresh rate of the output screens (reverts automatically without confirmation), Master monitor frame rate.

## Video mapping (beta) {#mapping}

Settings › Playout › **Mapping (beta)**, in advanced mode, then **Open mapping settings** (or the Mapping button at the top). One composition is spread over **up to 4 projectors**; the video is decoded only once and a single window covers all projectors, which stay perfectly in sync.

- **Wizard**: number of projectors, layout (row, column, 2 × 2, independent), resolution and overlap → composition, zones, blends and screens are worked out for you.
- For each projector: screen, zone of the composition, rotation and mirrors, **edge blending** (curve, gamma, black level).
- **Grid warp** (2 × 2 = keystone, up to 9 × 9 for curved surfaces), **masks**, test pattern and IDs. Everything applies live and is saved on the computer (mapping depends on the venue, not the show).
- Projectors must use the same refresh rate and display scale (100%); on Mac, “Displays have separate Spaces” must be off. Point Vidéo checks this at the top of the mapping settings and offers a fix.
- The control screen is never used as a projector. **Ctrl+Shift+F12** (Cmd+Shift+F12) hides or shows all outputs.

## Sound {#son}

Settings › Sound: the output sound card. In advanced mode, **stereo or mono**, and **which outputs of the card** (e.g. outputs 3 and 4, or output 5 in mono), for cards with many outputs.

**Master mute**: click the volume value at the top of the main window to mute every output without losing the volume setting (“MUTE” shows in red); click again or move the volume to unmute. Also from Companion, the N4 Pro, HTTP (`/mute/toggle`) or OSC (`/pv/mute`).

> **Windows:** if the card only reports 2 channels, set its format to 4, 6 or 8 channels in the Windows sound settings.

## Stage display {#plateau}

![Stage display (illustration)](assets/manuels/pv-stage-en.jpg)

Settings › Stage display (advanced mode): a window for a confidence monitor or a TV at the lectern, with **very large time remaining**, the clock and the cue name. It opens on the screen you choose (never one used by a video output; without a dedicated screen, it opens as a window on the control screen).

The “Stage display” panel in the main window sends a **message to the speakers** (“5 minutes left”), which can flash.

## Remote control {#pilotage}

### Keyboard and Stream Deck

Settings › Remote control: **global shortcuts**, which work even when Point Vidéo is not in front, for Previous cue, Next cue, Play, Pause, Stop.

On a **Stream Deck**: “Hotkey” action with a key from F13 to F24, then the same key in Point Vidéo. Ready-made icons are included in the “Stream Deck icons (EN)” folder (and FR).

### Phone or tablet

A phone or tablet on the same Wi-Fi controls Point Vidéo from its browser, with no app to install. **REMOTE** button at the bottom of the window, then **Enable the remote (phone / tablet)**, and scan the **QR code** with the camera (port 8080 by default). “Add to Home Screen” turns it into a full-screen app.

Three pages: **Player** (GO, pause, black, cut, cue on air with time left and a bar to jump within the cue, next cue, notes in large type), **Cues** (list or pads: tap a cue to make it the next GO, ▶ plays it right away) and **Settings** (volume, live mode, test pattern, background).

> **Security:** only reachable from the local network. On a shared network, set a **PIN code**. In live mode the remote respects the lock.

### HTTP (Bitfocus Companion)

Turn the HTTP option on, then call (GET request):

```
/go   /pause   /stop   /next   /prev   /cut   /cue/3
/select/3   /seek/10   /seek/-10   /seek/pct/50   /volume/80   /volume/up
/live/toggle   /test/toggle   /bg/toggle   /mute/toggle   /state
/pvseek/0.5   /pvseek/-0.04   /pvseek/pct/50   /pvstart   /pvend
/in   /out   /inout/clear   /cuevol/80   /blackfade/1.5   /section/next   /section/prev
```

`/pvseek` moves the position in the **selected cue**'s timeline (the main window preview), `/in` and `/out` set the in and out points there (like “In here” and “Out here”), `/cuevol` sets the selected cue's volume (0 to 200 %), `/blackfade` the fade-to-black time, `/section` jumps to the next or previous section of the list.

On a Stream Deck: “Website” action with the “GET request in background” option. Moving within a cue, setting in/out points, cue volume or fade-to-black time is refused in live mode; mute still works.

### Companion module and Mirabox N4 Pro

The “Companion” folder of the zip contains the **Point Vidéo** module for Companion 3.4 or later (Modules › Import module), connected to the IP address of the Point Vidéo computer, port 7333. It shows the cue on air, the next cue and the time left. Quit the Mirabox software and enable “Mirabox Stream Dock” in Companion › Surfaces. Presets for the **Mirabox N4 Pro** touch-strip knobs (turn / press):

| Knob | Turn | Press |
|---|---|---|
| Cues | previous / next cue | GO |
| Sections | previous / next section of the list | GO |
| Scrub | ±2 s or ±10 s in the cue on air | pause |
| Frame by frame | ±0.04 s in the cue on air | pause |
| Go to | pick a spot in the cue (white marker) | go there |
| Cue timeline | ±0.5 s in the selected cue | In here |
| Fine timeline | ±1 frame in the selected cue | Out here |
| Master volume | ±2 % | mute (or 100 %) |
| Cue volume | ±2 % on the selected cue | 100 % |
| Fade to black | time ±0.1 s | Black |

On the timeline keys, a bar shows the in point (green), the out point (red) and the position (white). The 10 keys take GO, pause, black, mute, the cues with their names (red on air, green = next GO) and In here, Out here, Clear, go to in or out point. Re-import module **1.1.0** with 3.2.1.

### OSC

For a lighting desk, QLab, TouchOSC…, on the chosen UDP port (8000 by default):

```
/pv/go   /pv/pause   /pv/stop   /pv/next   /pv/prev   /pv/cut   /pv/cue 3
/pv/mute   /pv/pvseek 0.5   /pv/in   /pv/out   /pv/cuevol 80   /pv/blackfade 1.5   /pv/section 1
```

### MIDI

Choose the device, then **learn** a key or button for each action. Option: a Program Change plays the matching cue.

## Video switcher (ATEM, GoStream) {#atem}

Point Vidéo controls a **Blackmagic ATEM** or an **OSEE GoStream** switcher (Duet, Duet 8 ISO, Deck).

1. Settings › Video switcher: tick **Control a video switcher**, choose the type, then the **IP address** (and the **M/E bus** for an ATEM). The GoStream is reached on port 19010, like Companion; Companion and Point Vidéo can be connected at the same time (check it on your switcher before the show).
2. In each cue, **Switcher commands…**: on start and/or at the end, choose the input, the transition (cut, auto transition, preview only), the audio (turn the input audio on, or AFV) and a delay.

The end command is sent when the cue ends, or when you go to Black while it plays. On a GoStream, the inputs offered are inputs 1 to 4, the media players, the colours, colour bars and black; the auto transition uses the type and duration set on the switcher. The light at the bottom of the window is green when the switcher is connected.

## Backup computer {#secours}

Two computers play the same show at the same time: if the main one fails, the backup keeps going.

1. Copy the same show (`.pvshow` file and media) to both computers.
2. On one choose **The main PC**, on the other **The backup PC**, and enter the other computer's IP address.
3. Allow **UDP port 7400** in the firewall.

The backup plays the same thing at the same time and re-syncs by itself. Light at the bottom: **green** = linked, **orange** = different shows, **red** = link lost. **Take over** makes the backup independent.

## Performance and troubleshooting {#perf}

The video on air always takes priority over the control window, the preview and conversions.

| Use | Load |
|---|---|
| H.264 / VP9 | very low (graphics card) |
| Direct 1080p ProRes | ½ to 1 core per stream |
| Direct 4K ProRes | 2 to 4 cores: prefer the H.264 copy |
| Equaliser, compressor | negligible |
| Master monitor | low |
| Mirror on N outputs | each output decodes: load × N |

- While a video plays, the next cue is not preloaded (opening a decoder could make the on-air picture stutter): it preloads as soon as the output is free. Otherwise it starts about 0.2 s after GO. An option in Settings › Advanced preloads anyway.
- The preview shows a still frame with a bar to move through it; **Play preview** loads the real video on demand. The preview is always muted: only the cue on air is heard.

### Before your first show

Rehearse on the control computer with the real projector and all the equipment you will use (ATEM or GoStream switcher, Stream Deck, N4 Pro, MIDI, NDI, backup computer). Run **Check the show**, then switch to **live mode**.
