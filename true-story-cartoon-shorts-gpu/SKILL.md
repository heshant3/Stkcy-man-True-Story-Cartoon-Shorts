---
name: true-story-cartoon-shorts-gpu
description: The GPU (Apple Metal) version of true-story-cartoon-shorts, same look, much faster render on Apple silicon. Makes funny true-story animated Shorts (cartoon characters in lush 3D worlds, Hindi or English) from story to finished MP4, with 5 ready stories. Use for "true story gpu", "new story", "नई कहानी" or story Shorts.
---

# True Story Cartoon Shorts GPU

**On this Mac, first in every shell:** `source ~/.local/share/true-story-cartoon-shorts/venv/bin/activate` (own Python 3.13 with bpy). Run `scripts/setup.sh` only inside it. Studio folder: `videos/true-story-studio-gpu` (pass its full path as the second argument of new_project.py).

**What is fast here:** Blender renders and denoises on the GPU (`gpu()` in eng/wl.py; `TS_DEVICE=CPU|GPU|BOTH`), while `eng/auto.py` draws the characters on several CPU processes at the same time (`TS_WORKERS=n`, default fits cores and memory) with compiled pixel loops (`eng/fastk.py`). Run only one 3D render at a time: a second GPU job, also from another chat, makes both several times slower. Check with `ps -axo %cpu,command -r | head` before starting. render.py keeps a live page in `studio/NAME/progress.html`: open it in the browser pane right after the start.

Vertical 55-75 s stories: ink-outlined round-headed cartoon characters act inside bright 3D sets (real grass, sun, moving camera), lips follow the voice, small captions with the active word in yellow. Everything is made by code: Blender renders the empty sets, a 2D rig draws the actors, a mixer adds sound. The engine, 133 ready sets, about 240 props and characters, built-in music and effects, and 5 researched stories are included.

`assets/look.jpg` shows the target look: open it before the first video.

## What the person may ask

| They say | Do |
|---|---|
| "new story", "नई कहानी", "ek nayi kahani do" | Research a brand-new true story (never one of the five, never one in `USED.md`) following `references/story-formula.md`, give the narration, the scene board in short and the title. Then offer to make the video. If they asked for a video, go straight on. |
| "5 stories", "ready stories" | List the five below, one line each. |
| "make story 3", "कहानी 3 की वीडियो बनाओ" | Make the video from `stories/03_*.md`. |
| their own story or topic | Check the facts, rewrite it with the formula, make the video. |
| "test", "demo" | Render the starter project unchanged (12 s, robot placeholder voice): setup, new_project, then inside the project `python3 ../eng/env.py; python3 mix.py`, then render.py. About 1 minute on the M5 when nothing else renders; proves that everything is installed. |

Ready stories: 1 the penguin who is a Major General, 2 the country that changed road sides in one morning, 3 the trees that grew spaghetti, 4 the pigeons who took photos before drones, 5 melted chocolate and the first microwave. Many people have these same five, so say once that a new story is the better choice for a channel that wants to be unique.

Answer in the person's language, in plain words. Ask at most two things before starting, and only if unknown: story language, and which voice. Otherwise decide and go.

## Making a video

1. **Set up** (first time): `bash scripts/setup.sh`. It needs internet access to the Python package site. If something is missing, say exactly what and which address must be allowed; do not switch to another style silently.
2. **Project**: from the working folder `python3 <skill>/scripts/new_project.py NAME [studio folder]` creates `studio/` (engine, sets, scripts) and `studio/NAME/` (a small working example to overwrite). Work only there, the skill folder may be read-only.
3. **Story**: final narration into `script.txt`. Re-open the sources of any fact that is spoken.
4. **Voice**, first that applies:
   - a connected voice tool (ElevenLabs or similar): one take, the person's chosen voice, expressive model; then its transcription with word times into `words.json`. It costs their credits, so say so once and never regenerate without being asked;
   - the person's own recording as `vo.mp3` (a phone in a quiet room is fine): `python3 scripts/align.py studio/NAME` estimates the word times (usually within 0.1 s, check a few after commas);
   - nothing yet: `align.py studio/NAME --scratch` makes a robot placeholder, so the whole film can be planned free of charge. Never deliver it as the final voice.
   Only use a voice the person owns or may use.
   Then `python3 ../eng/env.py` inside the project.
5. **Plan and stage**: read `references/staging-guide.md` completely before writing shots.py, world.py, stage.py. Choose sets from `references/sets-catalog.md` and the pictures `assets/sets_*.jpg`; choose props from `references/props-catalog.md` and look at them with `scripts/prop_sheet.py`. Study one finished project in `examples/` first: it shows how dense the acting has to be (a new action about every second). Draw missing hero props yourself in the same line style.
6. **Sound**: mix.py, one effect for each action.
7. **Check** with `references/checks-and-delivery.md`. Look at the draft sheet with your own eyes and fix it before rendering.
8. **Render** in the background from `studio/`: `python3 scripts/render.py NAME out/NAME.mp4`. About 250 3D pictures for 70 s; on the M5 the 12 s demo (37 pictures) takes about 55 s, so expect roughly 5 minutes for 70 s (estimate, heavy sets take longer). It continues where it stopped, so run the same line again after a time limit. `--status` shows progress. Tell the person the expected time once, then report only when it is ready.
9. **Deliver** MP4 + title, description with an honest note, tags, sources. Note the topic in `studio/USED.md`. Never publish.

Short on time or credits: a 15-20 s version with 5 scenes shows the style in a few minutes.

## Quality bar
- The first frame is already strange and moving. The viewer understands the story with the sound off.
- Every scene has its own idea; no two neighbouring scenes share set, framing and pose.
- Everybody walks on the ground with real steps, looks where they go, reacts to what happens.
- Only true stories, with legends called legends. No real person's likeness, no logos, no lyrics, no known cartoon characters.
- The example projects are published videos: learn from them, do not publish copies.

## Files
`stories/` five stories, `references/` formula, staging, sets, props, checks, `examples/` two complete projects without audio, `template/` starter, `eng/` engine, `sets/` 3D sets, `scripts/` setup, new_project, pick, align, prop_sheet, sheet, render.
Font: Baloo 2, SIL Open Font License.
