---
title: BAL · La Boîte A Live user guide
product: BAL
version: 1.7.0
lead: Audio plugin host for live shows: effect racks, snapshots, MIDI / OSC / timecode control, phone remote, sound player, multitrack recording. This guide covers installation, getting started and every feature.
---

## Getting started {#demarrer}

> **English interface:** BAL starts in French. Click **EN · English** at the bottom right (or Réglages › Affichage › Langue) to switch to English instantly, without restarting or cutting the audio.

### What you need

- **Windows 10 or 11** (64-bit) or **macOS**.
- One audio interface (ASIO recommended on Windows), or several.
- Your **VST3** plugins (and **AU** on Mac), if you use any. VST2 is not supported.

### Installing on Windows

1. Run **Installer BAL 1.7.0.exe**. No administrator rights are needed, and ASIO is included.
2. If Windows shows “Windows protected your PC”, click **More info**, then **Run anyway** (the software is not digitally signed).

### Installing on Mac

1. Open the archive and drag **La Boite A Live** into Applications.
2. On first launch: System Settings › Privacy & Security › **Open Anyway**.
3. Allow **microphone access**: macOS asks for it for all audio inputs.

### Demo session

An example session (racks, snapshots, cue list, pads and sounds) is included: on Windows in `Documents\BAL\Exemples\Demo_Concert.bal`, on Mac in the archive.

### Auto-save and automatic resume

BAL restarts **exactly where it was**: racks, plugin settings, mutes, current snapshot, standby cue, displayed tab and rack. This holds even after a crash or a power cut, unsaved changes included.

- Auto-save runs 3 s after every change and every 30 s. It never overwrites your `.bal` file: only the **Save** command does.
- Nothing restarts by itself: the player, the clock and the multitrack stay stopped.
- If you quit choosing “Don't save”, BAL reopens the last saved version.
- **Menu › Revert to saved version** discards the current changes; **Menu › Recover autosave…** reopens the latest auto-save or the one before.

### Preparing without an audio interface

You can prepare a session at home, without the show's audio interface. BAL switches to **preparation mode (no sound card)**: everything stays editable and the planned routing is kept. On site, if inputs or outputs are missing on the connected interface, a banner lists them with the racks that use them.

> **Before any live use:** BAL is young. Run a full technical rehearsal with your own equipment.

## First steps {#prise-en-main}

![The main window: rack list, plugin chain, snapshots and timeline (French interface)](assets/manuels/bal-main.jpg)

1. **Settings › Audio**: choose the driver (ASIO, WASAPI, CoreAudio…) and the audio interface. You can add several engines, one per interface.
2. **Effect racks** tab (Ctrl/Cmd+1): **Add a rack**, choose the engine and channel count, then route inputs and outputs in the rack header.
3. **Add a plugin** (blue / purple gradient button in the rack header, or the “+” box at the end of the chain).
4. Unmute the rack: a new rack is created **muted**, to avoid feedback.
5. **Store** your snapshots on the right, then recall them with PREV / NEXT.

The main window has three views at the top: **Effect racks**, **Audio player** and **Multitrack**. At the bottom: the timeline (automation and cues), MIDI / OSC mappings, performance and the log.

## Racks and plugins {#racks}

### Racks

A rack is a chain of plugins, mono, stereo or up to 8 channels, connected to any inputs and outputs of the interface. Each rack has its input and output gain, a big **MUTE** button and meters.

- The list on the left shows each rack with its latency and CPU load.
- **Inputs from** (rack header): a rack can take its inputs from another engine, i.e. another audio interface (see [Several audio interfaces](#cartes)).
- **Editors** button: opens every plugin window in the chain.
- **Wiring** button: a view of the wires inputs › chain › outputs; drag to connect.
- **Multiple outputs**: one rack channel, even mono, can feed several outputs (checkbox menu in the rack header, or several wires in the Wiring view).

![Wiring view (French interface)](assets/manuels/bal-cablage.jpg)

### Rack and chain presets

Save a whole rack (right-click the rack › **Save as preset**) or a series of plugins (right-click a plugin › **Save as chain preset**), with all their settings, in a `.balrack` file. To recall them: **Add a rack › From a preset**, **Add a plugin › Presets**, or drop a `.balrack` file on the rack. Presets live in `Documents/BAL/Presets`.

### Adding a plugin

1. Select a rack, then **Add a plugin**.
2. Pick from the list: **BAL bank** (the 10 included plugins) or your plugins sorted by manufacturer.
3. To see your VST3 / AU the first time: **Menu › Plugins: scan / manage › Scan**. Scanning runs in a separate process: a plugin that crashes during the scan is simply set aside.

The plugin is added at the end of the chain. Drag its title to reorder; the ▾ menu inserts it before another, hot-swaps it (no dropout) or removes it. The cross removes it, with confirmation.

### On each plugin

- **BYP** (bypass), **MUTE**, **SOLO**.
- **Input gain**, **output gain** and **dry / wet** mix. Double-click = 0 dB.
- **Editor**: opens the plugin interface. Drag the right edge of a plugin to **embed its editor** in the rack.
- ▾ menu: mono / stereo mode, routing, parameters, sandbox.

![Editor embedded in the rack (French interface)](assets/manuels/bal-editeur-integre.jpg)

### Mono, stereo and routing

BAL negotiates the format with each plugin automatically: a mono plugin in a stereo rack becomes 2 linked instances (dual mono, synced settings), a stereo plugin in a mono rack gets the input duplicated. You can force Stereo or Dual mono.

**Per-plugin routing** (▾ menu) chooses which rack channels feed the plugin and where its outputs go; an unrouted channel stays dry.

### Parallel processing and latency

- Right-click a plugin › **Parallel processing** › Branch A, B, C or D.
- **Comp.** button: latency compensation (off by default) for parallel branches and dry / wet.

### Sandbox: crash protection

By default, plugins run directly inside BAL (minimum latency and CPU). For an unreliable third-party plugin, turn on the **sandbox**: right-click the plugin › Sandbox (or Settings › Plugins for the default).

A sandboxed plugin runs in its own process. **If it crashes, hangs or takes too long, its slot passes the dry signal instantly**: the audio never stops. The plugin is restarted and its state restored automatically (about 0.3 s). After 5 crashes in one minute, it stays disabled. The sandbox costs a little CPU and latency.

## The BAL plugin bank {#banque}

Ten included plugins, zero latency unless stated.

![A few plugins from the BAL bank (French interface)](assets/manuels/bal-plugins-1.jpg)

| Plugin | Role |
|---|---|
| **EQ8** | 8-band parametric EQ: bell, shelves, high / low cut 12 to 48 dB/oct, notch, band-pass. Draggable points on the curve, double-click to add a band, spectrum analyser. |
| **DynEQ4** | 4-band dynamic EQ: threshold, ratio, ±24 dB range, above / below modes, spectrum analyser. |
| **Comp** | Compressor: soft knee, peak or RMS, sidechain high-pass, auto makeup, parallel mix, stereo link. |
| **MultiComp** | 4-band compressor, perfectly flat sum, solo / bypass per band. |
| **DeEsser** | Split-band or wide-band de-esser, listen to the detection. |
| **Gate** | Noise gate: threshold, range, hysteresis, hold, key filters, key listen. |
| **AntiLarsen** | Detects feedback and places narrow notches that deepen progressively; freeze, optional release. |
| **DeFeed** | Wide-band feedback and resonance suppressor, from 100 Hz to 16 kHz: 12 ms reaction, sustained notes with vibrato are left alone. About 5 ms latency, or zero-latency **Notches** mode. |
| **Exciter** | Adds harmonics to the high end (3 samples of latency). |
| **BusComp** | Stepped “glue” bus compressor, auto release, needle meter. |

> **DeFeed** is an original algorithm from the same family as commercial feedback suppressors, not a copy: test it and tune it on your system.

## LIVE mode {#live}

The **padlock** in the top bar locks editing during the show: click to lock, **hold for 1 s** to unlock (shortcut Ctrl/Cmd+L).

- Everything stays playable: GO, pads, snapshots, MIDI / OSC, multitrack, MUTE and BYPASS, rack volumes.
- Editing is blocked, and a message appears if you try. Plugin windows become read-only.
- If BAL was closed while locked, it restarts in LIVE mode.

## Snapshots {#snapshots}

A snapshot stores the state of the racks and plugins.

- **Store** (Ctrl/Cmd+T), **Update**, **Recall**, **Rename**, reorder.
- Recall with or without the **full plugin state** (checkbox).
- Each snapshot can carry a **note** (“Switch to lead vocal 2”), shown large on recall.
- **PREV / NEXT** navigation (← / →, Page↑ / Page↓). Right-click these buttons to assign them to a MIDI footswitch.
- A MIDI **Program Change** n recalls snapshot n; also via OSC and timecode cues.

## MIDI and OSC control {#midi-osc}

### Learn

Right-click any button or knob (bypass, mute, solo, gains, mix, plugin parameter, snapshots, transport) › **MIDI / OSC Learn**, then move a controller (CC, note toggle, pitch bend) or send an OSC message. Esc cancels a learn.

“Learn: last touched control” (a plugin's Parameters window): touch a control in the plugin's interface, and BAL finds it.

BAL sends state feedback (LEDs, motorised faders) to a MIDI output and / or an OSC host.

### OSC addresses (port 9000)

Numbers start at 1.

```
/bal/snapshot/recall <n | "name">   /bal/snapshot/next   /bal/snapshot/prev
/bal/rack/<r>/mute <0|1>   /bal/rack/<r>/ingain <dB>   /bal/rack/<r>/outgain <dB>
/bal/rack/<r>/slot/<s>/bypass|mute|solo <0|1>   /bal/rack/<r>/slot/<s>/mix <0..1>
/bal/rack/<r>/slot/<s>/ingain|outgain <dB>   /bal/rack/<r>/slot/<s>/param/<p> <0..1>
/bal/cue/go   /bal/cue/stop   /bal/cue/<n>/go   /bal/pad/<n>
/bal/transport/play   /bal/transport/stop   /bal/transport/locate "hh:mm:ss:ff"
```

## Timecode, automation and cues {#timecode}

### Timecode sources

Click the timecode display to choose:

- **LTC**, decoded on any audio input (24, 25, 29.97 or 30 fps, detected automatically);
- **MTC** (MIDI);
- the **internal clock** (space bar = play / stop, outside the Player tab).

If the signal is lost, BAL freewheels for an adjustable time, then holds the position: no cue is retriggered. A show start offset can be set.

### Automation

Any parameter of any plugin, as well as gains and bypass, can be automated. Use the timeline's **+ Automation** button (Rack › Plugin › Parameter), or **+ Last touched** for the last control you moved. Then:

- **with the mouse** in the timeline: click = point, drag = move, double-click = delete; the value shows under the mouse;
- **by recording** (REC automation) moves made in BAL, in the plugins' own interfaces, via MIDI or OSC, while timecode runs.

The operator always keeps control of a setting they touch. Selection tool (or Shift + drag), snap grid, Copy / Cut / Paste / Delete (Ctrl/Cmd + C / X / V, Del, Ctrl/Cmd+D to duplicate).

### Cues

**+ Cue** places the selected snapshot at the current position: it is recalled when timecode passes that point (moving forwards only).

## Audio player: cue list and pads {#lecteur}

![The audio player: cue list, inspector and 16 pads (French interface)](assets/manuels/bal-player.jpg)

**Audio player** tab (Ctrl/Cmd+2). **Add sounds**, or drag your files (WAV, AIFF, FLAC, MP3, OGG) into the list.

### Cue list

- **GO** (space bar) plays the standby cue, then moves to the next one. **STOP ALL** (Esc) stops everything with a 1 s fade.
- Each cue has its **output** (stereo pair or mono output, on the engine of your choice), volume, fade in and out, loop and follow action: **auto-continue** (starts with the next one) or **auto-follow** (the next one starts at the end).
- A cue can also recall a snapshot on GO, and has its own colour.
- Each cue can carry a **note** (“Wait for the stage manager's cue”), shown large when it is in standby and on GO. The “Next” line shows the following cue.
- Instant start: the beginning of every sound is kept in memory.

### Inspector

A click on a cue opens it in the inspector; double-click or Enter puts it in standby.

- The **waveform** shows the **E** (in) and **S** (out) markers: drag them to play only part of the sound. Double-click or “Whole file” to go back to the whole file.
- **EQ · Comp**: 3-band EQ, high-pass and compressor per cue.
- **Assign**: trigger the cue from a keyboard key, MIDI or OSC.

### 16 pads

Click to play; right-click › **Pad settings**. Three modes: **toggle** (press = play / stop), **one-shot** or **retrigger**. Each pad has its own MIDI / OSC learn, handy with a controller's pads.

**Separate window** opens the player in its own window (on a second screen); close it to dock it again.

### Cue list as a spreadsheet

The player's **CSV** button exports and imports the cue list as a spreadsheet (Excel, LibreOffice, Google Sheets):

- **Export the cue list (CSV)**;
- **Import: replace the cue list**, or **Import: append at the end**;
- **Create an empty template to fill in**, to prepare the cue list in a spreadsheet and import it afterwards.

The file needs at least a Name or File column.

## Phone or tablet remote {#telecommande}

A phone or tablet on the same Wi-Fi controls BAL from its browser, with no app to install.

1. **Menu › Remote (phone / tablet)…**, then **Enable the remote (phone / tablet)**.
2. On the phone, open the address shown (port 8080 by default), or scan the **QR code** with the camera.
3. Tip: “Add to Home Screen” turns it into a real full-screen app.

Four pages: **Player** (GO, STOP, cue list), **Pads**, **Snapshots** and **Racks** (MUTE). Cue and snapshot notes are shown large. BAL's window shows the connected devices.

> **Security:** the remote is only reachable on the local network. On a shared network (public, festival), set a **PIN code**. Unmuting a rack from the remote asks for confirmation.

## Multitrack: virtual sound check {#multipiste}

![The Multitrack tab (BAL 1.5, French interface)](assets/manuels/bal-multipiste.jpg)

**Multitrack** tab (Ctrl/Cmd+3): record the band during sound check or the show, then send the tracks back to the console to do the sound check without the musicians.

1. Choose the **engine** (the band's audio interface), the **number of tracks** (1 to 64) and the **format** (24-bit or 32-bit float WAV).
2. For each track: its **name** (Kick, Bass DI, Lead vocal…), the interface **input** to record, and the **output** used for playback. The name is written into each WAV file: it shows up in Reaper, Pro Tools, Audition…
3. **Arm** the tracks (each track's REC button), name the take if you like, then **REC**. Each take is a dated folder in `Documents/BAL/Multipistes` (“Folder” button to change it).
4. **Virtual sound check**: choose the take in “Take to play back”, then **PLAY**: each track goes out on its interface output, to the console. Mute / Solo per track.
5. **Take timeline**: waveform, click to move, drag in the lower half to select a section then **LOOP**. **Markers**: button or M key, double-click to rename, right-click to delete, Alt+arrows to jump to the previous / next. Markers and loop are saved with the take.

Shortcuts: Ctrl/Cmd+Alt+R record / stop, Ctrl/Cmd+Alt+P or Space (in the tab) play / stop.

## Several audio interfaces {#cartes}

Each **engine** opens its own audio interface and driver (ASIO, WASAPI, DirectSound on Windows; CoreAudio on Mac). Each rack belongs to an engine.

Two interfaces never have exactly the same clock. BAL links engines with a **clock bridge** that corrects the drift continuously, with no clicks or dropouts, even between 44.1 and 48 kHz. A rack can therefore take its inputs from one interface and output to another (rack header › **Inputs from**).

If an engine has its input and output on two different devices, the alert banner offers **Synchronise**: BAL splits it into two engines linked by this bridge.

> **ASIO:** most ASIO drivers only allow one device open at a time.

## Performance and monitoring {#perf}

![Performance summary at the bottom of the window (French interface)](assets/manuels/bal-perf.jpg)

- **For each chain**: chain latency, total input › output latency and CPU load, in the rack list, the rack header and the **Performance** tab.
- **For each plugin**: latency and CPU load on its strip.
- **Per engine and overall**, with a permanent summary at the bottom of the window.

### Audio engine alerts

- Flashing **red** banner: an interface is disconnected or not responding. BAL tries to reopen it every 2 s.
- **Orange** banner: unstable engine (dropouts in the last 10 seconds, or CPU above 90 %).
- The banner's **Audio settings** button opens the interface selection directly.

## Display and shortcuts {#affichage}

Settings › Display: interface size, text size, language (French / English), and **Daylight** (light) mode for daylight shows.

![Daylight mode (French interface)](assets/manuels/bal-daylight.jpg)

Every shortcut can be changed in Settings › Shortcuts. By default:

| Shortcut | Action |
|---|---|
| Ctrl/Cmd+S · Ctrl/Cmd+O | Save · open |
| Ctrl/Cmd+T | Store a snapshot |
| Ctrl/Cmd+L | LIVE mode (lock) |
| → / Page↓ · ← / Page↑ | Next · previous snapshot |
| Ctrl/Cmd+1 · 2 · 3 | Effect racks · Audio player · Multitrack |
| Ctrl/Cmd+M | Mute the displayed rack |
| Ctrl/Cmd+E | Open all editors |
| Ctrl/Cmd+W | Wiring view |
| Ctrl/Cmd+Shift+R | Add a rack |
| Ctrl/Cmd+Shift+L | Light / dark mode |
| Space (Player) | GO |
| Esc (Player) | Stop all (1 s fade) |
| Space (elsewhere) | Play / stop the internal clock |
| Esc (elsewhere) | Cancel a learn |

## Known limitations {#limites}

- No **VST2** (Steinberg no longer distributes its kit); VST3, AU (Mac) and LV2 are supported.
- No latency compensation **between** racks: each rack is an independent chain.
- Sandboxed plugins: their editor window belongs to the sandbox process.
- The Windows and Mac versions have not yet been proven on stage: run a full technical rehearsal before any live use.

