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
Specifically:

- Install the loader and say whether it went fine.
- Try [the no-flash Wi-Fi shell](no-flash-wifi-shell). It's never been confirmed
  on an E-M10, and it's a ten-minute test.
- Shoot with the plugins and post what the pictures look like.

Report on the [mu-43 thread](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/)
or in GitHub Discussions. "I did X and got Y" is a contribution.

## Open problems

- **Focus stacking doesn't move the lens.** The plugin moves the
  simulated lens in the emulator. On the camera the lens stays put.
  Either the request is posted in the wrong place, or mode-4 lens pulses are
  refused outside some state. This is the one people most want.
- **Wi-Fi upload is half-built.** The camera associates with an access point now,
  but no upload has ever finished. The station-join research is all written down.
- **More plugins.** The hardware color key, the raw path and the lens are all
  reachable from the SDK, and there are plenty of looks and tools nobody has
  built yet.
- **Other bodies.** The *shapes* here transfer to the rest of the TruePic VII
  generation, but the addresses don't. The E-M10 II's firmware boots in
  [the emulator](the-emulator), and
  [the notes](https://github.com/em10brew/em10-fw/blob/main/notes/em10mk2.md) say
  where things moved. There's nothing to flash for it, because nobody knows yet
  how it recovers from a bad flash. If you have one and want to help find out, open
  an issue. The E-M10 III and IV use a
  newer chip. [Their firmware has been compared with the Mark I's](https://github.com/em10brew/em10-fw/blob/main/notes/em10mk3-mk4.md),
  but nothing runs on them, and nobody knows yet how they recover from a bad
  flash. Don't flash a modified image on one.

## If you write code

- A plugin is small. [Write a plugin](write-a-plugin) gets you a working one to
  change, then open a pull request. If it does something new on the hardware, write up *how*
  so the next person doesn't start from zero.
- Test in [the emulator](the-emulator) before you flash. It catches the mistakes
  that cost a flash cycle.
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
