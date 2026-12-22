# Aerial Live Feeds — Cybersecurity, Tech & 4K Relaxation

Curated 24/7 YouTube live streams and an idempotent macOS sync script for **[Aerial.app](https://aerialscreensaver.github.io/)** (v4.x).

Automatically adds live feeds to Aerial's **Live Feeds** source, lets Aerial resolve each stream via `yt-dlp` and cache thumbnails, and organizes them into three 1-click playlists inside **MY PLAYLISTS**:

1. **`Cybersecurity & Focus (Live)`** — Global cyber threat map, dark hacker terminals, synthwave/cyberpunk dev radios, SpaceX Starbase, and ISS 4K Earth.
2. **`Relaxation & 4K Nature (Live)`** — 4K Earth from the ISS (Sen & NASA), crackling 4K fireplace, Tokyo Bay 4K + jazz, coral reef aquarium, Himalayas, Seychelles ocean sunset, BBC Earth, Namibia desert wildlife cam, Venice Beach, and Big Bear eagle nest.
3. **`All Live Feeds (24/7)`** — All 40 live streams in one 100%-live rotation.

## Prerequisites

- macOS with **Aerial.app** (`/Applications/Aerial.app`, v4.2+)
- [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) and `ffmpeg`:
  ```bash
  brew install yt-dlp ffmpeg
  ```
- Python 3.9+ (uses standard library only — zero pip dependencies)
- Accessibility permission for your terminal app (used to add new feeds cleanly through Aerial's **Video Library → Live Feeds** sheet so Aerial resolves HLS URLs and thumbnails natively).

## Quick Start

```bash
git clone https://github.com/ZeroXSHDW/aerial-live-feeds.git
cd aerial-live-feeds

# Preview what will be added
python3 sync_aerial_feeds.py --dry-run

# Verify streams are currently live via yt-dlp, add missing ones, and build playlists
python3 sync_aerial_feeds.py --verify
```

### Options

- `--category all|cybersecurity|relaxation` — sync only a specific category
- `--verify` — test each missing stream with `yt-dlp` before adding
- `--dry-run` — show what would be added without modifying Aerial.app
- `--no-restart` — skip restarting Aerial.app after updating playlists

## Curated Feeds (`feeds.json`)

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
| Both | ISS 4K Earth Live (Sen) | https://www.youtube.com/watch?v=fO9e9jnhYK8 |
| Relaxation | NASA Official ISS Earth Views (24/7) | https://www.youtube.com/watch?v=1NnJYU17ulc |
| Relaxation | Cozy Fireplace 4K — No Ads (24/7) | https://www.youtube.com/watch?v=aeN0kuZ3bn0 |
| Relaxation | Tokyo Bay 4K Live Cam + Jazz (24/7) | https://www.youtube.com/watch?v=_k-5U7IeK8g |
| Relaxation | Peaceful 4K Aquarium Reef (24/7) | https://www.youtube.com/watch?v=nd_ildQK6wc |
| Relaxation | Mount Everest & Himalayas 4K Live (24/7) | https://www.youtube.com/watch?v=qpI4A3nlfhQ |
| Relaxation | Seychelles Ocean Sunset 4K — No Ads (24/7) | https://www.youtube.com/watch?v=xA7txncoo6o |
| Relaxation | BBC Earth — 4K Nature & Wildlife (24/7) | https://www.youtube.com/watch?v=Ws_JnyBcccQ |
| Relaxation | Namibia Desert Wildlife Cam (24/7 Live) | https://www.youtube.com/watch?v=ydYDqZQpim8 |
| Relaxation | Venice Beach Los Angeles Live Cam (24/7) | https://www.youtube.com/watch?v=EO_1LWqsCNE |
| Relaxation | Big Bear Bald Eagle Nest Cam (24/7 Live) | https://www.youtube.com/watch?v=y-kJZZvi8Gg |
| Cybersecurity | NeonSystem — Cyberpunk Synthwave (24/7) | https://www.youtube.com/watch?v=PpEJ-O_EvaQ |
| Cybersecurity | Neoncore FM — Cyberpunk Coding (24/7) | https://www.youtube.com/watch?v=mQahxfypquE |
| Cybersecurity | PURPLEMALL — Vaporwave Radio (24/7) | https://www.youtube.com/watch?v=ZFHPkxq3_Fc |
| Both | 4K Space Ambient Cosmic Live (24/7) | https://www.youtube.com/watch?v=JKYmXKQ0fXw |
| Relaxation | Forest Cabin Rain at Night — No Ads (24/7) | https://www.youtube.com/watch?v=3vXaJ3J1IDQ |
| Relaxation | Forest Thunderstorm & Rain (24/7) | https://www.youtube.com/watch?v=lF2Y2DgeL6o |
| Relaxation | Lake Zurich & Swiss Alps Webcam (24/7) | https://www.youtube.com/watch?v=H0ni4uGyzto |
| Relaxation | Wildlife in the Forest — Live (24/7) | https://www.youtube.com/watch?v=F0GOOP82094 |
| Cybersecurity | Electric Horizon — Techno for Coding (24/7) | https://www.youtube.com/watch?v=7IMFZwPiEr4 |
| Cybersecurity | LAX Runways 24L/24R Live + ATC (24/7) | https://www.youtube.com/watch?v=n4I0d44oBEs |
| Both | Deep Space Sleep Radio — Cosmic (24/7) | https://www.youtube.com/watch?v=_TI9M4BcT5E |
| Both | Deep Space Voyage — Ambient (24/7) | https://www.youtube.com/watch?v=MLjP00bGcLg |
| Relaxation | Rainy Jazz & Bossa Nova Radio (24/7) | https://www.youtube.com/watch?v=DSGyEsJ17cI |
| Relaxation | Relaxing Jazz Piano Radio (24/7) | https://www.youtube.com/watch?v=Dx5qFachd3A |
| Relaxation | Calm Cafe Jazz — Winter Coffee Shop (24/7) | https://www.youtube.com/watch?v=LTFEmIIOvNQ |
| Relaxation | Japan Live Cameras + Smooth Jazz (24/7) | https://www.youtube.com/watch?v=jL6x2Bfqdak |
| Relaxation | Japan Now — 24/7 Live Cameras | https://www.youtube.com/watch?v=jLm26eRhrWg |
| Relaxation | Seychelles Wild Beach & Waves 4K (24/7) | https://www.youtube.com/watch?v=Thtj8Ht7Z_c |

## License

MIT
