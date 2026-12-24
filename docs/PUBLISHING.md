# Publishing: YouTube, archive.org and the feed

The runbook for putting a finished set online, as done for WeatherDreamer (Nov 17, 2026: 2 videos, 5 shorts,
episode 30). Agents do this with Claude in Chrome in the owner's browser. Publishing is public and outward-facing:
get the owner's explicit go-ahead first (a permission check blocked the first Publish click until they gave it), and
publish in this order: archive.org, then YouTube, then the feed (the feed links to the archive.org file).

## Files bigger than the browser tool's 10.4 MB limit

The extension's `file_upload` rejects anything over ~10 MB. Instead, serve the files locally and hand them to the
page's own file input:

```sh
# a folder of symlinks + meta.json (titles/descriptions), served with CORS on 127.0.0.1:8765
python3 serve.py <folder>      # SimpleHTTPRequestHandler + 'Access-Control-Allow-Origin: *'
```
```js
// in the page (javascript_tool): fetch -> File -> DataTransfer -> the input -> 'change'
const b = await fetch('http://127.0.0.1:8765/loop.mp4').then(r => r.blob());
const dt = new DataTransfer(); dt.items.add(new File([b], 'name.mp4', {type: 'video/mp4'}));
inp.files = dt.files; inp.dispatchEvent(new Event('change', {bubbles: true}));
```
If the call times out on a big file (archive.org did), start the fetch without awaiting it, store the result in a
`window.__status` variable, and read that variable in a second call.

## YouTube Studio (The AIGS Pod)

- **Channel:** Studio may open on the owner's personal channel. Avatar → Switch account → **The AIGS Pod** (@aigspod,
  "You're a manager", under the owner's own Google account).
- **Upload:** upload icon → `ytcp-uploads-dialog input[type=file]` (accepts several files). Each becomes a private
  draft; open each from the progress panel's pencil or Content → "Edit draft".
- **Details:** title and description are `ytcp-uploads-dialog #textbox` (0 and 1): focus, `execCommand('selectAll')`,
  `execCommand('insertText', ...)`. Descriptions can't contain `<` or `>`. Thumbnail: `#file-loader`.
  Radios by name: `VIDEO_MADE_FOR_KIDS_NOT_MFK`; click "Show more", then `VIDEO_PAID_PRODUCT_PLACEMENT_NO` and
  `VIDEO_HAS_ALTERED_CONTENT_NO` (the owner's confirmed settings: public, not for kids, no paid promotion, altered
  content No).
- **Captions** (`captions.srt` from `out/narrated/`): `#next-button` → Video elements → Subtitles "Add" (for long
  videos it is the first "Add"; for **shorts the first "Add" is Related video**, Subtitles is the second) → click
  "Upload file". A "With timing / Without timing" modal appears: **don't click Continue** (it opens a native file
  picker the tool can't drive). The hidden `#captions-file-loader` input exists once the modal is up: set the SRT on
  it and dispatch `change`, then click **Done**. Check the dialog says "English by you".
  - Shorts sometimes open the subtitle editor in plain-text mode with a transcript already filled in. Use the editor's
    ⋮ menu → "Upload file" to reach the same modal, then set `#captions-file-loader` as above.
  - Dec 2026 Studio: a video's Languages page has "Edit subtitles" and no per-language row. Subtitles set during upload
    showed our timed lines there but with a **Publish** button, so open Edit subtitles on each short and click Publish
    ("English subtitles published") to be sure (reroute, Dec 5).
  - If the row still says "English by YouTube (automatic)", open Languages → Edit subtitles: if it shows our timed
    lines, it's saved.
  - **A cue shorter than about half a second blocks the save** (its times show red; Done closes but the row stays
    "English by YouTube (automatic)"). Builds since Dec 24, 2026 join
    cues under 0.6 s to a neighbour by themselves (`finish.srt_cues`); in older files, merge them into the one before before uploading (Nov 27, 2026: the epiguide
    `map` short's "shelf.", 0.42 s). Fetch the SRT with a cache-busting query (`?v=` + time) after editing it, or the
    browser serves the old one.
  - **Done sometimes doesn't save** (mistic, Dec 17, 2026: 2 of 9, with valid files): the dialog closes but the row doesn't say "English by
    you". Open it and upload the file again; the second try worked both times. Check the row before going on.
    Dec 18, 2026 (decoding): the first save failed on at least 4 of 9 and the second always held, so upload the captions twice as a matter of course.
  - The Visibility page shifts when the "checks" banner goes: open Schedule by element (`#second-container-expand-button`), not by position, and reach the page
    from the step header, because "Next" turns into "Publish" in the same spot.
- **Schedule at upload** (mistic, Dec 17, 2026): hand over all the files at once; they stay private until their dates. Visibility →
  Schedule, then read the date, the time and the button ("Schedule", not "Publish") back before clicking: the time box can lose focus.
- **Stagger the shorts** (owner, Nov 27, 2026): publish the long videos together, then schedule the shorts about a
  day apart (Visibility → Schedule), strongest hook first, rather than publishing all five within minutes. In the
  three same-hour batches so far, one short took most of the views: the newest twice (epiguide `cola` 129 vs 0-11;
  weatherdreamer 106 vs 49-80) and the first once (audit `mesh` 27 vs 5-9). That's a hint, not proof; compare
  first-48 h views per short against those batches.
  **Per video** (owner, Dec 5, 2026): 1-2 shorts a day for each long video, starting the day after it goes up; shorts
  of different videos or sets may come out the same day. Space a set's two long videos 2-4 days apart: the second
  long video posted the same day got a twentieth of the first's impressions (collapse, Dec 3).
- **Publish:** `#next-button` until the Visibility step, click radio `PUBLIC`, then the Publish button (a real click).
  If YouTube says "We're still checking your content", choose **Publish anyway**: the owner prefers not to wait (Nov 26,
  2026); the check usually completes with no issues within minutes.
  The "Video published" dialog shows the youtu.be / youtube.com/shorts link: record it in the topic's `AGENTS.md`.

## archive.org (the podcast MP3)

- Signed in as **AIGROUP ESSM** (`aigroupe3sm`), the owner's account; if it isn't signed in, the owner logs in
  themselves.
- `archive.org/upload/` → `#file_input_initial` (via the local server; see above; check the file list for a
  duplicate if a timed-out call also succeeded).
- Metadata follows the earlier items (`archive.org/metadata/epiplexity-pod/metadata`): title "<Topic> Pod", page URL
  `<topic>-pod`, description "podcast", subject tag "podcast", collection Community audio. Wait for the identifier
  check to finish before "Upload and Create Your Item".
- Verify: `curl -sIL https://archive.org/download/<topic>-pod/<File>.mp3` → 200, `audio/mpeg`, the right length.

## The feed (`aigspod.github.io`)

- Add an `<item>` above the newest one in `feed.xml`, modelled on it: question-style `<title>`, description (an aigs pod
  extra / journal-club line, "Narrated by a synthetic voice (Kokoro, "Bella")", the paper link), enclosure URL and exact
  byte `length`, `guid` `aigspod-epNNN-<topic>`, `pubDate`, `itunes:image` `images/epNNN.png` (1400 × 1400, from the
  episode's `cover.py`, with "the aigs pod · episode NN"), `itunes:duration`, summary, `itunes:episode` NN.
- `images/thumbs/epNNN.jpg` is the same art at 640 px (`sips -s format jpeg -Z 640`).
- **An aigs pod extra (not a journal-club paper) must stay off the /mull/ desk**, which lists every feed episode by
  itself: add its keys to `NOT_ON_DESK` in `mull/index.html`, both the paper link and `ep<N>` (the desk keys an episode
  by the URL right after "Paper:" in its description, else by `ep<N>`; ours start "Paper: Authors, ..."). Check the
  page locally (`python3 -m http.server`, open `/mull/`) before pushing.
- **Related video lists only public videos** (Dec 2026): a short whose long video is still scheduled can't pick it. Put
  the link in the description at upload and set Related video once the long video is public (reroute, Dec 5).
- **Description limit: 5,000 characters.** Over it, Studio shows "Your description is too long" and Next stays
  disabled; trim the notes in `project.py` (reroute `tape`, 5,725).
- **Shorts point to their full video:** set each short's Related video (Studio, the short's details page, "Related
  video" pencil; or Video elements → Related video at upload) and put `▶ The full story (N-minute video): <link>` on the
  first line of its description. Link the long video that answers the short's question.
- Check `feed.xml` parses (`python3 -c "import xml.dom.minidom; xml.dom.minidom.parse('feed.xml')"`), commit on `main`
  ("Add episode NN: <title>"), push.

- **Time the episode** (owner, Dec 17, 2026): instead of pushing to `main`, push that commit to `release/<UTC time>-epNNN` in the site
  repo and GitHub publishes it after that time, laptop or no laptop (`tools/release.md` there). archive.org can't be timed: upload first.
- **Start a set the next day** (owner, Dec 17, 2026): overlapping with another set's videos, or several on one day, is fine.

## After publishing

Record links and ids in the topic's `AGENTS.md` files (see `projects/epiplexity/videos/AGENTS.md` "Published"), then
commit the aiglainer branch.
