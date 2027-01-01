# Props and characters you can call
Generated from the engine. `c` = canvas (metres, y up, origin at the feet or as stated), `k` = `Cv(c)`, `t` = `K.t`. Functions with `(k,u,v,...)` are made to be held: `hold={"r":lambda k,u,w,S:NAME(k,u,w,...)}`. Functions with `(c,pr,x,y,z,h,...)` are 3D-posed animals: use their wrappers below. Look at any of them first: `python3 scripts/prop_sheet.py out.png "penguin(c,.8,t,medals=3)" ...`

Wrappers from the staging kit (they place the prop in the world and give it a shadow): `K.Q` person, `walk` person on a path, `K.cow K.ant K.cat K.fly K.swarm`, `Pg Pgo` pig, `Pet Petgo` cat/dog, `Hs Hsgo` horse, `Hn Hngo` hen, `Be` bee, `La` larva, `Pf` puffin, `Bt` bat, `Bakri` sheep, `Mq mqs` mosquitoes, `zzz`, `poof`. Everything else: `K.X(x,y,z,lambda c:NAME(c,...),tol=.5,sh=1)`.

Persons (`rig.LK` keys, more can be added): see staging-guide.md.

## props: basics: weevil, sheep, mower, hearts, dust
- `pop(a, v, d=0.18)`
- `slam(a, v)`
- `mouth(k, x, y, w, h, o, rd, lw=0.016, smile=0.3, tongue=True)` lip-synced mouth: o open 0..1, rd round 0..1
- `eye(k, x, y, r, gx=0, gy=0, lid=0, bk=False, happy=False, lw=0.016, fs=1)`
- `weevil(c, pr, x, y, z, h, S=0.5, t=0, ph=0, w=0, expr='happy', talk=0, fly=0, pollen=0, arms=None, head=0, nod=0, jump=0, seed=0, hold=None, lean=0, feet=True)`
- `crawler(c, t, S=0.3, ang=0, seed=0, pol=0.4)` weevil seen from above, climbing a flower
- `bunch(c, s=1, ripe=1, seed=1, face=None, t=0)`
- `trunkface(c, t, mood='love', seed=0)`
- `heart(c, s, a=0, colr='#ff4f6a')`
- `dust(c, q, r=1, n=26, seed=0, colr=('#ffd84a', '#ffe98a', '#f7c62e'), cloud=True)` expanding pollen puff, q 0..1
- `crate(c, op, t)`
- `rice(c)`
- `subs(c)`
- `spark(c, s, colr='#fff6b0')`
- `sheep(c, pr, x, y, z, h, S=1, t=0, ph=0, w=0, expr='calm', talk=0, head=0, graze=0, munch=0, seed=0, jump=0, hat=None, hold=None)`
- `mower(c, pr, x, y, z, h, roll=0, t=0, S=1, parts=None, jump=0, rot=0)` parts: dict(name->0..1) for the assembly shot
- `clip_(c, t, n=20, r=0.7, seed=0, cc=('#7cc63a', '#4f9e24', '#a5dc5a'))`
- `scythe(swing)` hold function for the right hand; swing angle in rad, drawn through rig.CUR
- `scy_arms(a)`
- `tripface()`
- `weevil(c, pr, x, y, z, h, S=0.5, **k)`

## props2: ants, cow, caterpillar, butterfly, train, camel
- `ant(c, pr, x, y, z, h, S=0.5, **k)`
- `cow(c, pr, x, y, z, h, S=1, t=0, ph=0, w=0, expr='calm', talk=0, head=0, graze=0, munch=0, seed=0, jump=0, cola='#f6efe2', colb='#8a4a2c', bell=1, roll=0, calf=0)`
- `cater(c, pr, x, y, z, h, S=0.4, t=0, go=0, expr='happy', talk=0, feel=0, munch=0, seed=0, lift=0, jump=0, n=6, rx=0)`
- `grub(c, s=0.2, t=0, seed=0, sad=0)`
- `butter(c, S=1, f=0, ang=0, face=1, colr='#5aa6ee', al=1.0)`
- `net(k, u, v, S, a=-20)`
- `glassm(k, u, v, S)`
- `note(c, s=1, colr='#ffd23f')`
- `shades(k, x, y, r)`
- `loco(s, f, t, roll=0, col1='#2f6b4a', puff=True)` twin-boiler engine sitting astride the rail; f = front of the engine, extends back 3.4
- `coach(s, f, L=3.0, col1='#7a2f3a', cream='#f3e6c4', ppl=None)` closed coach in two halves hanging either side of the rail; front at f
- `wagon(s, f, L=2.4, colr='#a9743a')` open wagon: a tray on either side of the rail
- `smoke(c, t, n=7, s=1, seed=0, colr='#f4f1ea')`
- `camel(c, pr, x, y, z, h, S=1, t=0, ph=0, w=0, load=1, expr='smug', swing=0, seed=0)`

## props3: pig, bat, mosquito, camera, paper, sweat, splash
- `pig(c, pr, x, y, z, h, S=1, t=0, ph=0, w=0, expr='happy', talk=0, head=0, nod=0, seed=0, jump=0, cola='#d98a4e', colb='#b5662f', run=0, wild=0, tusk=0, munch=0, shade_=0, glass=0, wet=0, lie=0, roll=0, bow=0)`
- `bat(c, S=0.5, t=0, seed=0, mode='fly', expr='happy', talk=0, look=0, item=None, al=1.0, flap=11, col_='#6b4f7a', ears=1)`
- `suitcase(k, x=0, y=-0.62, cc='#b5533a')`
- `farbat(c, s, t, seed)`
- `mosq(c, s=0.12, t=0, seed=0, expr='smug', ang=0)`
- `sparrow(c, S=0.3, t=0, seed=0, face=1, cool=0, talk=0)`
- `ham(c, s=0.2, sw=0)`
- `mic(k, u, v, S, a=25, L=0.55)`
- `tvcam(k, u, v, S, d=1)`
- `photo(k, u, v, S)`
- `paper(k, u, v, S, pic=None, w=0.3, h=0.4)`
- `pigface(k, x, y, r, cc='#d98a4e')`
- `dart(c, s=1, ang=0)`
- `sweat(c, t, seed=0, s=1)`
- `splash(c, q, r=1, n=16, seed=0)`
- `ripple(c, t, r=1, seed=0, n=2)`
- `gramo(c, s=1, t=0, on=1)`
- `axe(k, u, v, S, a=0)`
- `plank(c, L=0.6, a=0)`
- `hangp(c, pr, look, x, y, z, h, t, s=1, **k)` a person hanging head-down from height z

## props4: cat and dog, horse, tractor, kite, small train, crown, clock
- `pet(c, pr, x, y, z, h, S=0.5, t=0, kind='cat', look='tabby', ph=0, w=0, run=0, sit=0, lie=0, expr='happy', talk=0, head=0, nod=0, seed=0, jump=0, hat=None, bag=0, munch=0, ear=0, paw=0, hold=None, sad=0, low=0)` cat or dog, scale S: about 1.05*S tall at the head standing. sit: upright on the haunches
- `horse(c, pr, x, y, z, h, S=1, t=0, ph=0, w=0, expr='calm', talk=0, head=0, nod=0, seed=0, jump=0, cola='#b5713a', mane='#3a2418', tap=0, munch=0, harness=0, sock='#f4ead8', hat=None, down=0)`
- `tractor(c, pr, x, y, h, t, spin=0, col1='#d8432f')`
- `rifle(k, u, v, a=0, s=1, mag=1)`
- `magz(k, u, v, a=0, s=1)`
- `crown(k, u, v, s=1)`
- `clockf(k, u, v, r, hh, mm)`
- `poster(k, u, v, s=1, face=None)` no words: his crowned face over the island, a noon clock
- `kite(c, s=1, t=0, seed=0, col1='#e8432f', col2='#ffd23f', face=1, tail=1)`
- `strain(c, pr, x, y, h, t, z=0, spin=0, smk=1)` small old steam engine with a tender, front at local f=+1.4
- `rcar(c, pr, x, y, h, col1='#7a2f3a', z=0, L=2.6)`
- `buggy(c, pr, x, y, h, spin=0, col1='#7a2f3a')`

## props5: bee, larva, beetle, hen, puffin
- `larva(c, S=0.2, t=0, seed=0, ang=0, expr='happy', talk=0, look=0, wave=0, col1='#f2933c', item=None, w=1)` a tiny long-legged orange larva seen from the front/above, upright
- `ball(c, S=1, t=0, seed=3, eyes=1, n=46, bow=0, wig=1, smile=0)` hundreds of larvae squeezed into one bee-sized ball
- `bee(c, S=0.9, t=0, seed=0, d=0, expr='happy', talk=0, fem=0, riders=0, fly=1, arms=None, ang=0, item=None, look=None, munch=0)` fuzzy digger bee, facing the viewer, turned by d (-1 left .. 1 right)
- `bbeetle(c, S=1, t=0, seed=0, d=0, expr='happy', talk=0, walk=0, wave=0, up=0)` big soft-bodied blue-black blister beetle, front three-quarter view
- `hen(c, pr, x, y, z, h, S=0.5, t=0, ph=0, w=0, expr='happy', talk=0, head=0, peck=0, seed=0, jump=0, cola='#f7f1e4', colb='#d9c7a4', spec=0, lens='#ff4f6a', lift=0, flap=0, mark=0, rooster=0, hat=None, sit=0)` spec: 0 none, 1 clear glasses, 2 red glasses; lift 0..1 lenses flipped up; peck 0..1 head down
- `puffin(c, S=0.5, t=0, seed=0, d=0, expr='happy', talk=0, mode='stand', hat=None, item=None, arms=0, sad=0, flap=16, ang=0)` puffin standing, front view turned by d; mode fly spreads the wings. feet at y=0

## props6: letters, ships, wave postman, cross, tick, bulb, question mark, spoon, stone, floating
- `letter(k, u, v, s=1, a=0, seal=1)`
- `mboat(c, s=1, open_=0, item=None, blad=0, a=0, sail=0, words=0, wc='#c98f52')` little wooden St Kilda mail boat, side view, waterline at y=0
- `hatch(c, s=1, q=1)` top view of the lid with the two carved words; q = how much is carved
- `buoy(c, s=1, a=0, bottle=1)`
- `bott(k, s=1, note=1)`
- `pcap(k, x, y, s=1)` postman cap
- `wavec(c, t, s=1, expr='happy', talk=0, cap=1, item=None, look=0, salute=0)` the ocean as a postman: a wave with a face
- `cross(c, s=1)`
- `tick(c, s=1, cc='#4fae40')`
- `bubble(K, x, y, z, fn, s=1, side=-1, tail=1)`
- `bulb(c, s=1)`
- `qmark(c, s=1, cc='#ffd23f')`
- `sship(c, s=1, a=0, kind='sail', t=0, smk=1)` ship, waterline at y=0: kind sail (wooden three master) or steam or gun (modern)
- `spoon(c, s=1, a=0, expr=None, talk=0, t=0, legs=0, walk=0, num=0, fancy=0, arms=0, look=0)` teaspoon standing up; bowl on top. origin at the foot
- `stone(c, s=1, a=0, seed=0, face=0, t=0)`
- `spark4(c, s=1, cc='#fff6b0')`
- `afloat(K, x, y, fn, z=0, amp=0.05, sp=1.6, ph=0, w=1.1, roll=4, tol=2.0, foam=1, dip=0.0)` anything that floats: bobs, rolls, is cut at the water line and gets a ring of foam

## props7: chewing gum, food, cleaner, stomach, clock, scissors
- `gumc(c, S=0.5, t=0, seed=0, expr='happy', talk=0, arms=None, shade_=0, ang=0, sq=0, legs=1, w=0, ph=0, cc='#ff86bb', look=0, ring=0, jag=0)` chewed gum fellow; origin at the feet, about 1.0 S tall
- `dropc(c, S=0.3, t=0, seed=0, expr='happy', cc='#9fd83a', talk=0, arms=None, bite=0, flip=1)` acid drop fellow, origin at the bottom
- `burger(c, s=1, m=0, t=0, face=1)` m 0..1 melted; origin centre bottom
- `fries(c, s=1, m=0, t=0)`
- `cube(c, s=0.12, cc='#ffffff', sm=0)`
- `leafm(c, s=0.2, cc='#5cc26a')`
- `pill(c, s=0.16, cc='#ffa02e', sm=1)`
- `villus(c, S=1, t=0, seed=0, expr='happy', talk=0, item=None, arm=None, cc='#ff8fa8', bend=0, look=0)` a soft finger with a face; origin at the root
- `crewc(c, S=0.6, t=0, seed=0, expr='happy', talk=0, broom=1, swing=0, flip=1, point=0)` round blue cleaner with a hard hat and a broom; origin at the feet
- `stomc(c, S=1, t=0, expr='happy', talk=0, arms=None)` the stomach himself; origin centre
- `calp(c, s=1, cc='#e0403a', x=0)`
- `clockc(c, r=0.4, a=0, b=0)`
- `scis(c, s=1, o=20)`
- `tlight(c, s=1, on=0)`

## props8: ant army, siren, germs, coins
- `siren(c, s=1, t=0)`
- `plus(c, s=1, cc='#2fae5a', bg=1)`
- `germ(c, s=0.1, t=0, seed=0, expr='evil')`
- `gloop(c, s=0.12, t=0)`
- `rupee(c, s=1)`

## props9: grass blade, cloud, bug, flower boss, egg, crow, masks
- `bladec(c, S=1, t=0, seed=0, expr='happy', talk=0, arm=None, bend=0, cut=0, cc='#6cc63a', look=0, item=None, h=1.5, ooze=1)` grass blade fellow; origin at the root; cut=1: top sliced off
- `cloudc(c, s=1, t=0, seed=0, cc='#9be04a', expr=None, talk=0, al=1.0, look=0, arms=0, point=0)` puff of smell; centre origin, about 1.1 s wide; expr=None: no face
- `geo(c, S=0.9, t=0, seed=0, expr='happy', talk=0, arms=None, w=0, ph=0, look=0, ang=0, item=None, bib=0, shade_=0, jump=0, cc='#8c98a8', flip=1, feel=1)` big-eyed bug standing up; origin at the feet
- `flo(c, S=1, t=0, seed=0, expr='happy', talk=0, arms=None, look=0, ang=0, stem=0.9, item=None, hat=None)` tobacco plant boss: white star flower face on a green stem with leaf arms; origin at the stem foot
- `egg(c, s=0.1, shine=1)`
- `crow(c, S=0.6, t=0, seed=0, face=1, mode='stand', expr='happy', talk=0, caw=0, ring=0, wing=0, peck=0, w=0, ph=0, flap=9, ang=0, item=None, hat=None, young=0, al=1.0, look=0.3)` crow, side view, looks to +x (face=1). mode stand/fly/net. wing 0..1 raised wing used as a hand
- `fcrow(c, s, t, seed)`
- `maskh(kind='cave', side=1)` hold function: draws a mask that follows the head of the person drawing it. use as hold={'l':('over',maskh())}
- `maskf(k, x, y, S=1, kind='cave', sq=1.0, t=0)`
- `nut(c, s=0.1)`

## props10: tennis ball, hats, racket, mouse
- `ballc(c, S=0.6, t=0, seed=0, cc='#e2f23a', expr='happy', talk=0, arms=None, legs=1, w=0, ph=0, look=0, roll=0, sq=0, hat=None, hole=0, shade_=0, band=0, item=None, face=1, al=1, glow=0)` tennis ball fellow; origin at the feet; body radius .5 S
- `tophat(k)`
- `hardhat(k)`
- `crownh(k)`
- `racket(k, u, v, a=0, s=1)`
- `mouse(c, S=0.5, t=0, seed=0, expr='happy', talk=0, arms=None, peek=0, look=0, item=None)` harvest mouse, front view; origin at the feet; peek=1: only head and paws (origin at the chin)
- `tvpic(c, w, h, t, mode='match', ball=1)` the picture on the tv; centre origin

## props11: striped cow, fly, paint
- `zcow(c, pr, x, y, z, h, S=1, t=0, **k)`
- `flyb(c, S=0.3, t=0, seed=0, expr='evil', talk=0, ang=0, look=0, arms=None, flap=1, item=None, spin=0, hat=None)` biting fly fellow, front view, centre origin, about 1.1 S wide
- `pbucket(k, u, v, s=1, cc='#ffffff')`
- `pbrush(k, u, v, a=0, s=1, cc='#ffffff')`
- `stomtr(c, s=1, t=0)` little plastic stomach on a wooden stand

## props12: 360 camera, woolly sheep, camera car, kayak, bike, phone, map pin
- `cam360(c, s=0.3, t=0, on=1, solar=1)` round camera on a little pole with a solar panel; origin at the foot
- `bcam(S, t, **k)`
- `woolly(c, pr, x, y, z, h, S=1, t=0, cam=0, **k)`
- `svcar(s, f, t, spin=0, cam=1, col1='#ffffff')` camera car on a Solid s, frame f (origin on the ground, forward = +f)
- `kayak(c, s=1, t=0, pad=1)`
- `paddle(k, u, v, a, s=1)`
- `barrow(c, s=1, roll=0)` wheelbarrow side view, moves to +x; origin under the wheel axle
- `bikep(c, s=1, roll=0)` bicycle side view to +x; origin on the ground at the middle
- `handset(c, s=1, fn=None)` a phone / screen frame with a picture inside, centre origin
- `grasspic(c, t, mode=0)`
- `pin(c, s=1, cc='#e8432f')`

## props13: flying saucer, alien, crop, plank, magnifier, mug
- `saucer(c, s=1, t=0, beam=0, al=1.0, drv=None, H=3.0)`
- `alien(c, S=0.6, t=0, seed=0, expr='happy', talk=0, arms=None, look=0, body=1)` origin at the neck; green, big head
- `stalk(c, h=0.85, bend=0, seed=0, t=0, n=7, s=1.0)` a tuft of green-gold wheat, bend 0 upright .. 1 flat to the right
- `board(c, w=1.1, hl=None, hr=None)` plank on the ground, origin its middle; ropes to the hands
- `plk(k, u, v, a=78, L=1.35)` plank carried upright in a hand
- `wireloop(c, s=1)`
- `magn(k, u, v, s=1)`
- `odo(c, v, s=1, t=0)` odometer rolling fast: only digits turning
- `mugb(k, u, v, s=1)`
- `ringic(c, r=0.2, kind=0, s=1)`

## props14: banana, fungus, watering can, snow
- `bana(c, S=1, t=0, seed=0, cc='#ffdc3a', expr='happy', talk=0, arms=None, legs=1, w=0, ph=0, look=0, ang=0, lean=0, big=0, hat=None, must=0, sick=0, item=None, spots=2, shade_=0, peel=0, sq=0, bow=0, head=0)` banana fellow; origin at the feet, about 1.55 S tall; crescent opening to the right
- `fung(c, S=0.5, t=0, seed=0, cc='#8f5fd0', expr='evil', talk=0, arms=None, boss=0, look=0, ang=0)` fungus villain: a purple mushroomy blob with threads for legs; origin at the ground
- `sprout(c, s=1, t=0, roots=1, g=1.0)` little banana sucker
- `wcan(k, u, v, s=1, a=0, t=0, pour=1)`
- `snowf(c, t, n=26, w=1.2, h=1.4, seed=0)`
- `tube_(k, u, v, s=1, cc='#7fe06a')`

## props15: head and shoulders, rocket, tv screen, parachute, flag, sign post, bag, wrench
- `bust(c, s=1, t=0, seed=0, expr='happy', talk=0, look=0, hat=None, top='#f39a2e', must=0, hair='#6b3a22', glass=0, body=1)` head and shoulders, origin at the chin; head about .62 s wide
- `rocketc(c, s=1, t=0, fire=0, who=None)` toy Soyuz: origin at the nozzles, about 9.2 s tall
- `plume(c, q, s=1, t=0, seed=0)`
- `tvs(c, w=1.3, h=1.1, t=0, fn=None, noise=0, bg='#ffe3a0')` retro video screen, centre at origin
- `chute(c, s=1, t=0, who=None)` capsule under an orange and white parachute, origin at the capsule foot
- `sandw(c, s=1, a=0)`
- `apple(c, s=1, a=0)`
- `blobw(c, s=0.1, t=0, seed=0, cc='#8fd4ff')`
- `flagp(c, s=1, t=0, seed=0, c1='#3f7fd8', c2='#ffd23f', kind=0, H=1.3)` made-up flags only
- `signp(c, s=1, fn=None, w=1.0, h=0.52, cc='#fff3d0', H=1.35)`
- `soupb(k, u, v, s=1, t=0)`
- `purse(k, u, v, s=1, op=1)`
- `lolly(k, u, v, s=1)`
- `wrench(k, u, v, a=0, s=1)`
- `handbag_(c)`

## props16: bells, battery, padlock, phone, umbrella
- `belle(c, r=0.21, t=0, seed=0, expr='happy', talk=0, look=0, shake=0, cc='#f2b83a')` brass bell fellow, origin at the hanging point
- `steelb(c, r=0.085, t=0, seed=0, expr='happy', talk=0, look=0, arms=0, cc='#cfd8e0')`
- `pilet(c, h=0.62, w=0.105, lab=0, face=None, t=0, crack=0)` dry pile tube, origin at the bottom; sulfur-yellow
- `sgn(c, s=0.16, plus_=1)`
- `swing(tv, amp=1.0)` -1..1, a hit every half second of voice time
- `oxbell(c, S=1, t=0, x=0, le='happy', re='happy', lt=0, rt=0, ls=0, rs=0, be='happy', btalk=0, sig=None, glass=1, hl=0, pf=None, alive=1, barm=0, bsign=0, q=0, open_=0)` the whole apparatus on its wooden foot; origin at the foot; x = ball -1 (left bell) .. 1
- `oldbat(c, S=1, t=0, expr='happy', talk=0)` very old battery with moustache, glasses and a stick
- `lockp(c, s=1)`
- `phonec(k, u, v, s=1, dead=1, t=0)`
- `canop(k, u, v, s=1, a=0)`

## props17: old motor car, dice, potion, dust cloud, well, trophy
- `motor(c, pr, x, y, h, t=0, roll=0, col1='#d8402f', ppl=(), z=0, shake=1)` open 1900s car, nose = heading. ppl: [(side,'f'|'b',look,kw)]
- `card(c, n=4, s=1)` round paddle with a numeral
- `bagp(k, u, v, s=1)`
- `die(c, s=0.14, a=0, n=5)`
- `potion(k, u, v, s=1, t=0)` glass with an odd green drink
- `dustc(c, t, s=1, seed=0, n=6, al=1.0, cc=(236, 205, 150))` rolling dust cloud
- `well(c, s=1, t=0)` little stone well with a bucket
- `trophy(c, s=1)`

## props18: leaning tower, soft soil layer, lead, drill, barrier, house, hammer, shield
- `tface(k, x, y, s, t, seed, expr, talk, look=0)`
- `pisa(c, S=1, t=0, floors=8, lean=4, bend=2, expr='happy', talk=0, look=0, arms=None, found=0, seed=1, drop=0, face=1, sway=0, lock=0, fs=1.0)` the tower; origin at the middle of its foot; lean in degrees to the right
- `mush(c, W=2.6, H=1.25, t=0, sq=0, amp=1.0, sp=3.0, expr='happy', talk=0, shades=0, arms=None, cc='#b98f6a', face=1, look=0)` wobbly soft layer, top edge at 0
- `leadb(c, w=0.62, h=0.2)`
- `drillp(c, L=2.4, a=-35, spin=0, soil=0, t=0)` long drill pipe entering from the upper left; the tip is at the origin
- `barrier(c, s=1, q=1)`
- `level_(c, s=1, a=0, b=0)` spirit level, bubble offset b
- `house(c, s=1, sh=0, cr=0, expr='shock', t=0)` small stiff house that cracks
- `shieldp(k, u, v, s=1, cc='#e8432f')`
- `spear(k, u, v, s=1)`
- `hammr(k, u, v, s=1, a=0)`

## props19: sea bird, droppings, money, rock, aeroplane, sports car, podium, piggy bank, tomato plant, spade, easel
- `pakshi(c, S=0.5, t=0, seed=0, fly=1, expr='happy', talk=0, face=1, flap=9, ang=0, cap='#2f3f5a', squat=0)` white sea bird, about 1.6*S wide in flight, feet at 0 when standing
- `drop(c, s=0.1)`
- `pile(c, s=1, t=0, face=0, expr='smug', talk=0, tiers=3)` soft white swirl heap, base at 0, about 1.2*s wide
- `coin(c, s=0.1, a=0)`
- `cash(k, u, v, s=1, a=0)`
- `mbag(k, u, v, s=1, cc='#e0b46a')`
- `rockf(c, s=1, t=0, expr='happy', talk=0, look=0, crown_=0, seed=0, face=1, web=0)` the famous lump, base at 0, about .62*s wide
- `plane(c, s=1, t=0, face=1, who=(), prop=1, sad=0, col1='#3f8fe0', pil=None, tail=1, sq=0)` side view airliner, nose at +x when face=1, length ~4.2*s, wheels at 0. who: {window index: bust kwargs}
- `scar(c, s=1, t=0, face=1, roll=0, cc='#f0392b', bow=0, sq=0)` low red sports car, length ~2.9*s, wheels at 0
- `stuck(c, t, s=1)` seat and kicking legs poking out of a car window
- `podium(c, s=1)`
- `odrum(c, s=1)`
- `piggy(c, s=1, t=0, expr='happy', ph=0, jump=0, slot=0)`
- `tplant(c, g=1, t=0, seed=0, n=6)` tomato plant, g 0..1 grows from seedling to giant
- `spade(k, u, v, a=0, s=1)`
- `barrel(c, s=1)`
- `moth(c, s=0.1, t=0, seed=0)`
- `flysk(c, s=1)` easel with a flying machine sketch
- `drape(c, W, H, sd, t)` one theatre curtain panel from the side, sd=-1 left

## props20: five ready stories: penguin, sword, pigeon, spaghetti tree, tin, 60s car, bus, road sign, milk carton, radar tube, chocolate, popcorn, microwave, kettle, explosion
- `penguin(c, S=0.5, t=0, seed=0, d=0, expr='happy', talk=0, ph=0, w=0, medals=0, band=0, hat=None, arms=0, ang=0, jump=0, salute=0)` king penguin, front view turned by d (-1..1); feet at 0, about 1.75*S high. ph/w waddle, medals 0..4, band: badge on the flipper, hat None|'cap'|'crown', arms 0..1 flippers out, salute 0..1
- `sword(k, u, v, a=90, s=1)`
- `pigeon(c, S=0.5, t=0, seed=0, fly=1, expr='happy', talk=0, face=1, flap=11, ang=0, cam=0, bag=0, fat=0, flash=0, cc='#9fb0c8')` pigeon, side view, looks to +x (face=1); about 1.6*S wide in flight, feet at 0 when standing. cam: chest camera, bag: tiny medicine bag, fat 0..1, flash 0..1
- `spagtree(c, s=1, t=0, g=1.0, n=34, seed=0, pick=0, face=0, expr='happy', talk=0)` spaghetti tree, base at 0, about 2.5*s high and 2.3*s wide; g 0..1 pasta length, pick 0..1 share already picked
- `spag(k, u, v, s=1, t=0, n=7, L=0.62)` a handful of long spaghetti hanging from the hand
- `saucetin(c, s=1, t=0, sprig=1)` tin of tomato sauce with a sprig of spaghetti planted in it
- `car60(c, s=1, t=0, face=1, roll=0, cc='#ffd23f', who=None, expr=None, sq=0, talk=0)` rounded 1960s car, side view, about 2.7*s long, wheels at 0; who(c) is drawn in the window; expr gives the front a face
- `bus60(c, s=1, t=0, face=1, cc='#e8583a', roll=0, door=0)` city bus side view, 3.6*s long; door 0..1 draws a second door being added
- `rsign(c, s=1, kind='right', a=0, H=1.35, bag=0)` road sign on a post, base at 0. kind: right|left|swap|H (sixties style switch emblem). bag 0..1: covered with a black sack
- `carton60(c, s=1, t=0, expr=None, talk=0)` milk carton with the switch emblem
- `briefs(c, s=1)` underpants with the emblem (hanging or held), origin at the waistband middle
- `magnetron(c, s=1, t=0, on=1, expr='happy', talk=0, arms=None)` radar tube fellow on a stand, base at 0, about 1.45*s high; on: waves come out to the left
- `chocbar(k, u, v, s=1, m=0, t=0)` chocolate bar in a torn wrapper; m 0..1 melted
- `popc(c, s=0.1, seed=0, a=0)` one popped corn
- `mwave(c, s=1, t=0, big=0, on=0, item=None, expr=None, talk=0, ding=0)` microwave oven, base at 0. big=0: kitchen box 1.3*s wide; big=1: the first one, fridge sized, 1.75*s high. item(c): thing on the plate, origin at the plate
- `kettle(c, s=1, t=0, shake=0, egg_=1, lid=0)` kettle with a hole in its side and an egg inside
- `eggblast(c, q, s=1, seed=0, cc=('#ffd23f', '#fff8e2', '#ffb52e'))` egg explosion, q 0..1
