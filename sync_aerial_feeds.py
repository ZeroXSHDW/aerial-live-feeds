#!/usr/bin/env python3
"""
Aerial Live Feeds — Sync & Playlist Manager for Aerial.app (macOS)
Maintained by ZeroDev LLC (https://zerodevllc.com)
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import pathlib
import shutil
import subprocess
import sys
import time
import uuid

AERIAL_ROOT = pathlib.Path("/Users/Shared/Aerial")
LIVE_FEEDS_INDEX_PATH = AERIAL_ROOT / "live-feeds.json"
LIVE_ENTRIES_PATH = AERIAL_ROOT / "Sources" / "Live Feeds" / "entries.json"
PLAYLISTS_DIR = AERIAL_ROOT / "Playlists"
PLAYLIST_INDEX_PATH = PLAYLISTS_DIR / "_index.json"
SCREENSAVER_JSON_PATH = AERIAL_ROOT / "screensaver.json"
COMPANION_JSON_PATH = AERIAL_ROOT / "companion.json"
OVERLAY_JSON_PATH = AERIAL_ROOT / "overlay-config.json"

YTDLP_FORMAT = "best[protocol^=m3u8]/bestvideo*[protocol^=m3u8]/best/bestvideo*"


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, capture_output=True, check=check)


def check_prereqs() -> None:
    if not pathlib.Path("/Applications/Aerial.app").exists():
        sys.exit("Error: /Applications/Aerial.app not found.")
    for tool in ("yt-dlp", "ffmpeg"):
        if not shutil.which(tool):
            sys.exit(f"Error: '{tool}' not found in PATH. Install with: brew install {tool}")


def verify_feed_live(url: str) -> bool:
    res = subprocess.run(
        ["yt-dlp", "-f", YTDLP_FORMAT, "--get-url", url],
        text=True,
        capture_output=True,
        timeout=25,
    )
    return res.returncode == 0 and "http" in res.stdout


def load_existing_feed_names() -> dict[str, str]:
    if not LIVE_ENTRIES_PATH.exists():
        return {}
    data = json.loads(LIVE_ENTRIES_PATH.read_text())
    return {
        a.get("accessibilityLabel", ""): a.get("id", "")
        for a in data.get("assets", [])
        if a.get("accessibilityLabel") and a.get("id")
    }


def add_feeds_via_aerial_ui(feeds_to_add: list[dict[str, str]]) -> None:
    if not feeds_to_add:
        return

    apple_items = ", ".join(
        f'{{"{f["name"].replace(chr(34), chr(92) + chr(34))}", "{f["url"]}"}}'
        for f in feeds_to_add
    )
    script = f'''
set feeds to {{{apple_items}}}
tell application "Aerial" to activate
delay 0.4
tell application "System Events" to tell process "Aerial"
  if (name of every window) does not contain "Video Library" then
    click menu item "Video Library" of menu "Window" of menu bar 1
  end if
  repeat 12 times
    if (name of every window) contains "Video Library" then exit repeat
    delay 0.3
  end repeat
  set w to window "Video Library"

  -- Navigate to Live Feeds tab via sidebar ("BROWSE" -> 3rd AXButton)
  set sb to scroll area 1 of group 1 of splitter group 1 of group 1 of w
  set sbElems to entire contents of sb
  set browseIdx to 0
  repeat with i from 1 to count of sbElems
    set e to item i of sbElems
    if role of e is "AXStaticText" then
      try
        if (value of e as string) is "BROWSE" then
          set browseIdx to i
          exit repeat
        end if
      end try
    end if
  end repeat
  if browseIdx > 0 then
    set btnCount to 0
    repeat with i from (browseIdx + 1) to (browseIdx + 10)
      if i > count of sbElems then exit repeat
      set e to item i of sbElems
      if role of e is "AXButton" then
        set btnCount to btnCount + 1
        if btnCount is 3 then
          click e
          delay 0.5
          exit repeat
        end if
      end if
    end repeat
  end if

  repeat with f in feeds
    set feedName to item 1 of f
    set feedURL to item 2 of f
    set w to window "Video Library"
    set det to group 2 of splitter group 1 of group 1 of w
    set elems to entire contents of det
    set headerIdx to 0
    repeat with i from 1 to count of elems
      if i > 20 then exit repeat
      set e to item i of elems
      if role of e is "AXStaticText" then
        try
          if (value of e as string) starts with "Add live streams from" then
            set headerIdx to i
            exit repeat
          end if
        end try
      end if
    end repeat
    repeat with i from (headerIdx + 1) to (headerIdx + 5)
      if role of (item i of elems) is "AXButton" then
        click item i of elems
        delay 0.35
        if (count of sheets of w) > 0 then exit repeat
      end if
    end repeat
    set s to sheet 1 of w
    set selems to entire contents of s
    set focused of item 4 of selems to true
    set value of item 4 of selems to feedName
    set focused of item 6 of selems to true
    set value of item 6 of selems to feedURL
    delay 0.15
    click item 17 of selems
    delay 0.4
  end repeat
end tell
'''
    res = run(["osascript", "-e", script], check=False)
    if res.returncode != 0:
        sys.exit(
            "Error driving Aerial.app UI via osascript.\n"
            "Make sure Aerial's Video Library is open on the 'Live Feeds' tab and "
            "Accessibility permission is granted to your terminal.\n"
            f"Details: {res.stderr.strip()}"
        )


def ensure_playlists(feeds: list[dict[str, str]], by_name: dict[str, str]) -> None:
    PLAYLISTS_DIR.mkdir(parents=True, exist_ok=True)
    if PLAYLIST_INDEX_PATH.exists():
        idx = json.loads(PLAYLIST_INDEX_PATH.read_text())
    else:
        idx = {"version": 1, "playlists": []}

    existing_by_name = {p["name"]: p for p in idx.get("playlists", [])}
    cf_now = time.time() - 978307200.0

    cyber_ids = [
        by_name[f["name"]]
        for f in feeds
        if f["category"] in ("cybersecurity", "both") and f["name"] in by_name
    ]
    relax_ids = [
        by_name[f["name"]]
        for f in feeds
        if f["category"] in ("relaxation", "both") and f["name"] in by_name
    ]
    era_prefixes = ("Medieval", "Classical", "1940s", "1950s", "1980s", "1990s", "2000s", "Modern (")
    era_ids = [
        by_name[f["name"]]
        for f in feeds
        if f.get("era", "").startswith(era_prefixes) and f["name"] in by_name
    ]
    all_ids = [by_name[f["name"]] for f in feeds if f["name"] in by_name]

    targets = [
        ("Cybersecurity & Focus (Live)", cyber_ids),
        ("Relaxation & 4K Nature (Live)", relax_ids),
        ("Time-Travel & World Clocks (Live)", era_ids),
        ("All Live Feeds (24/7)", all_ids),
    ]

    for pname, vids in targets:
        if pname in existing_by_name:
            meta = existing_by_name[pname]
            pid = meta["id"]
        else:
            pid = str(uuid.uuid4()).upper()
            meta = {"id": pid, "name": pname, "order": len(idx["playlists"]), "entryCount": 0}
            idx["playlists"].append(meta)
            existing_by_name[pname] = meta

        pfile = PLAYLISTS_DIR / f"{pid}.json"
        if pfile.exists():
            pdata = json.loads(pfile.read_text())
        else:
            pdata = {"id": pid, "name": pname, "createdAt": cf_now, "cycleMode": 0, "entries": []}

        pdata["entries"] = [{"id": str(uuid.uuid4()).upper(), "videoId": vid} for vid in vids]
        pfile.write_text(json.dumps(pdata, indent=2))
        meta["entryCount"] = len(vids)
        print(f"Playlist '{pname}': {len(vids)} feeds")

    PLAYLIST_INDEX_PATH.write_text(json.dumps(idx, indent=2))


def sync_time_of_day(feeds: list[dict[str, str]]) -> None:
    by_name = {f["name"]: f.get("timeOfDay", "day") for f in feeds}
    if LIVE_FEEDS_INDEX_PATH.exists():
        lf = json.loads(LIVE_FEEDS_INDEX_PATH.read_text())
        for item in lf.get("feeds", []):
            name = item.get("displayName")
            if name in by_name:
                item["timeOfDay"] = by_name[name]
        LIVE_FEEDS_INDEX_PATH.write_text(json.dumps(lf, indent=2))
    if LIVE_ENTRIES_PATH.exists():
        ent = json.loads(LIVE_ENTRIES_PATH.read_text())
        for asset in ent.get("assets", []):
            name = asset.get("accessibilityLabel")
            if name in by_name:
                asset["timeOfDay"] = by_name[name]
        LIVE_ENTRIES_PATH.write_text(json.dumps(ent, indent=2))


def resolve_m3u8(url: str) -> str | None:
    try:
        res = subprocess.run(
            ["yt-dlp", "-f", YTDLP_FORMAT, "--get-url", url],
            text=True,
            capture_output=True,
            timeout=20,
        )
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if line.startswith("http"):
                    return line.strip()
    except subprocess.TimeoutExpired:
        pass
    return None


def refresh_live_urls(max_workers: int = 8) -> None:
    if not LIVE_FEEDS_INDEX_PATH.exists():
        return
    lf = json.loads(LIVE_FEEDS_INDEX_PATH.read_text())
    feeds = lf.get("feeds", [])
    print(f"Refreshing {len(feeds)} live stream URLs via yt-dlp ({max_workers} workers)...")
    cf_now = time.time() - 978307200.0
    resolved_by_id: dict[str, str] = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as pool:
        fut_map = {pool.submit(resolve_m3u8, f["sourceURL"]): f for f in feeds if f.get("sourceURL")}
        for fut in concurrent.futures.as_completed(fut_map):
            f = fut_map[fut]
            m3u8 = fut.result()
            if m3u8:
                f["resolvedURL"] = m3u8
                f["resolvedAt"] = cf_now
                resolved_by_id[f["id"]] = m3u8

    LIVE_FEEDS_INDEX_PATH.write_text(json.dumps(lf, indent=2))
    if LIVE_ENTRIES_PATH.exists() and resolved_by_id:
        ent = json.loads(LIVE_ENTRIES_PATH.read_text())
        for a in ent.get("assets", []):
            m3u8 = resolved_by_id.get(a.get("id", ""))
            if m3u8:
                for key in list(a.keys()):
                    if key == "url" or key.startswith("url-"):
                        a[key] = m3u8
        LIVE_ENTRIES_PATH.write_text(json.dumps(ent, indent=2))
    print(f"Refreshed {len(resolved_by_id)}/{len(feeds)} stream URLs.")


def configure_aerial(mute_sound: bool | None = None) -> None:
    if SCREENSAVER_JSON_PATH.exists():
        ss = json.loads(SCREENSAVER_JSON_PATH.read_text())
        videos = ss.setdefault("videos", {})
        videos["saverAdvanceAtLaunch"] = True
        videos["intVideoFormat"] = 5  # Prefer 4K HDR
        videos["intFadeMode"] = 1     # Smooth fade transitions
        videos["allowSkips"] = True
        videos.setdefault("sourcesEnabled", {})["Live Feeds"] = True

        time_cfg = ss.setdefault("time", {})
        time_cfg["intTimeMode"] = 2  # Manual sunrise/sunset
        time_cfg["manualSunrise"] = "07:30"
        time_cfg["manualSunset"] = "17:30"
        time_cfg["darkModeNightOverride"] = True
        time_cfg["intSolarSliceMode"] = 4

        ss.setdefault("updatesPrefs", {})["checkForUpdates"] = True
        if mute_sound is not None:
            ss.setdefault("advanced", {})["muteSound"] = mute_sound
        SCREENSAVER_JSON_PATH.write_text(json.dumps(ss, indent=2))

    if COMPANION_JSON_PATH.exists():
        comp = json.loads(COMPANION_JSON_PATH.read_text())
        comp["desktopAutoAdvance"] = True
        comp["desktopAutoAdvanceMinutes"] = 5
        comp["desktopAutoPause"] = True
        comp["desktopPauseOnCamera"] = True
        comp["desktopPauseOnLowPower"] = True
        comp["desktopPauseOnThermal"] = True
        comp["globalShortcutsEnabled"] = True
        comp["playlistShuffle"] = True
        COMPANION_JSON_PATH.write_text(json.dumps(comp, indent=2))

    if OVERLAY_JSON_PATH.exists():
        ov = json.loads(OVERLAY_JSON_PATH.read_text())
        ov["showVersionAtStartup"] = False
        ov["showOverlaysOnLockScreen"] = True
        OVERLAY_JSON_PATH.write_text(json.dumps(ov, indent=2))


def print_status() -> None:
    existing = load_existing_feed_names()
    print(f"Aerial Live Feeds installed: {len(existing)}")
    if PLAYLIST_INDEX_PATH.exists():
        idx = json.loads(PLAYLIST_INDEX_PATH.read_text())
        for p in idx.get("playlists", []):
            print(f"  Playlist '{p['name']}': {p.get('entryCount', 0)} feeds")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sync 24/7 YouTube live feeds into Aerial.app (ZeroDev LLC — zerodevllc.com)"
    )
    parser.add_argument("--feeds", default=str(pathlib.Path(__file__).with_name("feeds.json")))
    parser.add_argument("--category", choices=["all", "cybersecurity", "relaxation"], default="all")
    parser.add_argument("--verify", action="store_true", help="Verify each feed resolves via yt-dlp before adding")
    parser.add_argument("--refresh", action="store_true", help="Parallel-refresh all resolved HLS URLs via yt-dlp")
    parser.add_argument("--config-only", action="store_true", help="Apply playlists, timeOfDay, and Aerial settings without adding feeds")
    parser.add_argument("--dry-run", action="store_true", help="Print actions without modifying Aerial.app")
    parser.add_argument("--status", action="store_true", help="Show current Aerial.app Live Feeds and playlist counts")
    parser.add_argument("--mute", dest="mute_sound", action="store_true", default=None, help="Mute Aerial screensaver audio")
    parser.add_argument("--unmute", dest="mute_sound", action="store_false", help="Unmute Aerial screensaver audio")
    parser.add_argument("--no-restart", action="store_true", help="Do not restart Aerial.app after updating playlists")
    args = parser.parse_args()

    if args.status:
        print_status()
        return

    check_prereqs()

    feeds_cfg = json.loads(pathlib.Path(args.feeds).read_text())["feeds"]
    if args.category != "all":
        selected = [f for f in feeds_cfg if f["category"] in (args.category, "both")]
    else:
        selected = feeds_cfg

    if not args.config_only:
        existing = load_existing_feed_names()
        missing = [f for f in selected if f["name"] not in existing]

        print(f"Selected feeds: {len(selected)} | Already in Aerial: {len(selected) - len(missing)} | To add: {len(missing)}")

        if args.verify:
            verified = []
            for f in missing:
                ok = verify_feed_live(f["url"])
                print(f"  [{'LIVE' if ok else 'SKIP'}] {f['name']}")
                if ok:
                    verified.append(f)
            missing = verified

        if args.dry_run:
            for f in missing:
                print(f"  [DRY-RUN] Would add: {f['name']} -> {f['url']}")
            return

        if missing:
            print(f"Adding {len(missing)} feed(s) to Aerial.app...")
            add_feeds_via_aerial_ui(missing)
            print("Waiting for Aerial.app to resolve streams via yt-dlp...")
            time.sleep(3)

    if args.refresh:
        refresh_live_urls()

    by_name = load_existing_feed_names()
    sync_time_of_day(selected)
    ensure_playlists(selected, by_name)
    configure_aerial(mute_sound=args.mute_sound)

    if not args.no_restart:
        subprocess.run(["osascript", "-e", 'quit app "Aerial"'], check=False)
        time.sleep(1.5)
        subprocess.run(["open", "-a", "Aerial"], check=False)
        print("Aerial.app restarted.")


if __name__ == "__main__":
    main()
