# Checks and delivery

## Before the long render
- `chk.py` prints `CHK [] 0`.
- Draft sheet, every scene: hero in frame, nobody cut by the edge or standing inside another, faces not covered by hats, hands or props, captions free, the joke is readable without sound.
- World sheet: no black patches, no plant in front of the lens, feet area free.
- mix.py done, `ffmpeg -i mix.wav -af ebur128 -f null -` near -14 LUFS.
- `shots.py`: every scene starts on its line; last scene ends 0.8-1.5 s after the last word.

## After the render
Open `sheet1.jpg` and `sheet2.jpg` and look at every picture. render.py also prints jumps (frame numbers, cuts are normal), frozen frames, black parts, loudness. Repair only the broken scenes (see traps in staging-guide.md).
Claude cannot hear: ask the person to listen once, above all to names and numbers.

## Hand over
1. The MP4 (1080x1920, 30 fps). 2. Title under 100 characters, ends with #shorts, contains the strange thing, promises nothing false. 3. Description: two lines of story, a short honest note (what is legend, what was simplified, dialogues invented), "AI voice and animation" line, subscribe line, hashtags. 4. Tags under 500 characters. 5. Source links. Never upload or publish by itself.
