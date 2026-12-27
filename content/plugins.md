---
title: Plugins
section: Reference
order: 2
---

# Plugins

A plugin is a small C program the loader runs on the camera, off the SD card.
There are eleven. The `.EMP` files go in `PLUGINS` on the card. When the camera
turns on, the loader finds them and gives each one a card on the Homebrew page.
[Choose plugins](install-plugins) has the steps, and
[write a plugin](write-a-plugin) covers making your own.

| Plugin | On the page | What it does | Status |
|---|---|---|---|
| **hwcol** | Color splash | Partial color. Keeps one color and turns the rest gray, using the image processor's own color key. Instant, and it works in live view. | works |
| **partcol** | Partial color | Partial color on the CPU, through the e-Portrait develop route. Slower, with softer edges, hue instead of a box, B&W filters and a tone setting for the gray. | works |
| **hwkey** | Color key test | A thin shell over the color-key registers, with fifteen presets. For poking at the hardware, not for pictures. | works |
| **rawmono** | Raw monochrome | Monochrome straight off the raw sensor, one photosite per pixel, no demosaic. Split across all three cores, about 3.2s a frame. | works |
| **filmsim** | Film looks | Six film looks (Chrome, Gold, Bleach, Cross, Teal, Faded) and three strengths of grain. Runs on the CPU, so expect to wait. | works |
| **keystone** | Keystone | Straightens buildings shot from below. Crops the corners a little. [More](#keystone) | emulator only |
| **negative** | Film negatives | Turns a photographed film negative into a positive, color or B&W. [More](#film-negatives) | emulator only |
| **rawexpo** | Raw exposure | Draws the raw histogram on the JPEG, with stripes over clipped spots. For RAW+JPEG. [More](#raw-exposure) | emulator only |
| **sysdump** | System dump | Dumps the flash regions that aren't in Olympus's update file to the card. How the boot code got pulled. A dump has your camera's serials and stored Wi-Fi in it, so keep it to yourself. | works |
| **flat** | Flat color | A flat profile for grading. Pick Flat in the Picture Mode list and it takes the color down further in the image processor. Needs the Extra Picture Modes [tweak](get-the-firmware). | works |
| **focusbkt** | Focus bracket | Focus bracketing. Steps the lens between shots so a stack can be combined on a computer. | doesn't work yet \* |

\* The whole path runs in [the emulator](the-emulator) and the plugin loads on
the camera, but the lens doesn't move. A new version is being worked on,
[here's where it stands](contributing#open-problems).

*Emulator only* means it passes its tests in [the emulator](the-emulator) and hasn't
been tried on a camera. If you try one, [tell me how it went](contributing).

You choose which ones go on the card [in the guide](get-the-firmware). hwcol, rawmono,
filmsim and flat start switched on. The rest start switched off, and you can turn
them on from their cards.

![Color splash on the Homebrew page](images/emu-homebrew.png)

With the Extra Picture Modes [tweak](get-the-firmware), you can also pick a splash color
or Raw Mono straight from the Picture Mode list, without opening the Homebrew page:

![Splash Pink in the Picture Mode list on the camera](images/splash-mode.jpg)

## Keystone

![A church shot from below, before and after](images/plugin-keystone.jpg)

For buildings you had to tilt the camera up at. Turn **Load at start** on, restart the
camera, and set **Keystone** to On.

- **Vertical**: how much narrower the top is than the bottom, from -30% to 30%. Start at
  10% and go up if the walls still lean in. Use a minus value if you were pointing the
  camera down.
- **Horizontal**: the same for a wall that runs off to one side. Plus is the right side.

It stretches the narrow edge back out, so you lose the corners. Leave some room around
the building. Expect 7 to 10 seconds more per picture, or about 20 if you use both.

## Film negatives

![A color negative and what the plugin makes of it](images/plugin-negative.jpg)

Photograph a negative on a light table or a tablet screen and get the positive on the
camera. The one above is made from a normal photo, not scanned film.

1. Turn **Load at start** on and restart the camera.
2. Set white balance on a clear bit of the film, the orange part with no picture on it.
   Skip this and the whites can come out violet.
3. Use the Natural or Muted picture mode.
4. Fill the frame with the film. The holder or bare light in the middle throws it off.
5. Set **Film** to Color or B&W and take the picture.

**Contrast** and **Brightness** adjust the result. **Measure** is normally on Each, which
works out every picture by itself. Set it to Hold after one that looks right and the rest
of the roll will match it. It adds 4 to 6.5 seconds in color and about 1 in B&W.

## Raw exposure

![A normal exposure, and the same picture one stop over](images/plugin-rawexpo.jpg)

The camera's own histogram comes from the JPEG, which clips before the raw file does.
This one reads the raw data and draws the answer on the JPEG. Shoot RAW+JPEG with it, the
raw file isn't touched.

- **ROOM** is how many stops you could have added before the first color clips.
- **CLIP** is how much of the picture has clipped.
- The stripes are over the spots that clipped. **Mark clipped** turns them off.
- **Histogram** and **Corner** set how big the panel is and where it goes.

It adds 1 to 3.5 seconds. At LOW (ISO 100) the clipping point could be different, so
don't trust it there yet. Turn Keystone off while you use it, or the stripes end up in the
wrong place.

These three work on the finished picture, so they also add the 8 seconds or so that
filmsim and partcol do. The times are estimates from the emulator.

## The unfinished one

There's a Wi-Fi uploader that sends new pictures to an
[Immich](https://immich.app) server. It isn't in the repo because it isn't
finished: the camera connects to a network, but no upload has completed yet.

## Write your own

The source for all eleven is in
[em10-plugins](https://github.com/em10brew/em10-plugins), with a copy of the SDK.
[Write a plugin](write-a-plugin) goes from an empty folder to a file on the card.
If you make something, open a pull request.
