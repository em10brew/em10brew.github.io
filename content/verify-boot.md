---
title: Check it worked
section: Guide
order: 4
prev: flash-the-loader
next: install-plugins
---

# Check it worked

Power on normally (no OK held). The camera should come up exactly as it always
did, with the same shooting screen and the same menus. The loader doesn't show
anything until you open its page.

## Find the Homebrew page

The loader takes over the **Firmware** screen in Setup:

> **MENU → Setup (the wrench tab) → Firmware**

Where that used to show version numbers, you now get the **Homebrew page**. It's
a column of cards, one per plugin found on the card, with the loader's build name
in the corner. On a fresh install with no plugins on the card yet, it'll be
mostly empty, which is correct. There's a Firmware card there too if you want the
old version screen.

If you see that page, the loader is in and running.

## Moving around the page

- **Up / Down**: move between cards.
- **OK**: open a plugin's settings.
- **Left / Right**: change a setting's value.
- **MENU**: back out to the list, and again to leave.

Nothing here writes to the camera. You can poke at it freely.

## If the Firmware screen looks normal

If Setup → Firmware still shows version numbers, the loader didn't take. The
camera is fine, but the flash didn't do what it should. Double-check you flashed
the `_homebrew.BIN` you built and that `cardfw.py verify` passed on it with every
block at `0x40300000` or higher, and flash it again. If it keeps happening, post
what you did on the
[forum thread](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/)
or open a Discussion. That's a useful bug report.

Next is [putting some plugins on it](install-plugins).
