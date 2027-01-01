# Sticky Man: True Story Cartoon Shorts

![Six scenes from the sample film](images/banner.jpg)

A [Claude Code](https://claude.com/claude-code) skill that turns a voice-over or a story into a finished vertical cartoon Short (1080x1920). White-headed cartoon people act inside bright 3D worlds, with a moving camera, lip movement, captions, music and sound effects. Everything is drawn by code. No AI video generator is used.

This is the GPU version, tuned for Macs with Apple silicon.

## Sample film

**"Free Fish"** is a 2 minute 7 second fable made with this skill from one voice-over. A rich merchant gives a village free fish, and all he wants is their nets.

<p align="center"><img src="images/preview.gif" width="300" alt="Moving preview of the sample film"></p>

| The village goes hungry | The merchant arrives | The offer | "For free" |
|:---:|:---:|:---:|:---:|
| <img src="images/hungry.jpg" width="200" alt="Hungry villagers with empty bowls"> | <img src="images/merchant.jpg" width="200" alt="Merchant in a top hat in front of his ship"> | <img src="images/offer.jpg" width="200" alt="Fishermen holding nets around the merchant"> | <img src="images/free.jpg" width="200" alt="Merchant holding up two fish"> |
| **The angry sea** | **Fish at the door** | **Sold in the city** | **The price** |
| <img src="images/monster.jpg" width="200" alt="Small boat in front of a wave with an angry face"> | <img src="images/doorstep.jpg" width="200" alt="Happy family with two fish on their doorstep"> | <img src="images/city.jpg" width="200" alt="Merchant with money bags beside crates of fish"> | <img src="images/sign.jpg" width="200" alt="Wooden sign showing one fish equals one gold coin"> |
| **A hundred gold coins** | **Grandfather's net** | **By the fire** | **Somebody else's promise** |
| <img src="images/coins.jpg" width="200" alt="Gold coins raining on the merchant"> | <img src="images/grandfather.jpg" width="200" alt="Grandfather holding a net beside a boy at sunset"> | <img src="images/fireside.jpg" width="200" alt="Sad father thinking of free fish by the fireplace"> | <img src="images/puppet.jpg" width="200" alt="Merchant dangling fish over the villagers"> |

## What is inside

- 133 ready 3D sets: beaches, villages, palaces, cities, rooms, the open sea and more
- About 240 props and characters
- Built-in music and sound effects
- 5 researched true stories, ready to make
- Two complete example projects and a 12 second demo
- Hindi and English captions

Some of the 3D sets:

![Some of the ready 3D sets](true-story-cartoon-shorts-gpu/assets/sets_1.jpg)

## Install

You need a Mac with Apple silicon, [Claude Code](https://claude.com/claude-code), Python 3.13 and ffmpeg.

```bash
brew install python@3.13 ffmpeg
```

```bash
git clone https://github.com/heshant3/Stkcy-man-True-Story-Cartoon-Shorts.git
```

```bash
mkdir -p ~/.claude/skills && cp -R Stkcy-man-True-Story-Cartoon-Shorts/true-story-cartoon-shorts-gpu ~/.claude/skills/
```

```bash
python3.13 -m venv ~/.local/share/true-story-cartoon-shorts/venv
```

```bash
source ~/.local/share/true-story-cartoon-shorts/venv/bin/activate && bash ~/.claude/skills/true-story-cartoon-shorts-gpu/scripts/setup.sh
```

For Hindi captions, also run `brew install fribidi`.

## Use

Open Claude Code and type one of these:

- `true story gpu: make the demo` (12 seconds, a good first test)
- `new story`
- `make story 3`
- `make a film from this voice` and attach your recording

## Speed

Measured on a MacBook with an M5 chip and 16 GB of memory:

| Film | Time |
|---|---|
| 12 second demo, complete | about 55 seconds (201 seconds with the CPU version) |
| One 3D background picture | about 0.4 seconds (3.1 seconds with the CPU version) |
| 2:07 sample film, drawing the characters and making the MP4 | 4.4 minutes, after its 3D pictures were ready |

Run only one 3D render at a time. Planning and staging the scenes takes extra time.

## Before you upload

- Listen to the whole film first, especially names and numbers.
- Use only a voice that you own or may use.
- Call a fable a fable. The skill is made for true stories, so check the facts.

## Credits

This is a GPU version of the `true-story-cartoon-shorts` skill. The caption font is Baloo 2 (SIL Open Font License).
