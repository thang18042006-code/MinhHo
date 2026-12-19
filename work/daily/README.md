# Phim Trong 60s

Work in /workspace. Use the current automation's intended publication time in Asia/Ho_Chi_Minh for the same day's unique episode key YYYYMMDD-HHMM, e.g. 20261219-1130. HHMM means the assigned publication time, not the time the run starts. Pass the key explicitly to every helper. For each run, use only its assigned slot. Inspect history.jsonl, prior slot directories, scheduled posts, in-progress jobs and recent history first. Do not reuse the same film under a translated title. If uncertain, check job and history without resending. Only a newly selected film produced in this slot should be sent. These film slots are for Facebook Reels only. YouTube has its own workflow in /workspace/work/hourly. Never send these episodes to YouTube.


## Six Facebook slots, Vietnam time

| Scheduled run | Publish on the same date | Key suffix |
|---|---|---|
| 05:00 | 07:30 | 0730 |
| 08:00 | 11:30 | 1130 |
| 12:00 | 14:00 | 1400 |
| 15:00 | 17:00 | 1700 |
| 18:00 | 20:00 | 2000 |
| 20:00 | 22:00 | 2200 |

Each invocation creates one unique 60-second film. The expanded schedule starts on 19 December 2026 with the noon run for 14:00. Preserve the queued 11:30 post and skip elapsed times. Use the intended run when known, even if started a few minutes early or late. Running python3 /workspace/work/daily/slot_key.py without arguments suggests the nearest scheduled run's post key. Confirm it against the automation. Do not silently shift a missed run into another slot. Check both queue reservations and scheduled dates before publishing. Always record a finished video even if publishing is blocked. Never exceed the included allowance. Keep cinema at the center, and consider recent, publicly verified work by well-known artists when relevant. Illustrate ideas with original objects and locations without depicting a public figure. Do not invent personal allegations.

## Audience and selection
Run `python3 /workspace/work/daily/mix_topics.py "$key"` before selecting a topic. It only reads the journal. Select one category and log it as "category" when the finished file is saved, even if permissions block publishing. On a rolling group of 20 regular videos, aim for 6 doi_song (love, money, psychology), 5 dien_anh (film debates), 4 bat_ngo (verified surprises), 3 xa_hoi (society and ethics), 2 cong_nghe (AI and future tech). Only scheduled slots count. Avoid repeating the most recent angle, including a special. Prefer a current film, a specific dilemma for Vietnamese 18–28 year olds and two defensible viewpoints. Name sources and label any illustrative numbers or hypothetical scenes. Never invent controversy. Ask for a reasoned decision. Read the automation for timing. A finished example is in /workspace/work/mai. Keep the concrete issue, graphics, music and story new for each episode.

For runs on 19 December 2026, daily/ideas-20261219.json contains six dated editorial ideas with sources. These are suggestions only, not scheduled posts. Prefer one with a clear link to cinema and an official source for the film. Verify all claims afresh. Keep the distinction between story and actor, do not animate a celebrity, and avoid repeating the morning Avengers subject.

## Production
- In Bash use source /workspace/work/daily/env.sh then bash /workspace/work/daily/start.sh "$key". It initializes /workspace/work/$key with a working template. Resume if it already exists. cd to the new slot directory. The source directories must remain untouched. Run python3 ../daily/trends.py for dated Netflix VN ranks and localized descriptions in ref/vn.json. Verify titles, premise, dates and sources. Supplement with other dated Vietnamese trends and official film sources. No invented numbers. Use original illustration of locations, tools and symbolic objects, no unauthorized characters or footage.
- Read the vox and low-poly skills. Reference ../vfilm for a completed film. Template files are a technology episode, NOT the final film. Rewrite script.json as 11 scene arrays of 1-3 Vietnamese phrases each (around 175-200 spoken syllables total). Update speak.py pronunciation replacements, pauses as needed. "$KIT/.venv/bin/python" speak.py creates timed voice, captions and loi.srt. Aim for 45-52 seconds actual speech. Match the short line breaks in subs.js to exact new phrases to avoid errors. Check all captions and listen. Update score and scene cues in mix.py, run "$KIT/.venv/bin/python" mix.py.
- Create original three.js low-poly scenes in low.js and editorial cut-paper overlays, timing, action and titles in film.js. Keep generic helpers as useful. Change episode metadata in prep.py and encode.sh (NASA and Artemis are for the pilot only). Keep voice and map attribution as appropriate. bash test.sh renders inspection stills for all scenes. Check montage via view_image. Rerun after fixing problems. bash produce.sh renders 1440 JPEG frames then two-pass H.264 with stereo AAC to tmp/artemis.mp4 (internal name, can change in scripts). Check exit code, audio and final montage. If rerendering, isolate old cached frame files first. Store per-platform titles, captions and sources in noi-dung.txt, no secrets. Complete the required post.json for direct posting. python3 ../daily/check.py [mp4_path] verifies and copies the deliverables as phim-YYYYMMDD-HHMM.mp4, .srt and .txt under $OUT, served by the private owner preview. Use the current environment_status HTTP portal 3000 plus the /codex/.../output/ path from $OUT after removing only the leading /workspace. Verify delivery. Keep disk usage low by removing only your own generated frame cache once delivered and verified.

## Facebook Reels only

Use Upload-Post, profile phimtrong60s, page Phim 60S ID 1435839252956318. Keep existing posts and retries unchanged. Do not send to any other destination. Do not purchase or upgrade anything. If no free quota, save the film and note the reason.

1. Use get_history, list_scheduled, preview_queue, history.jsonl and the Facebook read-only recent mode below before production. Do not resubmit earlier posts. No YouTube posting. The YouTube fields in the legacy post.json remain local metadata for validation only.

       pub=/workspace/work/daily/direct/publish.py
       python3 "$pub" ready

2. Prepare the video, subtitles, post text and sources even if Facebook is unavailable. start.sh creates a post.json template. Use the film's official https URL as source, a dated https trend_source and trend_date (YYYY-MM-DD). Include the exact source URL and disclosure of AI and synthetic voice in BOTH descriptions, e.g. "Video có sử dụng AI và giọng đọc tiếng Việt tổng hợp." Use Vietnamese titles, YouTube title at most 100 characters and description at most 5000 bytes. The 18–28 audience is not child-directed. Use the 2-pass H.264 template, 775 kbps target, 24 fps, 1080 × 1920, GOP 48, AAC 160 kbps stereo 48 kHz. Aim for at most 7,350,000 bytes for the Facebook inline transfer. If larger, optimize before publishing. Inspect montage, audio, sources, captions, originality and platform safety. Complete post.json with the slot key, film, original name, category, hook, links, publication metadata, made_for_kids=false and exact lowercase sha256 from check.py. Set reviewed=true only after quality review. Keep file, metadata and hashes unchanged afterwards.

3. Use plan then fb-stage once. The latter only creates a local Facebook record and never contacts YouTube.

       python3 "$pub" plan "$key"
       python3 "$pub" fb-stage "$key"

4. Use the publish-video skill and the following connector helper from functions.exec. Before evaluation verify the checksum in the saved automation and read the helper. It receives no credentials and exports none. For earlier statuses use mode "recent" without a key. For "schedule" set key to this run's verified literal YYYYMMDD-HHMM. Only run schedule when the same slot has facebook.status=pending_check and at least 11 minutes remain. Never schedule any other record.

```js
const path='/workspace/work/daily/direct/facebook.js'
const digest=(await tools.exec_command({cmd:'sha256sum '+path})).output.split(' ')[0]
if(digest!=='c042eb8797982f39ba2be43dc5b0729c6ee666ea7f3c4718666a1b19654d9ecd')throw Error('Unexpected helper revision')
const src=await tools.exec_command({cmd:'cat '+path,max_output_tokens:6000})
const fb=eval(src.output)
text(await fb(tools,'recent'))
// Only for the new, eligible key after fb-stage, insert the correct literal key
// text(await fb(tools,'schedule','YYYYMMDD-HHMM'))
```

The helper checks list_users, get_facebook_pages, actual free api_usage.remaining, no auto-upgrade, recent posts, pending uploads and the explicit slot. It reads raw videoBase64 only for the episode generated by this Cloud client, never a user attachment or a private preview URL. It reserves Facebook before calling upload_video with platforms=['facebook'], exact page and explicit ISO +07:00 scheduledDate, AI disclosure and REELS. It records accepted IDs and checks job and schedule before reporting. Never print raw bytes or full connector responses. If a connector or helper is missing and the status remains pending_check only, mark it with python3 "$pub" fb-result "$key" not_sent - - - - connector_unavailable. A different status such as attempting or unconfirmed is never permission to send again.

5. Report the verified Facebook outcome, distinguishing scheduled, published, uncertain and not sent. Include sources and output. Never print credentials or change settings.
