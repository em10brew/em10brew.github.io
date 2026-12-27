---
title: Choose plugins
section: Guide
order: 5
prev: verify-boot
next: whats-next
---

# Choose plugins

The card you flashed from already has the plugins you picked on it. They're files in the
`PLUGINS` folder, so you can add or remove them without flashing again.

The loader finds every `.EMP` file in that folder by itself. These four start
switched on:

- Color splash
- Film looks
- Flat color
- Raw monochrome

To switch one on or off:

1. Open **MENU → Setup → Homebrew**, choose the plugin and press **OK**.
2. Go up to **Load at start** and press **Left** or **Right**.
3. Press **MENU** until you're out of the page, then turn the camera off and on.

[The plugins page](plugins) says what each one does. To add a plugin from somewhere
else, copy its `.EMP` file into `PLUGINS`. Keep the name to eight letters or fewer,
because the camera can't open longer ones.

If you left one out and want it now, or you're setting up another card, make a new zip
on [the download page](get-the-firmware) and copy only the `PLUGINS` folder.

## Things to know

- **Pull the card with the camera off**, not while it's on. Pulling it live
  loses that session's plugin settings and log.
- If a plugin misbehaves, switch it off or delete its file, then restart. The
  loader itself stays put, since it's in the firmware.
- If the camera hangs while it's starting a plugin, take the battery out and turn
  it on again. The loader leaves that plugin off and says so on its card.
- Settings live on the card, so the same plugin remembers its state, even after
  it's been switched off.
- Plugins share 640 KB of memory, so all eleven don't fit at once. The card of one
  that didn't fit says so.
- If **Clash** shows under a plugin, another active one is using the same part of
  the image processor. Turn one of them off.
- `LOAD.TXT` isn't used anymore. If you have one from an older version, you can
  delete it.

Next is [what to do with it](whats-next).
