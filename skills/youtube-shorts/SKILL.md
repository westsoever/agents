---
name: youtube-shorts
description: Upload a finished vertical video to the owner's YouTube channel as a Short through the official YouTube Data API (no Metricool or other paid tool) and schedule it at the next free US-time slot, then log it in the Video Pipeline Airtable base. Checks the file first (portrait, 40-90 s), sets English metadata, uploads as private with publishAt so YouTube releases it on time. Use when the owner says "upload this short", "post this to YouTube", "schedule today's shorts", "queue these videos", or types /youtube-shorts.
---

# YouTube Shorts uploader

Posts Claude-made videos to YouTube Shorts with the owner's own API project. YouTube does the scheduling (`status.publishAt`), so a whole day can be uploaded in one go and nothing has to run at publish time.

Script: `~/.agents/skills/youtube-shorts/scripts/yt_shorts.py` (run with `uv run --script <path> <command>`; uv installs the Google libraries on first run).

## Video rules (the owner's spec)
- Vertical only, ideally 1080x1920. Square or landscape is refused.
- **40-90 seconds, shorter preferred** as long as the story lands. The script refuses anything outside 40-90 s; `--force` exists only for an explicit owner override.
- English, made for a US audience.

## One-time setup (owner, once)
1. Google Cloud console, signed in with the account that runs the channel: create a project, enable **YouTube Data API v3**, set the OAuth consent screen to **Personal** (no verification, no 7-day token expiry; cannot be changed later; only that account can sign in), create an OAuth client of type **Desktop app**, download its JSON.
2. Save it as `~/.config/youtube-shorts/client_secret.json`.
3. Run `uv run --script ~/.agents/skills/youtube-shorts/scripts/yt_shorts.py auth` and approve in the browser. It stores `~/.config/youtube-shorts/token.json` (chmod 600) and prints the channel(s) it can post to.
4. In YouTube Studio, set the channel country to United States and the channel language to English. YouTube has no per-video country targeting (region restriction is read-only in the API); audience comes from language, content and the algorithm.
5. Run `... yt_shorts.py categories` once and confirm the category id (default `24`, Entertainment).

## Each upload
1. **Only Approved videos.** In Airtable base `appyQwKWshivrBYCY`, table Videos (`tblFBndSoDGlxzDkx`), the row's Status (`fldaZ2QmS2HxX8u8E`) must be `Approved`. If the owner hands over a file directly and says to post it, that counts as approval; create the Videos row yourself.
2. `... yt_shorts.py check <file>` must return `"ok": true`.
3. Title (max 100 chars, hook first), description (1-3 lines plus 3-5 hashtags), tags.
4. AI disclosure: add `--synthetic` when the video shows realistic AI-made people, places or events that could be mistaken for real footage (YouTube requires disclosure of realistic altered or synthetic content). Clearly unrealistic, animated or stylised visuals, and AI help with the script only, need no flag. Disclosure alone does not limit reach or monetisation (YouTube Help 14328491). If unsure, ask the owner once.
5. Upload: `... yt_shorts.py upload <file> --title "..." --description "..." --tags "a,b" [--synthetic]`. Default is the next free slot; `--publish-at 2026-12-08T13:00` (read in US Eastern) for a specific time; `--now` only when the owner asks to publish immediately. Add `--dry-run` to see the request without uploading.
6. Log it in Airtable table Posts (`tbl3epAAIlNm8FWBB`), one row with `typecast: true`:
   Post `fldb6HoyP62f1uw7g` = "<title> - YouTube Shorts", Platform `fldfxJ2QtddOeTRYl` = "YouTube Shorts", Post status `flduijuAaE0mPwWRE` = "Scheduled", Scheduler `fldw9SFohdP0Ck64w` = "Direct API", Platform post ID `fldvAzIU500NLw71i` = video_id, Post URL `fldExNsLklGNLU69U` = url, Scheduled for `fldYiY9RAqUBOBcXN` = publish_at_utc, Video `fldmKQYlGGe8LQuj5` = [the Videos record id].
   Then set the Videos row Status to `Scheduled` and Duration (s) `fldbVgfPDfBzfyFIN` to the checked duration.
7. Report per video: title, ET publish time, Short URL.

## Schedule
- Slots (US Eastern, `America/New_York`, DST handled): 08:00, 11:00, 13:00, 16:00, 19:00, 21:00. This is a starting guess, not evidence; change with env `YT_SLOTS="08:00,..."` and `YT_TZ`, and tune from YouTube Analytics once there is data.
- `... yt_shorts.py slots --count 6` shows the next free slots. Used slots are kept in `~/.config/youtube-shorts/schedule.json`.
- Limits: 100 uploads per day per project by default; 6 a day is well inside.

## Hard rules
- Never commit or print `client_secret.json` or `token.json`.
- Never upload a video that failed `check` unless the owner explicitly says to.
- Never use `--now` unless asked; scheduled private uploads can still be fixed in Studio before they go live.
- If an upload fails, report the error JSON and leave the Videos row at `Approved`.
