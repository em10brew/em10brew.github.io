---
title: How to help
section: Community
order: 1
---

# How to help

This is a small project around a cheap, abandoned camera. There's no company to
ask permission from and no roadmap to follow, but it only gets further if a few
people join in. You don't need to be a firmware engineer. Some of these take five
minutes and some take a weekend.

## The most useful thing

**Own an E-M10 Mark I and try something.** Nearly everything here was done on one
camera by one person, so "it works" often means "it worked once, on mine."
Knowing that something works on a second camera, or breaks on it, helps a lot.

- **Install the loader** and say whether it went fine.
- **Try [the no-flash Wi-Fi shell](no-flash-wifi-shell).** It's never been confirmed
  on an E-M10, and it's a ten-minute test.
- **Try the three new plugins.** They've only run in the emulator:
    - [Keystone](plugins#keystone): shoot a building at Vertical 10% and look for seams
      or repeated bands.
    - [Film negatives](plugins#film-negatives): one color and one B&W negative, with white
      balance set on clear film.
    - [Raw exposure](plugins#raw-exposure): overexpose a RAW+JPEG and check that the
      stripes are where the raw file is clipped.
- **Shoot with the other plugins** and post what the pictures look like.

`PLUGINS/PLUGINS.LOG` on the card says what loaded and how long each picture took, so
include it. Copy it before you turn the camera on again, because every start writes a new
one.

Report on the [mu-43 thread](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/)
or in [GitHub Discussions](https://github.com/em10brew/em10-fw/discussions). "I did X and
got Y" is a contribution.

## If you have another body

- **E-M10 Mark II.** Its firmware boots in [the emulator](the-emulator), and
  [the notes](https://github.com/em10brew/em10-fw/blob/main/notes/em10mk2.md) say where
  things moved. There's nothing to flash for it, because nobody knows yet how it
  recovers from a bad flash. There may be a way to find out without flashing anything.
  If you have one and want to help, open an
  [issue](https://github.com/em10brew/em10-fw/issues).
- **E-M10 III and IV.** They use a newer chip.
  [Their firmware has been compared with the Mark I's](https://github.com/em10brew/em10-fw/blob/main/notes/em10mk3-mk4.md),
  but nothing runs on them, and nobody knows how they recover either. Don't flash a
  modified image on one.
- **Pen-F, E-M5 II, E-M1.** Same generation as the Mark I, so the way things work
  carries over but the addresses don't.
  [`tools/fwmatch.py`](https://github.com/em10brew/em10-fw/blob/main/tools/fwmatch.py)
  finds most of them for you.

## Open problems

- **Focus stacking doesn't move the lens.** The plugin sent a focus command the camera
  itself never uses with Micro Four Thirds lenses, and may have sent it before the lens
  was ready. A new version uses the camera's own command. It moves the simulated lens in
  the emulator and hasn't been on a camera yet.
- **Wi-Fi upload** finishes in the emulator now, but it has never finished on a camera.
  The plugin isn't in the repo yet.
- **The emulator can't do everything.** Burst, bracketing, RAW files, flash and movies
  haven't been tried, live view is empty so autofocus has nothing to work with, and the
  colors aren't the camera's.
- **More plugins.** The hardware color key, the raw path and the lens are all
  reachable from the SDK, and there are plenty of looks and tools nobody has
  built yet.

## If you write code

- A plugin is small. [Write a plugin](write-a-plugin) gets you a working one to
  change, then open a pull request. If it does something new on the hardware, write up *how*
  so the next person doesn't start from zero.
- A tweak is a patch in em10-fw's `tools/patch.py` and an entry in `tools/tweaks.toml`.
  `tools/tweaks.py` turns a build into the pieces [the download page](get-the-firmware)
  puts together.
- Test in [the emulator](the-emulator) before you flash. It catches the mistakes
  that cost a flash cycle. `python3 tools/ci.py all` in em10-fw builds everything, loads
  every plugin and takes test pictures, and the same checks run on GitHub.
- The tools and all of the research are in
  [em10-fw](https://github.com/em10brew/em10-fw).

## If you write prose

This wiki is a repo too. You can fix a wrong step, add a page or clear something
up. There's a "source" link at the top of every page that takes you to its
markdown. Guides and good notes are worth as much as code.

## The one rule

Say what works and what doesn't. People decide whether to flash their camera
based on what's written here, so when something only half-works, the page has to
say so. Don't ship a "fixed it" that you've only run in the emulator, and don't
drop the caveats.
