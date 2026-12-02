# Track 1 overview deck

A 10-minute [Slidev](https://sli.dev/) deck that introduces the course: what participants will learn, the four-week voyage, the weekly rhythm, how results are checked, and the pre-start checklist. It's an overview only: the detailed tasks are in the [curriculum](../../docs/curriculum.md).

## Present it

You need Node.js. From this folder:

```sh
npm ci
npm run dev
```

The deck opens at <http://localhost:3030>.

| Key | What it does |
| --- | --- |
| Arrow keys or space | Next or previous slide and click |
| `P` | Presenter view: speaker notes with timings, the next slide and a timer |
| `F` | Full screen |
| `O` | Overview of all slides |

To keep your notes private, open the deck at <http://localhost:3030> on the shared screen (or share only that window in a call) and presenter view at <http://localhost:3030/presenter> on your own screen. The two stay in sync.

`npm run export` saves a PDF (it needs `playwright-chromium`). Animations show as a single frame.

## What's where

```text
slides.md          the slides and their speaker notes
global-top.vue     the voyage progress bar along the bottom of each slide
components/        the animated sea, voyage map and illustrations
styles/index.css   colours and layout, matching the course art
public/            the voyage chart and an Island Hopper screenshot
```

The art comes from this repository's [`docs/images/`](../../docs/images/) and island-hopper's `docs/screenshot.png`. Animations stop for anyone with reduced motion turned on.
