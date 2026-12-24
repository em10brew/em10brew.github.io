---
title: The no-flash way in
section: Reference
order: 4
---

# The no-flash way in

There's a second way into the camera that doesn't involve flashing anything. A
text file on the SD card switches on a debug shell the firmware already carries.
It can do less than the loader, and it hasn't been confirmed on an E-M10 yet, but
it's easy to test if you have the camera.

It lives in **[em10-exploit](https://github.com/em10brew/em10-exploit)**.

## How it works

The stock firmware reads a debug parameter at boot (tag `0xF971`). If it's
non-zero, part of the start-up brings up a **Wi-Fi shell on TCP port 23**. That's
the camera's own RTOS command shell, with 59 commands, including ones that touch
flash and files. The firmware will also set that parameter for you from a CSV on
the card, because it scans a `PARAMDT` folder for a `CP??????.CSV` file and
imports it:

```
SD card root/
  PARAMDT/
    CP000001.CSV      contents:  Wifi shell,0xF971,1,1
```

There's no patch and no flash, the stock firmware sets its own debug flag from
that file. Download
**[card-noflash.zip](https://github.com/em10brew/em10-fw/releases/download/r1/card-noflash.zip)**
and unzip it to the root of the card, or copy the one-line `CP000001.CSV` out of
[em10-exploit](https://github.com/em10brew/em10-exploit) yourself.

## Status

This is **confirmed on a stock E-M5 III**, a sibling camera, where it brought up
an open Wi-Fi network and the shell. The E-M10 (Mark I) has the same CSV importer
and the same `0xF971` gate at the same points in its own firmware. They've been
found and matched, but **nobody has run it on an E-M10 yet**. A static read of
the E-M10's shell-start also suggests it joins a *stored* infrastructure network
rather than opening its own, so you might need Wi-Fi already configured on the
camera for it to connect to.

If you have an E-M10 Mark I, trying this and reporting what happens is the most
useful ten minutes you can spend on the project right now. I'd like to know
whether the shell comes up, and whether it opens a network or expects a stored
one. Post it on the
[forum](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/).

## A warning

The debug shell is unauthenticated, and where this opens a Wi-Fi network, that
network is **open**. Anyone in range can reach a shell that can touch flash, so do
it at home, not in a café. The `flash` and `file` commands can do permanent
damage, and holding OK at power-on won't fix an overwritten
[boot region](recovery). Stick to the harmless commands first.
