---
name: artifact
description: Make an artifact in Artifactory from a plain request: a social post, story, poster, flyer, postcard or other printed piece. Use when the person asks for a poster, an event graphic, an Instagram, LinkedIn or X post, a story, or a printed flyer, or says "artifactory".
---

# Artifact

Artifactory is an editor for artifacts at https://artifactory.codexfoundry.com. An artifact is any one piece: a social post, a story, a poster, a flyer, a postcard, a rack card. You choose the settings and hand back a link. The person opens it, edits it and downloads it as a PNG, a looping MP4 or a print-size PDF.

1. Read the request for five things: the title, what it is in one line, the place, the date and time, and what people should do.
2. Never make up a date, place, price, name or web address. If the title is missing, ask for it. Leave any other missing line out and say which ones are open.
3. Choose a design from the lists below. URL designs are social posts. IRL designs are printed pieces. If the request doesn't say which, ask.
4. If the person wants an object as the picture, call `find` on the artifactory server with `kind` set to `objects`. Otherwise leave it out, and the picture area stays empty for their own picture.
5. Call `artifact_link` with the settings. Give the person the link and list the lines that are still open.
6. For several sizes of one artifact, make one link for each size with the same words.

If the tools aren't available, build the address yourself:

`https://artifactory.codexfoundry.com/artifact?new=1&template=event&mark=LOW%20LIGHT&city=BROOKLYN&date=MARCH%2014`

The settings are `template`, `format`, `layout`, `object`, `mark` (title), `tag` (one line), `city` (place), `date`, `cta` (what to do) and `duration`. Every id is in https://artifactory.codexfoundry.com/artifactory.json.

## If you can drive a browser

Open the link and wait for the artifact to load. Then `await artifactory.set({mark:"LOW LIGHT"})` changes it and `await artifactory.png()` returns the finished picture. The full list is at https://artifactory.codexfoundry.com/llms.txt.

## Social posts (URL)

- `event`: Event. Instagram, Post, portrait
- `open-call`: Open call. Instagram, Post, portrait
- `exhibition`: Exhibition. Instagram, Story and Reels
- `save-the-date`: Save the date. Instagram, Post, square
- `talk`: Talk. LinkedIn, Post, landscape
- `launch`: Launch. X, Post, landscape
- `workshop`: Workshop. Instagram, Post, portrait
- `now-open`: Now open. Instagram, Post, portrait
- `hiring`: Hiring. LinkedIn, Post, square
- `news`: News. X, Post, landscape
- `last-days`: Last days. Instagram, Story and Reels
- `thank-you`: Thank you. Instagram, Post, portrait

## Printed pieces (IRL)

- `event-irl`: Event poster. Print, US, Poster, 18 × 24
- `open-call-irl`: Open call flyer. Print, US, Half Letter, flyer
- `exhibition-irl`: Exhibition poster. Print, US, Poster, 24 × 36
- `save-the-date-irl`: Save the date postcard. Print, US, Postcard
- `talk-irl`: Talk poster. Print, US, Tabloid
- `launch-irl`: Launch one-sheet. Print, US, One-sheet, 27 × 40
- `workshop-irl`: Workshop flyer. Print, US, US Letter
- `now-open-irl`: Now open sign. Print, US, Poster, 18 × 24
- `hiring-irl`: Hiring flyer. Print, US, Half Letter, flyer
- `news-irl`: News rack card. Print, DL, rack card
- `last-days-irl`: Last days poster. Print, US, Tabloid
- `thank-you-irl`: Thank you postcard. Print, US, Postcard

## What the server sees

It receives the settings you send and answers with a link. It stores nothing. The words are in the link itself, so don't put private details in a link that will be shared.
