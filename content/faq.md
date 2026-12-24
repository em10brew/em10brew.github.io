---
title: FAQ
section: Community
order: 2
---

# FAQ

## Will this brick my camera?

It can. Flashing firmware always can. A bad main firmware is recoverable on this
camera, by holding OK at power-on with a good image on the card. Overwriting the
boot region is not recoverable, and it bricks the camera for good. The tools
don't stop you from making that write, so only flash an image you built yourself
or a clean stock one, and check where its blocks land first.
[The guide](before-you-begin) covers how. Keep a clean stock firmware, and read
[recovery](recovery) before you flash.

## Which cameras does it work on?

The **E-M10 Mark I only** (the original 2014 model), on firmware **1.4**. It
doesn't work on the Mark II, III or IV. They're the same family and the same
ideas would port, but every address here is specific to the Mark I's 1.4 image.

## Is this legal?

You're modifying a camera you own, with tools that are freely licensed, for
yourself. Nobody hands you Olympus's firmware, you combine the loader with a copy
you fetch yourself. Other camera homebrew projects work the same way. Nothing
here is endorsed by OM Digital Solutions, and you do it at your own risk.

## Can I undo it? Go back to stock?

Yes. Flash a clean stock 1.4 image the same way you flashed the homebrew one
(hold OK), and the camera is back to normal. Keep your stock
`OLY_E_113_1400_0000_0000.BIN` for this.

## Do I need to solder anything / open the camera?

No. Everything here goes through the SD card and the camera's own firmware
updater. (There's a UART shell on the main board if you *want* to open it, but
nothing in the guide needs it.)

## What can the plugins do?

They change how pictures are developed and what the camera exposes. They can keep
one color and turn the rest gray in hardware, shoot raw monochrome, apply film
looks or a flat profile, and dump flash to the card. See
[the plugins](plugins). They work with what the image processor already does, so
they don't add new sensor abilities like higher resolutions or frame rates.

## Does the video recording-limit removal work?

Not usefully. The 29-minute cap can be lifted in the firmware, and the counter
does count past it, but on this camera the **4 GB file-size limit** arrives first
(around 24 minutes at FHD). This generation doesn't appear to split files, so you
don't get unlimited recording. The research has the details. For long takes, use
an external recorder.

## Why would anyone do this to a ten-year-old camera?

It's cheap, it's abandoned and it's a nice little camera, and there's a lot
switched off inside it that doesn't need to be. It's also fun to own something
completely.

## Where do I ask a question that isn't here?

The [mu-43 thread](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/),
or GitHub Discussions on the repos. "I tried this and it did something weird"
reports go there too.
