---
title: The no-flash way in
section: Reference
order: 5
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
found and matched, but **nobody has run it on an E-M10 yet**. In
[the emulator](the-emulator), stock E-M10 firmware reads the file and starts the
camera's own Wi-Fi network, the `E-M10-P-` one the phone app uses. You shouldn't
need any Wi-Fi set up on the camera first. That network has a password on the
E-M10, and it should be the one the camera shows on its Wi-Fi screen.

If you have an E-M10 Mark I, trying this and reporting what happens is the most
useful ten minutes you can spend on the project right now. I'd like to know
whether the network and the shell come up. Post it on the
[forum](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/).
