---
title: Write a plugin
section: Reference
order: 3
---

# Write a plugin

A plugin is one folder in [em10-plugins](https://github.com/em10brew/em10-plugins)
with some C, a `plugin.toml` and a logo. Building it gives you one `.EMP` file,
and that goes in `PLUGINS` on the card.

## Start one

You need Linux, `make`, `python3` with Pillow, and the compiler:

```
git clone https://github.com/em10brew/em10-plugins
curl -LO https://github.com/em10brew/em10-toolchain/releases/download/v1/mn10300-elf-linux-x86_64.tar.xz
tar xf mn10300-elf-linux-x86_64.tar.xz
export PATH=$PWD/mn10300-elf/bin:$PATH
cd em10-plugins
make new NAME=foo
make
```

`foo/` is now a working plugin that brightens or darkens each picture, and
`build/FOO.EMP` is ready for the card. Change `foo/foo.c` from there.

The name can be up to eight characters: a-z, 0-9 and `_`. The camera can't open
files with longer names.

## plugin.toml

```
id = "FOO"
name = "New plugin"
version = "0.1"
author = "you"
description = "What it does, in a sentence or two."
firmware = ["E-M10 1.4"]
api = 8
logo = "logo.png"
```

| Key | What it is |
|---|---|
| `id` | Up to 8 of A-Z, 0-9 and `_`. Settings are saved under it, so don't change it later. |
| `name` | The name on the Homebrew page, up to 16 characters. |
| `version` | Up to 11 characters. |
| `author` | Up to 23 characters. |
| `description` | Up to 159 characters. The page has room for about 100. |
| `firmware` | Which firmware it runs on, up to four. `E-M10 1.4` is the only one there's a loader for today. |
| `api` | The oldest version of the plugin API it needs. |
| `logo` | A square PNG. SVG works too if you have `resvg`. |
| `uses` | Optional. Camera parts only one plugin can use at a time: `color-key`, `chroma-curves`, `focus`. The page warns when two active plugins share one. |
| `enabled` | Optional. With `false`, the plugin stays off until someone switches it on. |

Everything is plain ASCII.

The logo is shown at 46 and 60 pixels in up to 15 colors, and the page rounds its
corners, so fill the whole square. The camera swaps each color for the nearest
one its menus have. Simple shapes work best.

To see what a built plugin says about itself:

```
python3 sdk/emp.py --info build/FOO.EMP
```

## The code

`sdk/em10.h` is the whole API, and its comments say which core and task each call
runs on. `em_main` runs once when the camera starts. It fills in the callbacks the
plugin wants and returns 0:

| Callback | When |
|---|---|
| `on_raw` | Once per picture, with the raw frame |
| `on_ycc` | Once per picture, with the developed picture before the JPEG is made |
| `on_hw` | Each time the camera sets up its color hardware, for live view and pictures |
| `on_shot` | After each picture |
| `on_setting` | When a setting changes, and once at start with the saved values |
| `on_ok` | OK pressed on a setting |

Every plugin's `on_raw` runs before any plugin's `on_ycc`, whatever the files are
called.

A setting is a list of names, or a number with a lowest value, a highest value and
a step. The loader draws them, saves them and restores them.

## What the loader checks

A plugin gets a card on the page even when it doesn't load, with the reason:

- the file is damaged. Every `.EMP` has a checksum.
- it's for other firmware, or needs a newer loader
- there isn't enough plugin memory left. All plugins share 640 KB.
- it stopped in its own start-up, meaning `em_main` didn't return 0

If the camera hangs or restarts while a plugin is starting, the loader leaves that
one off the next time. You can switch it on again from its card.

Test in [the emulator](the-emulator) first. Clone em10-loader and
em10-plugins inside an em10-fw checkout and run `python3 tools/ci.py all`. It
loads every plugin in the emulator, yours included, and tells you if one doesn't
start. A new plugin also shows up in the list on the Homebrew page, so the picture
checks will say the page changed.

## The .EMP file

All numbers are little-endian.

| Offset | Size | What |
|---|---|---|
| 0 | 4 | `EMP1` |
| 4 | 4 | oldest API it needs |
| 8 | 4 | size of the text segment |
| 12 | 4 | size of the data segment |
| 16 | 4 | size of the zeroed memory after it |
| 20 | 4 | number of relocations |
| 24 | 4 | entry point, as an offset in text |
| 28 | 4 | 3552, the size of the info block, or 0 if there isn't one |
| 32 | | text, starting with the info block |
| | | data |
| | | relocations, 4 bytes each |

The info block is `struct em_info` in `em10.h`: the checksum, the strings from
`plugin.toml` and the logo at both sizes. It ends exactly seven sectors into the
file, so the loader can read it without loading the rest.

Plugins built before API 8 have no info block. They still load, under their file
name or the name they give themselves. New ones also load on the older loader if
they don't need API 8, but it ignores the info block and reads `LOAD.TXT`.
