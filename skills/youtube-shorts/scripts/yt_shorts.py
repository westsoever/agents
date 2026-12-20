#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["google-api-python-client>=2.130", "google-auth-oauthlib>=1.2"]
# ///
"""Upload vertical YouTube Shorts with the official YouTube Data API v3 and schedule them in US time.

Commands:
  auth                      one-time browser sign-in, stores a refresh token
  check FILE                vertical? 40-90 s? (ffprobe)
  slots [--count N]         next free publish slots (default America/New_York)
  categories                list US video categories (to confirm the category id)
  upload FILE --title ... --description ... [--next-slot | --publish-at ISO | --now]

Files live in ~/.config/youtube-shorts/ (override with YT_HOME):
  client_secret.json  OAuth "Desktop app" client from Google Cloud (Personal mode consent screen)
  token.json          refresh token written by `auth` (chmod 600, never commit)
  schedule.json       ledger of publish times this tool has used
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

HOME = Path(os.environ.get("YT_HOME", Path.home() / ".config" / "youtube-shorts"))
CLIENT_SECRET = HOME / "client_secret.json"
TOKEN = HOME / "token.json"
LEDGER = HOME / "schedule.json"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
]
TZ = ZoneInfo(os.environ.get("YT_TZ", "America/New_York"))
# Starting guess for a US audience, in YT_TZ. Tune from YouTube Analytics data.
SLOTS = [s.strip() for s in os.environ.get("YT_SLOTS", "08:00,11:00,13:00,16:00,19:00,21:00").split(",") if s.strip()]
MIN_S, MAX_S, SHORTS_MAX_S = 40.0, 90.0, 180.0
LEAD = dt.timedelta(minutes=15)  # never schedule closer than this to now


def die(msg: str, code: int = 1) -> None:
    print(json.dumps({"ok": False, "error": msg}), file=sys.stderr)
    sys.exit(code)


# ---------- auth ----------
def credentials():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials

    if not TOKEN.exists():
        die(f"No token at {TOKEN}. Run: yt_shorts.py auth")
    creds = Credentials.from_authorized_user_file(str(TOKEN), SCOPES)
    if not creds.valid:
        if creds.expired and creds.refresh_token:
            creds.refresh(Request())
            _save_token(creds)
        else:
            die("Token invalid and cannot refresh. Run: yt_shorts.py auth")
    return creds


def _save_token(creds) -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    TOKEN.write_text(creds.to_json())
    os.chmod(TOKEN, 0o600)


def cmd_auth(_args) -> None:
    from google_auth_oauthlib.flow import InstalledAppFlow

    if not CLIENT_SECRET.exists():
        die(f"Put the OAuth Desktop client JSON at {CLIENT_SECRET} first.")
    flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET), SCOPES)
    creds = flow.run_local_server(port=0, prompt="consent", access_type="offline")
    _save_token(creds)
    yt = _yt(creds)
    ch = yt.channels().list(part="snippet,brandingSettings", mine=True).execute().get("items", [])
    info = [{"id": c["id"], "title": c["snippet"]["title"],
             "country": c.get("brandingSettings", {}).get("channel", {}).get("country")} for c in ch]
    print(json.dumps({"ok": True, "token": str(TOKEN), "channels": info}, indent=2))


def _yt(creds=None):
    from googleapiclient.discovery import build
    return build("youtube", "v3", credentials=creds or credentials(), cache_discovery=False)


# ---------- check ----------
def probe(path: Path) -> dict:
    if not path.exists():
        die(f"File not found: {path}")
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height:stream_side_data=rotation:stream_tags=rotate:format=duration",
         "-of", "json", str(path)], capture_output=True, text=True)
    if out.returncode != 0:
        die(f"ffprobe failed: {out.stderr.strip()}")
    d = json.loads(out.stdout)
    st = (d.get("streams") or [{}])[0]
    w, h = int(st.get("width", 0)), int(st.get("height", 0))
    rot = 0
    for sd in st.get("side_data_list", []) or []:
        if "rotation" in sd:
            rot = int(sd["rotation"])
    rot = rot or int((st.get("tags") or {}).get("rotate", 0) or 0)
    if abs(rot) % 180 == 90:
        w, h = h, w
    dur = float((d.get("format") or {}).get("duration", 0))
    problems = []
    if not h > w:
        problems.append(f"not vertical ({w}x{h}); Shorts here must be portrait, ideally 1080x1920")
    if dur < MIN_S or dur > MAX_S:
        problems.append(f"duration {dur:.1f}s is outside {MIN_S:.0f}-{MAX_S:.0f}s")
    if dur > SHORTS_MAX_S:
        problems.append("longer than 3 min: YouTube will not treat it as a Short")
    return {"file": str(path), "width": w, "height": h, "duration_s": round(dur, 2),
            "ok": not problems, "problems": problems}


def cmd_check(args) -> None:
    r = probe(Path(args.file).expanduser())
    print(json.dumps(r, indent=2))
    sys.exit(0 if r["ok"] else 2)


# ---------- slots ----------
def _ledger() -> list[str]:
    try:
        return json.loads(LEDGER.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def _ledger_add(iso_utc: str) -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    items = sorted(set(_ledger() + [iso_utc]))
    LEDGER.write_text(json.dumps(items, indent=0))


def next_slots(count: int, start: dt.datetime | None = None) -> list[dt.datetime]:
    now = dt.datetime.now(dt.timezone.utc)
    taken = set(_ledger())
    day = (start or now).astimezone(TZ).date()
    found: list[dt.datetime] = []
    for _ in range(366):
        for s in SLOTS:
            hh, mm = (int(x) for x in s.split(":"))
            t = dt.datetime(day.year, day.month, day.day, hh, mm, tzinfo=TZ)
            if t.astimezone(dt.timezone.utc) < now + LEAD:
                continue
            if _utc_iso(t) in taken:
                continue
            found.append(t)
            if len(found) == count:
                return found
        day += dt.timedelta(days=1)
    return found


def _utc_iso(t: dt.datetime) -> str:
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def cmd_slots(args) -> None:
    out = [{"local": t.isoformat(), "utc": _utc_iso(t)} for t in next_slots(args.count)]
    print(json.dumps({"tz": str(TZ), "slots": out}, indent=2))


# ---------- categories ----------
def cmd_categories(_args) -> None:
    items = _yt().videoCategories().list(part="snippet", regionCode="US").execute().get("items", [])
    print(json.dumps([{"id": i["id"], "title": i["snippet"]["title"], "assignable": i["snippet"].get("assignable")}
                      for i in items], indent=2))


# ---------- upload ----------
def cmd_upload(args) -> None:
    path = Path(args.file).expanduser()
    chk = probe(path)
    if not chk["ok"] and not args.force:
        die("; ".join(chk["problems"]) + " (use --force to upload anyway)", 2)
    if len(args.title) > 100:
        die("title longer than 100 characters")
    if len(args.description) > 5000:
        die("description longer than 5000 characters")

    status = {"selfDeclaredMadeForKids": bool(args.made_for_kids), "containsSyntheticMedia": bool(args.synthetic)}
    publish_at = None
    if args.now:
        status["privacyStatus"] = "public"
    else:
        if args.publish_at:
            t = dt.datetime.fromisoformat(args.publish_at.replace("Z", "+00:00"))
            if t.tzinfo is None:
                t = t.replace(tzinfo=TZ)
        else:
            slots = next_slots(1)
            if not slots:
                die("no free slot found")
            t = slots[0]
        if t.astimezone(dt.timezone.utc) < dt.datetime.now(dt.timezone.utc) + LEAD:
            die("publish time is in the past or under 15 min away; YouTube would publish immediately. Use --now for that.")
        publish_at = _utc_iso(t)
        status.update(privacyStatus="private", publishAt=publish_at)

    body = {
        "snippet": {
            "title": args.title,
            "description": args.description,
            "tags": [x.strip() for x in args.tags.split(",") if x.strip()] if args.tags else [],
            "categoryId": args.category,
            "defaultLanguage": args.language,
            "defaultAudioLanguage": args.audio_language,
        },
        "status": status,
    }
    if args.dry_run:
        print(json.dumps({"ok": True, "dry_run": True, "check": chk, "body": body}, indent=2))
        return

    from googleapiclient.http import MediaFileUpload

    media = MediaFileUpload(str(path), chunksize=8 * 1024 * 1024, resumable=True, mimetype="video/*")
    req = _yt().videos().insert(part="snippet,status", body=body, media_body=media)
    resp = None
    while resp is None:
        _status, resp = req.next_chunk()
    vid = resp["id"]
    if publish_at:
        _ledger_add(publish_at)
    local = (dt.datetime.fromisoformat(publish_at.replace("Z", "+00:00")).astimezone(TZ).isoformat()
             if publish_at else None)
    print(json.dumps({"ok": True, "video_id": vid, "url": f"https://youtube.com/shorts/{vid}",
                      "privacy": resp["status"].get("privacyStatus"), "publish_at_utc": publish_at,
                      "publish_at_local": local, "duration_s": chk["duration_s"]}, indent=2))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("auth").set_defaults(fn=cmd_auth)
    c = sub.add_parser("check"); c.add_argument("file"); c.set_defaults(fn=cmd_check)
    s = sub.add_parser("slots"); s.add_argument("--count", type=int, default=6); s.set_defaults(fn=cmd_slots)
    sub.add_parser("categories").set_defaults(fn=cmd_categories)
    u = sub.add_parser("upload")
    u.add_argument("file")
    u.add_argument("--title", required=True)
    u.add_argument("--description", default="")
    u.add_argument("--tags", default="")
    u.add_argument("--category", default="24", help="24 = Entertainment (confirm with `categories`)")
    u.add_argument("--language", default="en")
    u.add_argument("--audio-language", default="en-US")
    u.add_argument("--synthetic", action="store_true",
                   help="disclose realistic altered/synthetic content (YouTube requires it for realistic AI content)")
    u.add_argument("--made-for-kids", action="store_true",
                   help="declare the video made for kids (COPPA); default: not made for kids")
    g = u.add_mutually_exclusive_group()
    g.add_argument("--next-slot", action="store_true", help="default: next free slot")
    g.add_argument("--publish-at", help="ISO time; naive times are read in YT_TZ")
    g.add_argument("--now", action="store_true", help="publish immediately as public")
    u.add_argument("--force", action="store_true", help="upload even if the 40-90 s / vertical check fails")
    u.add_argument("--dry-run", action="store_true")
    u.set_defaults(fn=cmd_upload)
    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
