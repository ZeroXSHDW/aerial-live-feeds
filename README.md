<div align="center">

# Aerial Live Feeds

**50 Curated 24/7 YouTube Live Streams & Automated Playlist Sync for macOS [Aerial.app](https://aerialscreensaver.github.io/)**

Built & maintained by **[ZeroDev LLC](https://zerodevllc.com)**

[![ZeroDev LLC](https://img.shields.io/badge/ZeroDev_LLC-zerodevllc.com-0A66C2?style=for-the-badge)](https://zerodevllc.com)
[![macOS](https://img.shields.io/badge/macOS-Aerial_v4.2+-000000?style=for-the-badge&logo=apple)](https://aerialscreensaver.github.io/)
[![Python](https://img.shields.io/badge/Python-3.9+_Stdlib-3776AB?style=for-the-badge&logo=python&logoColor=white)](sync_aerial_feeds.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

</div>

---

## Overview

`aerial-live-feeds` turns **[Aerial.app](https://aerialscreensaver.github.io/)** on macOS into a live 4K ambient command center—pairing **Cybersecurity / Deep-Focus** streams (live global threat maps, dark hacker terminals, synthwave/coding radios, SpaceX Starbase, Flightradar24) with **4K Relaxation & Nature** streams (ISS 4K Earth views, crackling fireplaces, rain cabins, jazz cafés, Tokyo/Dublin webcams, coral reefs, and wildlife).

Instead of mixing live feeds into Aerial's pre-recorded Apple video pool, `sync_aerial_feeds.py` automatically:
1. Verifies streams are live via `yt-dlp` (`--verify`).
2. Adds missing feeds natively through Aerial's **Video Library → Live Feeds** sheet so Aerial resolves HLS `.m3u8` URLs and caches thumbnails.
3. Generates and syncs **3 dedicated 1-click playlists** under **MY PLAYLISTS**:
   - **`Cybersecurity & Focus (Live)`** — Cyber threat maps, terminals, synthwave/coding stations, SpaceX & ISS.
   - **`Relaxation & 4K Nature (Live)`** — ISS 4K Earth, fireplaces, rain, ocean waves, jazz cafés, wildlife & world cams.
   - **`All Live Feeds (24/7)`** — All **50** live streams in one 100%-live rotation.
4. Tunes `/Users/Shared/Aerial/screensaver.json` (`saverAdvanceAtLaunch: true`, `intVideoFormat: 5` for 4K HDR, `sourcesEnabled["Live Feeds"]: true`).

## How It Works

```mermaid
flowchart LR
    A["feeds.json (50 Streams)"] --> B["sync_aerial_feeds.py"]
    B -->|"--verify (optional)"| C["yt-dlp (.m3u8 check)"]
    B -->|"osascript UI"| D["Aerial.app Live Feeds"]
    D -->|"resolves & thumbs"| E["/Users/Shared/Aerial/Sources/Live Feeds/entries.json"]
    B -->|"writes manifests"| F["/Users/Shared/Aerial/Playlists/ (3 Playlists)"]
    B -->|"tunes 4K & advance"| G["/Users/Shared/Aerial/screensaver.json"]
```

## Prerequisites

- **macOS** with **[Aerial.app](https://aerialscreensaver.github.io/)** v4.2+ (`/Applications/Aerial.app`)
- **`yt-dlp`** & **`ffmpeg`**:
  ```bash
  brew install yt-dlp ffmpeg
  ```
- **Python 3.9+** (zero external `pip` dependencies)
- **Accessibility permission** for your terminal app (System Settings → Privacy & Security → Accessibility) so `osascript` can submit feeds in Aerial's **Add Live Feed** sheet.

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
| `--dry-run` | Preview feeds to add without modifying `Aerial.app` |
| `--status` | Print installed Live Feeds count and playlist sizes |
| `--mute` / `--unmute` | Mute or unmute `Aerial.app` screensaver audio |
| `--no-restart` | Skip restarting `Aerial.app` after updating playlists |

---

## Curated 50-Stream Directory (`feeds.json`)

| Category | Stream | URL |
| --- | --- | --- |
| Cybersecurity | Global Cyber Threat Map (24/7 Live) | https://www.youtube.com/watch?v=IUp9myU888w |
| Cybersecurity | Dark Hacker Terminal — Cyberpunk (24/7) | https://www.youtube.com/watch?v=fy2LtxV16Bs |
| Cybersecurity | Terminal 1987 — Synthwave Dev (24/7) | https://www.youtube.com/watch?v=gopYmb38DgM |
| Cybersecurity | Lofi Girl — Synthwave Radio (24/7) | https://www.youtube.com/watch?v=4xDzrJKXOOY |
| Cybersecurity | Nightride FM — ChillSynth Outrun (24/7) | https://www.youtube.com/watch?v=UedTcufyrHc |
| Cybersecurity | Nightride FM — Synthwave Radio (24/7) | https://www.youtube.com/watch?v=UjlMEqTu2KI |
| Cybersecurity | Cyberpunk 2077 Radio 24/7 (NightmareOwl) | https://www.youtube.com/watch?v=YgU261Zlkco |
| Cybersecurity | AI DJ Radio — Quantum-Powered (24/7) | https://www.youtube.com/watch?v=MPTBXm5Qhxk |
| Cybersecurity | Dark Ambient Radio — 432Hz Deep Focus (24/7) | https://www.youtube.com/watch?v=Gq9k64DDRCc |
| Cybersecurity | Lofi Girl — Beats to Relax/Study (24/7) | https://www.youtube.com/watch?v=rFZHOHl-L8A |
| Cybersecurity | SpaceX Starbase Live — Boca Chica (24/7) | https://www.youtube.com/watch?v=mhJRzQsLZGg |
| Cybersecurity | Electric Horizon — Techno for Coding (24/7) | https://www.youtube.com/watch?v=7IMFZwPiEr4 |
| Cybersecurity | LAX Runways 24L/24R Live + ATC (24/7) | https://www.youtube.com/watch?v=n4I0d44oBEs |
| Cybersecurity | NeonSystem — Cyberpunk Synthwave (24/7) | https://www.youtube.com/watch?v=PpEJ-O_EvaQ |
| Cybersecurity | Neoncore FM — Cyberpunk Coding (24/7) | https://www.youtube.com/watch?v=mQahxfypquE |
| Cybersecurity | PURPLEMALL — Vaporwave Radio (24/7) | https://www.youtube.com/watch?v=ZFHPkxq3_Fc |
| Cybersecurity | DEEP WORK — Rainy Window Desk (24/7) | https://www.youtube.com/watch?v=H1BedUAB_18 |
| Cybersecurity | CRT Nightshift — Cyberpunk Coding (24/7) | https://www.youtube.com/watch?v=2FeJAWZK7jA |
| Cybersecurity | SYNTHETICA — AI Synthwave Radio (24/7) | https://www.youtube.com/watch?v=PNyP6BMs4Nc |
| Cybersecurity | Miami Nights 1986 — Dreamwave (24/7) | https://www.youtube.com/watch?v=kLa2uXF-s0Y |
| Cybersecurity | SunoWave — Smooth Retrowave (24/7) | https://www.youtube.com/watch?v=KJRZ71WxxiU |
| Cybersecurity | SXM Airport Maho Beach Live (24/7) | https://www.youtube.com/watch?v=2IQmpCXbOmM |
| Both | ISS 4K Earth Live (Sen) | https://www.youtube.com/watch?v=fO9e9jnhYK8 |
| Both | 4K Space Ambient Cosmic Live (24/7) | https://www.youtube.com/watch?v=JKYmXKQ0fXw |
| Both | Deep Space Sleep Radio — Cosmic (24/7) | https://www.youtube.com/watch?v=_TI9M4BcT5E |
| Both | Deep Space Voyage — Ambient (24/7) | https://www.youtube.com/watch?v=MLjP00bGcLg |
| Relaxation | NASA Official ISS Earth Views (24/7) | https://www.youtube.com/watch?v=1NnJYU17ulc |
| Relaxation | Cozy Fireplace 4K — No Ads (24/7) | https://www.youtube.com/watch?v=aeN0kuZ3bn0 |
| Relaxation | FOBOS Fireplace 4K — No Ads (24/7) | https://www.youtube.com/watch?v=cjsZyFd955U |
| Relaxation | Tokyo Bay 4K Live Cam + Jazz (24/7) | https://www.youtube.com/watch?v=_k-5U7IeK8g |
| Relaxation | Peaceful 4K Aquarium Reef (24/7) | https://www.youtube.com/watch?v=nd_ildQK6wc |
| Relaxation | Mount Everest & Himalayas 4K Live (24/7) | https://www.youtube.com/watch?v=qpI4A3nlfhQ |
| Relaxation | Seychelles Ocean Sunset 4K — No Ads (24/7) | https://www.youtube.com/watch?v=xA7txncoo6o |
| Relaxation | Seychelles Wild Beach & Waves 4K (24/7) | https://www.youtube.com/watch?v=Thtj8Ht7Z_c |
| Relaxation | Nereus Ocean Waves 4K Live (24/7) | https://www.youtube.com/watch?v=mPLHONZEXqU |
| Relaxation | BBC Earth — 4K Nature & Wildlife (24/7) | https://www.youtube.com/watch?v=Ws_JnyBcccQ |
| Relaxation | Namibia Desert Wildlife Cam (24/7 Live) | https://www.youtube.com/watch?v=ydYDqZQpim8 |
| Relaxation | Venice Beach Los Angeles Live Cam (24/7) | https://www.youtube.com/watch?v=EO_1LWqsCNE |
| Relaxation | Big Bear Bald Eagle Nest Cam (24/7 Live) | https://www.youtube.com/watch?v=y-kJZZvi8Gg |
| Relaxation | Forest Cabin Rain at Night — No Ads (24/7) | https://www.youtube.com/watch?v=3vXaJ3J1IDQ |
| Relaxation | Forest Thunderstorm & Rain (24/7) | https://www.youtube.com/watch?v=lF2Y2DgeL6o |
| Relaxation | Lake Zurich & Swiss Alps Webcam (24/7) | https://www.youtube.com/watch?v=H0ni4uGyzto |
| Relaxation | Wildlife in the Forest — Live (24/7) | https://www.youtube.com/watch?v=F0GOOP82094 |
| Relaxation | Rainy Jazz & Bossa Nova Radio (24/7) | https://www.youtube.com/watch?v=DSGyEsJ17cI |
| Relaxation | Relaxing Jazz Piano Radio (24/7) | https://www.youtube.com/watch?v=Dx5qFachd3A |
| Relaxation | Calm Cafe Jazz — Winter Coffee Shop (24/7) | https://www.youtube.com/watch?v=LTFEmIIOvNQ |
| Relaxation | Japan Live Cameras + Smooth Jazz (24/7) | https://www.youtube.com/watch?v=jL6x2Bfqdak |
| Relaxation | Japan Now — 24/7 Live Cameras | https://www.youtube.com/watch?v=jLm26eRhrWg |
| Relaxation | EarthCam Live: Dublin, Ireland (24/7) | https://www.youtube.com/watch?v=3nyPER2kzqk |
| Relaxation | Lofi Girl — Beats to Sleep/Chill (24/7) | https://www.youtube.com/watch?v=JD-kMIpDfnY |

---

<div align="center">

Maintained by **[ZeroDev LLC](https://zerodevllc.com)** · Licensed under [MIT](LICENSE)

</div>
