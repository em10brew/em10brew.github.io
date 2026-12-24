---
title: Choose plugins
section: Guide
order: 5
prev: verify-boot
next: whats-next
---

# Choose plugins

The card you flashed from already has the plugins on it. They're files in the
`PLUGINS` folder, so you can add or remove them without flashing again.

`PLUGINS/LOAD.TXT` is the list of what to load, one per line, up to six. All eight
plugins are in the folder, and these five load to start with:

```
HWCOL.EMP
RAWMONO.EMP
FILMSIM.EMP
FLAT.EMP
SYSDUMP.EMP
```

Add or remove a line, then turn the camera off and on. [The plugins page](plugins)
says what each one does.

If you're setting up another card, make a new zip on
[the download page](get-the-firmware) and copy only the `PLUGINS` folder.

## Things to know

- **Pull the card with the camera off**, not while it's on. Pulling it live
  loses that session's plugin settings and log.
- If a plugin misbehaves, take it out of `LOAD.TXT` (or off the card) and reboot.
  The loader itself stays put, since it's in the firmware.
- Settings live on the card, so the same plugin remembers its state.

Next is [what to do with it](whats-next).
