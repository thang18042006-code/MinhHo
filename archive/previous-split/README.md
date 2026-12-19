# Phim Trong 60s

Work in /workspace. Use the current automation's intended publication time in Asia/Ho_Chi_Minh for the same day's unique episode key YYYYMMDD-HHMM, e.g. 20261219-1130. HHMM means the assigned publication time, not the time the run starts. Pass the key explicitly to every helper. For each run, use only its assigned slot. Inspect history.jsonl, prior slot directories, scheduled posts, in-progress jobs and recent history first. Do not reuse the same film under a translated title. If uncertain, check job and history without resending. Only a newly selected film produced in this slot should be sent. These are scheduled public uploads to the two specified social destinations, no personal cross-posting.


## Six daily slots, Vietnam time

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

## YouTube API and Facebook Upload-Post

The owner authorized each new reviewed episode once per network, in its assigned same-day slot only. Use YouTube Data API v3 for YouTube Shorts on Phim 60S (@60giayss, UCjCCIszO8Ugosy3927DLXWw). Use the installed Upload-Post connector only for Facebook Reels on Page Phim 60S 1435839252956318 through profile phimtrong60s. No direct Meta API, Meta registration, phone, TikTok, Instagram, personal Facebook, paid overage, plan changes, extra copies or backlog. These routes are independent. Keep old jobs intact, including any Upload-Post retries of earlier YouTube posts. No posting test.

1. Before choosing a film, run the following. Check history.jsonl, direct-state, previous titles and alternate-language releases. Inspect Upload-Post get_history, list_scheduled and preview_queue, and check previous posts with the read-only recent helper below. If Upload-Post is unavailable, still prepare this slot and submit to YouTube. Never resubmit an attempted or uncertain destination. 

       pub=/workspace/work/daily/direct/publish.py
       python3 "$pub" ready
       python3 "$pub" recent

2. Prepare the video, subtitles, post text and sources even if either destination is unavailable. start.sh creates a post.json template. Use the film's official https URL as source, a dated https trend_source and trend_date (YYYY-MM-DD). Include the exact source URL and disclosure of AI and synthetic voice in BOTH descriptions, e.g. "Video có sử dụng AI và giọng đọc tiếng Việt tổng hợp." Use Vietnamese titles, YouTube title at most 100 characters and description at most 5000 bytes. The 18–28 audience is not child-directed. Use the 2-pass H.264 template, 775 kbps target, 24 fps, 1080 × 1920, GOP 48, AAC 160 kbps stereo 48 kHz. Aim for at most 7,350,000 bytes for the Facebook inline transfer. If larger, optimize before publishing, but do not block YouTube solely due to the Facebook transport cap. Inspect montage, audio, sources, captions, originality and platform safety. Complete post.json with the slot key, film, original name, category, hook, links, publication metadata, made_for_kids=false and exact lowercase sha256 from check.py. Set reviewed=true only after quality review. Keep file, metadata and hashes unchanged afterwards.

3. For this key only, run plan then submit once. Submit reserves both records and sends only to YouTube over the verified API, as private with a future publishAt. It records an independent Facebook pending_check even if YouTube credentials have expired. Never wait for Facebook before submitting YouTube. If plan fails, repair the local preparation first. Do not click activation on the owner's behalf during scheduled runs. If disabled, keep the completed file and report both unsent. The script persists results in history.jsonl and direct-state. Do not duplicate the row.

       python3 "$pub" plan "$key"
       python3 "$pub" submit "$key"
       python3 "$pub" status "$key"

4. Use the publish-video skill and the following connector helper from functions.exec. Before evaluation verify the checksum in the saved automation and read the helper. It receives no credentials and exports none. For earlier statuses use mode "recent" without a key. For "schedule" set key to this run's verified literal YYYYMMDD-HHMM. Only run schedule when the same slot has facebook.status=pending_check and at least 11 minutes remain. Never schedule any other record.

```js
const path='/workspace/work/daily/direct/facebook.js'
const digest=(await tools.exec_command({cmd:'sha256sum '+path})).output.split(' ')[0]
if(digest!=='c042eb8797982f39ba2be43dc5b0729c6ee666ea7f3c4718666a1b19654d9ecd')throw Error('Unexpected helper revision')
const src=await tools.exec_command({cmd:'cat '+path,max_output_tokens:6000})
const fb=eval(src.output)
text(await fb(tools,'recent'))
// Only for the new, eligible key after YouTube submission, insert the correct literal key
// text(await fb(tools,'schedule','YYYYMMDD-HHMM'))
```

The helper checks list_users, get_facebook_pages, actual free api_usage.remaining, no auto-upgrade, recent posts, pending uploads and the explicit slot. It reads raw videoBase64 only for the episode generated by this Cloud client, never a user attachment or a private preview URL. It reserves Facebook before calling upload_video with platforms=['facebook'], exact page and explicit ISO +07:00 scheduledDate, AI disclosure and REELS. It records accepted IDs and checks job and schedule before reporting. Never print raw bytes or full connector responses. If a connector or helper is missing and the status remains pending_check only, mark it with python3 "$pub" fb-result "$key" not_sent - - - - connector_unavailable. A different status such as attempting or unconfirmed is never permission to send again.

5. Report both results separately. "scheduled" means verified future time, "published" means confirmed live, and other nonfinal statuses require read-only investigation through status, get_job_status, get_status or get_history. Do not retry ambiguous submissions or move a missed slot. If Facebook has no free quota, keep the video and continue subsequent YouTube slots. Include download links and sources. For YouTube invalid_grant, refer to direct/owner-setup.md. Never inspect or display credential files, browser state or codes, and do not change the schedule in response to connection failures.
