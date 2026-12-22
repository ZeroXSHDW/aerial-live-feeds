<div align="center">

# Aerial Live Feeds

**70 Curated 24/7 YouTube Live Streams & Automated Playlist Sync for macOS [Aerial.app](https://aerialscreensaver.github.io/)**

Built & maintained by **[ZeroDev LLC](https://zerodevllc.com)**

[![ZeroDev LLC](https://img.shields.io/badge/ZeroDev_LLC-zerodevllc.com-0A66C2?style=for-the-badge)](https://zerodevllc.com)
[![Streams](https://img.shields.io/badge/Live_Streams-70_Active-EF4444?style=for-the-badge)](feeds.json)
[![macOS](https://img.shields.io/badge/macOS-Aerial_v4.2+-000000?style=for-the-badge&logo=apple)](https://aerialscreensaver.github.io/)
[![Python](https://img.shields.io/badge/Python-3.9+_Stdlib-3776AB?style=for-the-badge&logo=python&logoColor=white)](sync_aerial_feeds.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

</div>

---

## Featured Visual Showcase

<table>
  <tr>
    <td align="center"><a href="https://www.youtube.com/watch?v=IUp9myU888w"><img src="https://i.ytimg.com/vi/IUp9myU888w/mqdefault.jpg" width="260" /><br/><b>Global Cyber Threat Map</b></a></td>
    <td align="center"><a href="https://www.youtube.com/watch?v=fO9e9jnhYK8"><img src="https://i.ytimg.com/vi/fO9e9jnhYK8/mqdefault.jpg" width="260" /><br/><b>ISS 4K Earth Live (Sen)</b></a></td>
    <td align="center"><a href="https://www.youtube.com/watch?v=fy2LtxV16Bs"><img src="https://i.ytimg.com/vi/fy2LtxV16Bs/mqdefault.jpg" width="260" /><br/><b>Dark Hacker Terminal</b></a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://www.youtube.com/watch?v=3Qt8xjMb86Y"><img src="https://i.ytimg.com/vi/3Qt8xjMb86Y/mqdefault.jpg" width="260" /><br/><b>Medieval Fantasy Ambience</b></a></td>
    <td align="center"><a href="https://www.youtube.com/watch?v=PVDoQoF9_O4"><img src="https://i.ytimg.com/vi/PVDoQoF9_O4/mqdefault.jpg" width="260" /><br/><b>1940s Vintage Noir Jazz</b></a></td>
    <td align="center"><a href="https://www.youtube.com/watch?v=AkZuqGvcLME"><img src="https://i.ytimg.com/vi/AkZuqGvcLME/mqdefault.jpg" width="260" /><br/><b>Anjunadeep Deep House</b></a></td>
  </tr>
</table>

---

## Time-Period & Mood Matrix

| Era / Timezone | Vibe & Purpose | Sample Streams |
| --- | --- | --- |
| **Medieval & Classical (1700s–1800s)** | Acoustic focus, reading, deep architectural thinking | Medieval Fantasy, Mozart/Chopin/Bach Fireplace |
| **1940s Noir & 1950s–60s Lounge** | Warm vinyl crackle, late-night unwind, rainy jazz | 1940s Noir Jazz, Snowy Café, Seaport Jazz |
| **1980s Retro & 1990s–2000s Electronic** | High-flow coding, outrun, liquid DnB, progressive trance | 1987 Terminal, Nightride FM, Liquid DnB, Trance |
| **Modern World Clocks (GMT → JST)** | Live sunlight/night cycle across global cities | Dublin, Zurich, Namibia, Himalayas, Seoul, Tokyo, NYC, LAX |
| **Future, Cyber & Orbital Space** | SOC aesthetic, threat maps, 4K Earth from orbit | Global Cyber Threat Map, Dark Terminal, Sen 4K ISS, Starbase |

---

## Overview

`aerial-live-feeds` turns **[Aerial.app](https://aerialscreensaver.github.io/)** on macOS into a live 4K ambient command center—built for both **deep technical work** and **pure relaxation**.

`sync_aerial_feeds.py` automatically:
1. Verifies streams are live via `yt-dlp` (`--verify`).
2. Adds missing feeds natively through Aerial's **Video Library → Live Feeds** sheet so Aerial resolves HLS `.m3u8` URLs and caches thumbnails.
3. Generates and syncs **4 dedicated 1-click playlists** under **MY PLAYLISTS**:
   - **`Cybersecurity & Focus (Live)`** — Cyber threat maps, terminals, synthwave/DnB/trance/deep house coding stations, SpaceX & ISS.
   - **`Relaxation & 4K Nature (Live)`** — ISS 4K Earth, fireplaces, rain cabins, ocean waves, jazz cafés, wildlife & world cams.
   - **`Time-Travel & World Clocks (Live)`** — Historical-era streams (Medieval, Classical, 1940s Noir, 1950s–60s Lounge, 1980s–2000s) + live global timezone cams.
   - **`All Live Feeds (24/7)`** — All **70** live streams in one 100%-live rotation.
4. Tunes `/Users/Shared/Aerial/screensaver.json` (`saverAdvanceAtLaunch: true`, `intVideoFormat: 5` for 4K HDR, `sourcesEnabled["Live Feeds"]: true`).

## How It Works

```mermaid
flowchart LR
    A["feeds.json (70 Streams)"] --> B["sync_aerial_feeds.py"]
    B -->|"--verify (optional)"| C["yt-dlp (.m3u8 check)"]
    B -->|"osascript UI"| D["Aerial.app Live Feeds"]
    D -->|"resolves & thumbs"| E["/Users/Shared/Aerial/Sources/Live Feeds/entries.json"]
    B -->|"writes manifests"| F["/Users/Shared/Aerial/Playlists/ (4 Playlists)"]
    B -->|"tunes 4K & advance"| G["/Users/Shared/Aerial/screensaver.json"]
```

## Prerequisites

- **macOS** with **[Aerial.app](https://aerialscreensaver.github.io/)** v4.2+ (`/Applications/Aerial.app`)
- **`yt-dlp`** & **`ffmpeg`**:
  ```bash
  brew install yt-dlp ffmpeg
  ```
- **Python 3.9+** (zero external `pip` dependencies)
- **Accessibility permission** for your terminal app (System Settings → Privacy & Security → Accessibility).

## Quick Start

```bash
git clone https://github.com/ZeroXSHDW/aerial-live-feeds.git
cd aerial-live-feeds

# 1. Check current Aerial Live Feeds status
python3 sync_aerial_feeds.py --status

# 2. Preview what will be added
python3 sync_aerial_feeds.py --dry-run

# 3. Verify streams are live, add missing ones, build playlists & restart Aerial.app
python3 sync_aerial_feeds.py --verify
```

### CLI Options

| Flag | Description |
| --- | --- |
| `--category all\|cybersecurity\|relaxation` | Sync only a specific category (default: `all`) |
| `--verify` | Check each missing stream with `yt-dlp` before adding |
| `--refresh` | Parallel-refresh all 70 HLS `.m3u8` URLs via `yt-dlp` |
| `--config-only` | Apply playlists, `timeOfDay`, and all Aerial settings without UI automation |
| `--dry-run` | Preview feeds to add without modifying `Aerial.app` |
| `--status` | Print installed Live Feeds count and playlist sizes |
| `--mute` / `--unmute` | Mute or unmute `Aerial.app` screensaver audio |
| `--no-restart` | Skip restarting `Aerial.app` after updating playlists |

---

## Complete 70-Stream Directory (`feeds.json`)

| Preview | Stream | Category | Era / Timezone | Link |
| --- | --- | --- | --- | --- |
| <img src="https://i.ytimg.com/vi/IUp9myU888w/mqdefault.jpg" width="160" alt="Global Cyber Threat Map (24/7 Live)" /> | **Global Cyber Threat Map (24/7 Live)** | `Cybersecurity` | Future / Cyber | [Watch](https://www.youtube.com/watch?v=IUp9myU888w) |
| <img src="https://i.ytimg.com/vi/fy2LtxV16Bs/mqdefault.jpg" width="160" alt="Dark Hacker Terminal — Cyberpunk (24/7)" /> | **Dark Hacker Terminal — Cyberpunk (24/7)** | `Cybersecurity` | Future / Cyber | [Watch](https://www.youtube.com/watch?v=fy2LtxV16Bs) |
| <img src="https://i.ytimg.com/vi/gopYmb38DgM/mqdefault.jpg" width="160" alt="Terminal 1987 — Synthwave Dev (24/7)" /> | **Terminal 1987 — Synthwave Dev (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=gopYmb38DgM) |
| <img src="https://i.ytimg.com/vi/4xDzrJKXOOY/mqdefault.jpg" width="160" alt="Lofi Girl — Synthwave Radio (24/7)" /> | **Lofi Girl — Synthwave Radio (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=4xDzrJKXOOY) |
| <img src="https://i.ytimg.com/vi/UedTcufyrHc/mqdefault.jpg" width="160" alt="Nightride FM — ChillSynth Outrun (24/7)" /> | **Nightride FM — ChillSynth Outrun (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=UedTcufyrHc) |
| <img src="https://i.ytimg.com/vi/UjlMEqTu2KI/mqdefault.jpg" width="160" alt="Nightride FM — Synthwave Radio (24/7)" /> | **Nightride FM — Synthwave Radio (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=UjlMEqTu2KI) |
| <img src="https://i.ytimg.com/vi/YgU261Zlkco/mqdefault.jpg" width="160" alt="Cyberpunk 2077 Radio 24/7 (NightmareOwl)" /> | **Cyberpunk 2077 Radio 24/7 (NightmareOwl)** | `Cybersecurity` | Future / Cyber | [Watch](https://www.youtube.com/watch?v=YgU261Zlkco) |
| <img src="https://i.ytimg.com/vi/MPTBXm5Qhxk/mqdefault.jpg" width="160" alt="AI DJ Radio — Quantum-Powered (24/7)" /> | **AI DJ Radio — Quantum-Powered (24/7)** | `Cybersecurity` | Future / Cyber | [Watch](https://www.youtube.com/watch?v=MPTBXm5Qhxk) |
| <img src="https://i.ytimg.com/vi/Gq9k64DDRCc/mqdefault.jpg" width="160" alt="Dark Ambient Radio — 432Hz Deep Focus (24/7)" /> | **Dark Ambient Radio — 432Hz Deep Focus (24/7)** | `Cybersecurity` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=Gq9k64DDRCc) |
| <img src="https://i.ytimg.com/vi/rFZHOHl-L8A/mqdefault.jpg" width="160" alt="Lofi Girl — Beats to Relax/Study (24/7)" /> | **Lofi Girl — Beats to Relax/Study (24/7)** | `Cybersecurity` | Modern (PST) | [Watch](https://www.youtube.com/watch?v=rFZHOHl-L8A) |
| <img src="https://i.ytimg.com/vi/mhJRzQsLZGg/mqdefault.jpg" width="160" alt="SpaceX Starbase Live — Boca Chica (24/7)" /> | **SpaceX Starbase Live — Boca Chica (24/7)** | `Cybersecurity` | Space / Orbital | [Watch](https://www.youtube.com/watch?v=mhJRzQsLZGg) |
| <img src="https://i.ytimg.com/vi/fO9e9jnhYK8/mqdefault.jpg" width="160" alt="ISS 4K Earth Live (Sen)" /> | **ISS 4K Earth Live (Sen)** | `Both` | Space / Orbital | [Watch](https://www.youtube.com/watch?v=fO9e9jnhYK8) |
| <img src="https://i.ytimg.com/vi/1NnJYU17ulc/mqdefault.jpg" width="160" alt="NASA Official ISS Earth Views (24/7)" /> | **NASA Official ISS Earth Views (24/7)** | `Relaxation` | Space / Orbital | [Watch](https://www.youtube.com/watch?v=1NnJYU17ulc) |
| <img src="https://i.ytimg.com/vi/aeN0kuZ3bn0/mqdefault.jpg" width="160" alt="Cozy Fireplace 4K — No Ads (24/7)" /> | **Cozy Fireplace 4K — No Ads (24/7)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=aeN0kuZ3bn0) |
| <img src="https://i.ytimg.com/vi/_k-5U7IeK8g/mqdefault.jpg" width="160" alt="Tokyo Bay 4K Live Cam + Jazz (24/7)" /> | **Tokyo Bay 4K Live Cam + Jazz (24/7)** | `Relaxation` | 1950s–60s Lounge | [Watch](https://www.youtube.com/watch?v=_k-5U7IeK8g) |
| <img src="https://i.ytimg.com/vi/nd_ildQK6wc/mqdefault.jpg" width="160" alt="Peaceful 4K Aquarium Reef (24/7)" /> | **Peaceful 4K Aquarium Reef (24/7)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=nd_ildQK6wc) |
| <img src="https://i.ytimg.com/vi/qpI4A3nlfhQ/mqdefault.jpg" width="160" alt="Mount Everest & Himalayas 4K Live (24/7)" /> | **Mount Everest & Himalayas 4K Live (24/7)** | `Relaxation` | Modern (NPT) | [Watch](https://www.youtube.com/watch?v=qpI4A3nlfhQ) |
| <img src="https://i.ytimg.com/vi/xA7txncoo6o/mqdefault.jpg" width="160" alt="Seychelles Ocean Sunset 4K — No Ads (24/7)" /> | **Seychelles Ocean Sunset 4K — No Ads (24/7)** | `Relaxation` | Modern (SCT) | [Watch](https://www.youtube.com/watch?v=xA7txncoo6o) |
| <img src="https://i.ytimg.com/vi/Ws_JnyBcccQ/mqdefault.jpg" width="160" alt="BBC Earth — 4K Nature & Wildlife (24/7)" /> | **BBC Earth — 4K Nature & Wildlife (24/7)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=Ws_JnyBcccQ) |
| <img src="https://i.ytimg.com/vi/ydYDqZQpim8/mqdefault.jpg" width="160" alt="Namibia Desert Wildlife Cam (24/7 Live)" /> | **Namibia Desert Wildlife Cam (24/7 Live)** | `Relaxation` | Modern (CAT) | [Watch](https://www.youtube.com/watch?v=ydYDqZQpim8) |
| <img src="https://i.ytimg.com/vi/EO_1LWqsCNE/mqdefault.jpg" width="160" alt="Venice Beach Los Angeles Live Cam (24/7)" /> | **Venice Beach Los Angeles Live Cam (24/7)** | `Relaxation` | Modern (PST) | [Watch](https://www.youtube.com/watch?v=EO_1LWqsCNE) |
| <img src="https://i.ytimg.com/vi/y-kJZZvi8Gg/mqdefault.jpg" width="160" alt="Big Bear Bald Eagle Nest Cam (24/7 Live)" /> | **Big Bear Bald Eagle Nest Cam (24/7 Live)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=y-kJZZvi8Gg) |
| <img src="https://i.ytimg.com/vi/PpEJ-O_EvaQ/mqdefault.jpg" width="160" alt="NeonSystem — Cyberpunk Synthwave (24/7)" /> | **NeonSystem — Cyberpunk Synthwave (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=PpEJ-O_EvaQ) |
| <img src="https://i.ytimg.com/vi/mQahxfypquE/mqdefault.jpg" width="160" alt="Neoncore FM — Cyberpunk Coding (24/7)" /> | **Neoncore FM — Cyberpunk Coding (24/7)** | `Cybersecurity` | Future / Cyber | [Watch](https://www.youtube.com/watch?v=mQahxfypquE) |
| <img src="https://i.ytimg.com/vi/ZFHPkxq3_Fc/mqdefault.jpg" width="160" alt="PURPLEMALL — Vaporwave Radio (24/7)" /> | **PURPLEMALL — Vaporwave Radio (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=ZFHPkxq3_Fc) |
| <img src="https://i.ytimg.com/vi/JKYmXKQ0fXw/mqdefault.jpg" width="160" alt="4K Space Ambient Cosmic Live (24/7)" /> | **4K Space Ambient Cosmic Live (24/7)** | `Both` | Space / Orbital | [Watch](https://www.youtube.com/watch?v=JKYmXKQ0fXw) |
| <img src="https://i.ytimg.com/vi/3vXaJ3J1IDQ/mqdefault.jpg" width="160" alt="Forest Cabin Rain at Night — No Ads (24/7)" /> | **Forest Cabin Rain at Night — No Ads (24/7)** | `Relaxation` | Modern (PST) | [Watch](https://www.youtube.com/watch?v=3vXaJ3J1IDQ) |
| <img src="https://i.ytimg.com/vi/lF2Y2DgeL6o/mqdefault.jpg" width="160" alt="Forest Thunderstorm & Rain (24/7)" /> | **Forest Thunderstorm & Rain (24/7)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=lF2Y2DgeL6o) |
| <img src="https://i.ytimg.com/vi/H0ni4uGyzto/mqdefault.jpg" width="160" alt="Lake Zurich & Swiss Alps Webcam (24/7)" /> | **Lake Zurich & Swiss Alps Webcam (24/7)** | `Relaxation` | Space / Orbital | [Watch](https://www.youtube.com/watch?v=H0ni4uGyzto) |
| <img src="https://i.ytimg.com/vi/F0GOOP82094/mqdefault.jpg" width="160" alt="Wildlife in the Forest — Live (24/7)" /> | **Wildlife in the Forest — Live (24/7)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=F0GOOP82094) |
| <img src="https://i.ytimg.com/vi/7IMFZwPiEr4/mqdefault.jpg" width="160" alt="Electric Horizon — Techno for Coding (24/7)" /> | **Electric Horizon — Techno for Coding (24/7)** | `Cybersecurity` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=7IMFZwPiEr4) |
| <img src="https://i.ytimg.com/vi/n4I0d44oBEs/mqdefault.jpg" width="160" alt="LAX Runways 24L/24R Live + ATC (24/7)" /> | **LAX Runways 24L/24R Live + ATC (24/7)** | `Cybersecurity` | Modern (PST) | [Watch](https://www.youtube.com/watch?v=n4I0d44oBEs) |
| <img src="https://i.ytimg.com/vi/_TI9M4BcT5E/mqdefault.jpg" width="160" alt="Deep Space Sleep Radio — Cosmic (24/7)" /> | **Deep Space Sleep Radio — Cosmic (24/7)** | `Both` | Space / Orbital | [Watch](https://www.youtube.com/watch?v=_TI9M4BcT5E) |
| <img src="https://i.ytimg.com/vi/MLjP00bGcLg/mqdefault.jpg" width="160" alt="Deep Space Voyage — Ambient (24/7)" /> | **Deep Space Voyage — Ambient (24/7)** | `Both` | Space / Orbital | [Watch](https://www.youtube.com/watch?v=MLjP00bGcLg) |
| <img src="https://i.ytimg.com/vi/DSGyEsJ17cI/mqdefault.jpg" width="160" alt="Rainy Jazz & Bossa Nova Radio (24/7)" /> | **Rainy Jazz & Bossa Nova Radio (24/7)** | `Relaxation` | 1950s–60s Lounge | [Watch](https://www.youtube.com/watch?v=DSGyEsJ17cI) |
| <img src="https://i.ytimg.com/vi/Dx5qFachd3A/mqdefault.jpg" width="160" alt="Relaxing Jazz Piano Radio (24/7)" /> | **Relaxing Jazz Piano Radio (24/7)** | `Relaxation` | 1950s–60s Lounge | [Watch](https://www.youtube.com/watch?v=Dx5qFachd3A) |
| <img src="https://i.ytimg.com/vi/LTFEmIIOvNQ/mqdefault.jpg" width="160" alt="Calm Cafe Jazz — Winter Coffee Shop (24/7)" /> | **Calm Cafe Jazz — Winter Coffee Shop (24/7)** | `Relaxation` | 1950s–60s Lounge | [Watch](https://www.youtube.com/watch?v=LTFEmIIOvNQ) |
| <img src="https://i.ytimg.com/vi/jL6x2Bfqdak/mqdefault.jpg" width="160" alt="Japan Live Cameras + Smooth Jazz (24/7)" /> | **Japan Live Cameras + Smooth Jazz (24/7)** | `Relaxation` | 1950s–60s Lounge | [Watch](https://www.youtube.com/watch?v=jL6x2Bfqdak) |
| <img src="https://i.ytimg.com/vi/jLm26eRhrWg/mqdefault.jpg" width="160" alt="Japan Now — 24/7 Live Cameras" /> | **Japan Now — 24/7 Live Cameras** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=jLm26eRhrWg) |
| <img src="https://i.ytimg.com/vi/Thtj8Ht7Z_c/mqdefault.jpg" width="160" alt="Seychelles Wild Beach & Waves 4K (24/7)" /> | **Seychelles Wild Beach & Waves 4K (24/7)** | `Relaxation` | Modern (SCT) | [Watch](https://www.youtube.com/watch?v=Thtj8Ht7Z_c) |
| <img src="https://i.ytimg.com/vi/H1BedUAB_18/mqdefault.jpg" width="160" alt="DEEP WORK — Rainy Window Desk (24/7)" /> | **DEEP WORK — Rainy Window Desk (24/7)** | `Cybersecurity` | Future / Cyber | [Watch](https://www.youtube.com/watch?v=H1BedUAB_18) |
| <img src="https://i.ytimg.com/vi/2FeJAWZK7jA/mqdefault.jpg" width="160" alt="CRT Nightshift — Cyberpunk Coding (24/7)" /> | **CRT Nightshift — Cyberpunk Coding (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=2FeJAWZK7jA) |
| <img src="https://i.ytimg.com/vi/PNyP6BMs4Nc/mqdefault.jpg" width="160" alt="SYNTHETICA — AI Synthwave Radio (24/7)" /> | **SYNTHETICA — AI Synthwave Radio (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=PNyP6BMs4Nc) |
| <img src="https://i.ytimg.com/vi/kLa2uXF-s0Y/mqdefault.jpg" width="160" alt="Miami Nights 1986 — Dreamwave (24/7)" /> | **Miami Nights 1986 — Dreamwave (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=kLa2uXF-s0Y) |
| <img src="https://i.ytimg.com/vi/KJRZ71WxxiU/mqdefault.jpg" width="160" alt="SunoWave — Smooth Retrowave (24/7)" /> | **SunoWave — Smooth Retrowave (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=KJRZ71WxxiU) |
| <img src="https://i.ytimg.com/vi/2IQmpCXbOmM/mqdefault.jpg" width="160" alt="SXM Airport Maho Beach Live (24/7)" /> | **SXM Airport Maho Beach Live (24/7)** | `Cybersecurity` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=2IQmpCXbOmM) |
| <img src="https://i.ytimg.com/vi/3nyPER2kzqk/mqdefault.jpg" width="160" alt="EarthCam Live: Dublin, Ireland (24/7)" /> | **EarthCam Live: Dublin, Ireland (24/7)** | `Relaxation` | Modern (GMT) | [Watch](https://www.youtube.com/watch?v=3nyPER2kzqk) |
| <img src="https://i.ytimg.com/vi/cjsZyFd955U/mqdefault.jpg" width="160" alt="FOBOS Fireplace 4K — No Ads (24/7)" /> | **FOBOS Fireplace 4K — No Ads (24/7)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=cjsZyFd955U) |
| <img src="https://i.ytimg.com/vi/mPLHONZEXqU/mqdefault.jpg" width="160" alt="Nereus Ocean Waves 4K Live (24/7)" /> | **Nereus Ocean Waves 4K Live (24/7)** | `Relaxation` | Modern (PST) | [Watch](https://www.youtube.com/watch?v=mPLHONZEXqU) |
| <img src="https://i.ytimg.com/vi/JD-kMIpDfnY/mqdefault.jpg" width="160" alt="Lofi Girl — Beats to Sleep/Chill (24/7)" /> | **Lofi Girl — Beats to Sleep/Chill (24/7)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=JD-kMIpDfnY) |
| <img src="https://i.ytimg.com/vi/PVDoQoF9_O4/mqdefault.jpg" width="160" alt="1940s Vintage Noir Jazz & Vinyl (24/7)" /> | **1940s Vintage Noir Jazz & Vinyl (24/7)** | `Both` | 1940s Noir | [Watch](https://www.youtube.com/watch?v=PVDoQoF9_O4) |
| <img src="https://i.ytimg.com/vi/y6TZHLAzg5o/mqdefault.jpg" width="160" alt="Classical Piano & Fireplace (24/7)" /> | **Classical Piano & Fireplace (24/7)** | `Both` | Classical (1700s–1800s) | [Watch](https://www.youtube.com/watch?v=y6TZHLAzg5o) |
| <img src="https://i.ytimg.com/vi/XpE7NJ_mK50/mqdefault.jpg" width="160" alt="Classical Piano & Violin — Focus (24/7)" /> | **Classical Piano & Violin — Focus (24/7)** | `Both` | Classical (1700s–1800s) | [Watch](https://www.youtube.com/watch?v=XpE7NJ_mK50) |
| <img src="https://i.ytimg.com/vi/vk5BHoDxXf0/mqdefault.jpg" width="160" alt="Seoul 4K Han River Skyline + Lofi (24/7)" /> | **Seoul 4K Han River Skyline + Lofi (24/7)** | `Relaxation` | Modern (KST) | [Watch](https://www.youtube.com/watch?v=vk5BHoDxXf0) |
| <img src="https://i.ytimg.com/vi/huYIgYbYQgM/mqdefault.jpg" width="160" alt="Bryant Park NYC Winter Cam (24/7)" /> | **Bryant Park NYC Winter Cam (24/7)** | `Relaxation` | Modern (EST) | [Watch](https://www.youtube.com/watch?v=huYIgYbYQgM) |
| <img src="https://i.ytimg.com/vi/4t4AQ15yj1M/mqdefault.jpg" width="160" alt="Lofi Girl — Cozy Ambience Radio (24/7)" /> | **Lofi Girl — Cozy Ambience Radio (24/7)** | `Relaxation` | Modern Cozy | [Watch](https://www.youtube.com/watch?v=4t4AQ15yj1M) |
| <img src="https://i.ytimg.com/vi/r6DFQ_7Pc0g/mqdefault.jpg" width="160" alt="SunoWave — 80s High-Energy Outrun (24/7)" /> | **SunoWave — 80s High-Energy Outrun (24/7)** | `Cybersecurity` | 1980s Retro | [Watch](https://www.youtube.com/watch?v=r6DFQ_7Pc0g) |
| <img src="https://i.ytimg.com/vi/jQPW1e352uY/mqdefault.jpg" width="160" alt="Snowy Coffee Shop Jazz & Fire (24/7)" /> | **Snowy Coffee Shop Jazz & Fire (24/7)** | `Relaxation` | 1950s–60s Lounge | [Watch](https://www.youtube.com/watch?v=jQPW1e352uY) |
| <img src="https://i.ytimg.com/vi/kgR2YNqwKsE/mqdefault.jpg" width="160" alt="Night Jazz — Cozy Urban Bedroom (24/7)" /> | **Night Jazz — Cozy Urban Bedroom (24/7)** | `Relaxation` | 1950s–60s Lounge | [Watch](https://www.youtube.com/watch?v=kgR2YNqwKsE) |
| <img src="https://i.ytimg.com/vi/_hYFoAYqOY8/mqdefault.jpg" width="160" alt="Seaport Apartment Calm Jazz (24/7)" /> | **Seaport Apartment Calm Jazz (24/7)** | `Relaxation` | 1950s–60s Lounge | [Watch](https://www.youtube.com/watch?v=_hYFoAYqOY8) |
| <img src="https://i.ytimg.com/vi/3Qt8xjMb86Y/mqdefault.jpg" width="160" alt="Medieval Fantasy Music — Focus (24/7)" /> | **Medieval Fantasy Music — Focus (24/7)** | `Both` | Medieval Era | [Watch](https://www.youtube.com/watch?v=3Qt8xjMb86Y) |
| <img src="https://i.ytimg.com/vi/JLk1PzXZ3MI/mqdefault.jpg" width="160" alt="Liquid Drum & Bass / Jungle (24/7)" /> | **Liquid Drum & Bass / Jungle (24/7)** | `Cybersecurity` | 1990s Jungle/DnB | [Watch](https://www.youtube.com/watch?v=JLk1PzXZ3MI) |
| <img src="https://i.ytimg.com/vi/0Sm23bgSUa4/mqdefault.jpg" width="160" alt="Progressive Trance — Hypnotic (24/7)" /> | **Progressive Trance — Hypnotic (24/7)** | `Cybersecurity` | 2000s Trance | [Watch](https://www.youtube.com/watch?v=0Sm23bgSUa4) |
| <img src="https://i.ytimg.com/vi/AkZuqGvcLME/mqdefault.jpg" width="160" alt="Anjunadeep Radio — WFH Deep House (24/7)" /> | **Anjunadeep Radio — WFH Deep House (24/7)** | `Both` | Modern Deep House | [Watch](https://www.youtube.com/watch?v=AkZuqGvcLME) |
| <img src="https://i.ytimg.com/vi/6Q7tdD5lJxg/mqdefault.jpg" width="160" alt="The Grand Sound — Progressive Focus (24/7)" /> | **The Grand Sound — Progressive Focus (24/7)** | `Cybersecurity` | Modern Deep House | [Watch](https://www.youtube.com/watch?v=6Q7tdD5lJxg) |
| <img src="https://i.ytimg.com/vi/UYOb37KRFqk/mqdefault.jpg" width="160" alt="Minimal Techno & Melodic Deep (24/7)" /> | **Minimal Techno & Melodic Deep (24/7)** | `Cybersecurity` | Future / Cyber | [Watch](https://www.youtube.com/watch?v=UYOb37KRFqk) |
| <img src="https://i.ytimg.com/vi/hlbh4P0Mz8M/mqdefault.jpg" width="160" alt="Tokyo Odaiba & Rainbow Bridge (24/7)" /> | **Tokyo Odaiba & Rainbow Bridge (24/7)** | `Relaxation` | Modern (JST) | [Watch](https://www.youtube.com/watch?v=hlbh4P0Mz8M) |
| <img src="https://i.ytimg.com/vi/VkF0FXMJmXk/mqdefault.jpg" width="160" alt="Calm Acoustic Guitar & Piano (24/7)" /> | **Calm Acoustic Guitar & Piano (24/7)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=VkF0FXMJmXk) |
| <img src="https://i.ytimg.com/vi/6YAIEh1-A60/mqdefault.jpg" width="160" alt="Snowy Cabin Retreat 4K — Fire & Snow (24/7)" /> | **Snowy Cabin Retreat 4K — Fire & Snow (24/7)** | `Relaxation` | Ambient / Timeless | [Watch](https://www.youtube.com/watch?v=6YAIEh1-A60) |
| <img src="https://i.ytimg.com/vi/GeL4XFgT4o8/mqdefault.jpg" width="160" alt="Northern Lights Cabin, Snow & Jazz (24/7)" /> | **Northern Lights Cabin, Snow & Jazz (24/7)** | `Relaxation` | 1950s–60s Lounge | [Watch](https://www.youtube.com/watch?v=GeL4XFgT4o8) |

---

<div align="center">

Maintained by **[ZeroDev LLC](https://zerodevllc.com)** · Licensed under [MIT](LICENSE)

</div>
