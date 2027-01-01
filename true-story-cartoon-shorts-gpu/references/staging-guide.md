# Building the scenes

Contents: files of a project, order of work, cameras, sets, staging, persons, props, poses, sound, traps

## Files of a project (`studio/NAME/`)
| File | What |
|---|---|
| script.txt | narration exactly as spoken |
| vo.mp3, words.json | voice and word times `[{"text","start","end"}]` |
| env.npy | mouth opening taken from the voice: `python3 ../eng/env.py` |
| shots.py | scenes, times, cameras |
| world.py | which 3D sets |
| stage.py | acting, clothes, look |
| mix.py | sound, writes mix.wav |

All times in shots, stage and mix are **voice seconds** `v` (as in words.json). The engine divides by SP itself.

## Order
1. voice, words.json, env.npy. 2. shots.py from the word times (cut 0.05-0.1 s before the first word of a line). 3. world previews `python3 world.py SET prev` then `sheet.py world`. 4. stage.py scene by scene: `python3 ../eng/chk.py` (must say 0), `sheet.py draft`. 5. mix.py. 6. `render.py` in the background. Changing stage.py later costs minutes, changing cameras or sets costs a new 3D render, so settle those first.

## Cameras (`shots.py`)
World: metres, x right, y away from the camera, z up. Actors about 1.6 high, usually at y 6.5-8; camera at y 1.5-3, z 0.7-1.8, field of view 48-58 (vertical). Two keys give an eased move, three or more a curve. Always a small move: start off-axis (x +-1) and settle near 0. Look-at height about 1.0-1.2 keeps heads in the upper half and leaves the caption zone (82% of the height) free. `step`: frames between 3D pictures, 8-9 for fast moves, 10-12 normal, 13 for calm ones; fewer pictures = less render time, too few = smeared edges. Visible width at y 7 is only about x -1.6..1.6: check that nobody is cut off.

## Sets (`world.py`)
Ready ones: `references/sets-catalog.md`. Own set: copy the closest function from `sets/`, change it. Kit in `eng/wl.py` and `eng/wsets.py`: `meadow trees bushes bush flower grass horizon hills path_ water pebbles rock fence stonewall gable(house) bunting reeds box cyl ball quad mesh mat brick bw lamp emit sun grab place`. `meadow(bad=lambda x,y: ...)` keeps grass off paths. Thin the grass where feet stand. Outdoors end with `horizon();sun(4.6,(1,.93,.78),(.60,.76,1),1.25)`. Two surfaces at exactly the same height or depth give black stripes: offset by 0.01. The set lighting should be bright: warm sun, light blue shadow.

## Staging (`stage.py`)
`stage(s,f)` builds a new list each frame from `v`. Nothing is stored between frames, so everything must be a function of time. `K=Kit(L,t,v)`.

Persons:
```
K.Q('look',x,y,deg, expr='happy', talk=0, arms={'l':(side,forward,up),'r':(...)}, hold={'r':lambda k,u,w,S:spade(k,u,w)}, lean=0, nod=0, head=0, jump=0, seed=1, tol=.4)
walk(K,'look',[(v0,x0,y0),(v1,x1,y1)],face=170,expr='happy',arms=...)      feet stay on the ground; stands when two points are equal
```
`deg`: 180 faces the camera, 90 looks to screen right, 270 to screen left, 0 away. expr: calm happy joy smug proud shock sad angry think. `talk=1` moves the mouth with the real voice; only the character who speaks, only during the quoted words. Hands are metres from the feet: hanging `(.36,.12,.86)`, cheer `cheer(t,j)`, on the head `(.16,.16,1.42)`, reach forward `(.10,.45,1.05)`, salute right `(.20,.16,1.44)`. Arm changes are eased automatically. Give every person another `seed` or they blink together. `run=True,w=1,ph=v*12` runs on the spot; add movement in x or y.
Looks: `rig.LK['name']=dict(top,top2,leg|skirt,hair,shoe,hat,hc,must,vest,apron,glass,fat,female,short)`. Ready ones: gent lady boy sci farmer types, see the `LK` table in `eng/rig.py`.

Props and creatures: `references/props-catalog.md`. Place anything: `K.X(x,y,z,lambda c:NAME(c,size,K.t,...),tol=.5,sh=1,ext=(left,right,bottom,top))`. `tol` = how far (m) it may sit inside 3D things before it gets hidden: 0.3-0.5 on the grass, 3-4 for signs, thought clouds and sparkles that must never be hidden. `sh=0` no shadow. `ext` must contain the whole drawing or the shadow is cut. Big things: add `big=1.5` through `K.L.append(It(...))`, otherwise they are clipped at about 3.6 m.
New prop: a function `name(c,s=1,t=0,...)` with `k=Cv(c)`; `k.path(points,'#colour',line,closed,smooth)`, `k.oval(x,y,rx,ry,'#colour',line)`, `k.line(points,width,'#colour')`, `k.shade(path,dx,dy,strength)`. Ink line .04-.05 per metre, bright flat colour, one soft shade, a face from `props9._face(k,x,y,scale,t,seed,expr,talk)` if it should act. Put them into the project's stage.py.

Timing helpers: `U(v,a,b)` 0..1, `sm(x)` soft, `pop(a,v)` springy appear, `hopz(q,h)` jump arc, `poof(K,x,y,z,a,v)`, `zzz`, `K.swarm` butterflies, `lerp`.
Look per scene: `CFG[id]=(mood,haze,tint,light,shadow,wind[,(focus distance,blur)])`; moods day night dusk sunset golden gold hot dark space. `light('s41','gaon')` returns the right line. Indoors: id into BLOB, shadow 0. FADE = soft change at a new place or time. SHAKE = impacts.

## Acting rules
- Something happens in the first half second of every scene and something else 0.8-1.5 s later. A pose never stands still longer than a second: sway, blink, look, hop.
- React first, then act: eyes, then head, then body. Anticipate a jump with a lean.
- Everybody in the picture reacts to the event, each with a different expression.
- Objects have faces only when they are the hero or the joke.
- No explaining text on screen. Captions come from words.json by themselves.

## Sound (`mix.py`)
`music('fun'|'sneaky'|'sad'|'grand',-23.5)` or an mp3 in `studio/snd`. `seg(S_['meadow'],from,to,gain)`; built-in names: meadow night sea river wind rain crowd laugh street engine rocket mill flies chew brass hens pig crows moo dog baa. A file `snd/NAME.mp3` replaces the built-in one. Hits: `add(pop(500),v(3.2))`, `thud(freq,gain)`, `clank(freq)`, `bell(freq)`, `whoosh()`, `swish()`, `puffs()`, `tone([(freq,amp)],length,decay,gain)`. One clear effect for each visible action, on its exact second, quieter than the voice.

## Traps already paid for
- Never name your own functions like the engine's (load splat gather basis bg sky ease frame final paste keys cam W H D): comp.py stops and tells you.
- A lambda inside a loop must bind its variable: `lambda c,j=j: ...`.
- A drawing function must restore the canvas (`c.save()` / `c.restore()`).
- `hold` functions get `(k,u,w,S)`; use `k.c` for the canvas.
- Two persons with the same look and seed closer than 0.45 m share their arm easing: change the seed.
- Signs above y 6 with tol under 2 vanish behind trees.
- After a camera or set change delete `keys/SCENE_*`; after a stage change delete `seg/NN.mp4` of that scene (and the next one if it fades in); after a sound change only rerun mix.py; then run render.py again.
