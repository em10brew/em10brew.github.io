---
title: What now?
section: Guide
order: 6
prev: install-plugins
---

# What now?

The loader is installed and your plugins are running. These are the pages to read
next.

## Use what's there

- **[The plugins](plugins)**: the full set, what each does, and which ones don't
  work yet.
- **[Write a plugin](write-a-plugin)**: if you can write a little C, a plugin is a
  page of it. The whole SDK is one header.
- **[The loader](the-loader)**: what happens when the camera turns on.

## Understand it

- **[The emulator](the-emulator)**: boot the camera's firmware on your PC and
  watch the menus draw. It's where you test a change without touching the camera.
- **[The research](the-research)**: the boot chain, the operating system, the
  image pipeline and the menus.

## Help

This is a small project around an abandoned camera, so it depends on a few people
picking it up. These are unfinished, and written down so you can work on them:

- **Focus stacking** doesn't work on the camera yet. A new version moves the simulated
  lens in the emulator and still has to be tried on a camera.
- **Wi-Fi upload** finishes in the emulator but never has on a camera.
- **Keystone, Film negatives and Raw exposure** are new and have only run in the
  emulator. Try one and say how it went.
- **The no-flash entry** has never been confirmed on an E-M10. If you have one,
  it's a ten-minute test and it would help a lot.
- **More plugins.** You can reach the hardware color key, the raw path and the
  lens from the SDK.

See **[how to help](contributing)**. Even "I tried X and here's what happened" is
worth posting. The [mu-43 thread](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/)
is where the people are.
