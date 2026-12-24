---
title: Get the files
section: Guide
order: 2
prev: before-you-begin
next: flash-the-loader
---

# Get the files

You need one file from somewhere else, the stock 1.4 firmware. This page turns it
into a zip with everything that goes on the SD card. It runs in your browser and
nothing is uploaded.

If you already have an older version, this is also how you update. Copy the new
`PLUGINS` files over the old ones and your settings stay.

## 1. Download the stock firmware

[OLY_E_113_1400_0000_0000.BIN.lzma](http://xdel.ru/downloads/olympus-firmware/original/em10/OLY_E_113_1400_0000_0000.BIN.lzma)
(13 MB)

That mirror doesn't have https, so your browser might warn you or ask whether to
keep the file. Step 2 checks that it's the stock firmware and won't use anything
else. You don't have to unpack it.

## 2. Give it to this page

<div id="patcher">
<p><input type="file" id="patch-file" aria-label="Stock firmware file"></p>
<p id="patch-status" role="status">Choose the file you downloaded. It takes a few seconds.</p>
<div id="patch-done" hidden>
<p><a id="patch-card" download="em10brew-sd-card.zip">Download em10brew-sd-card.zip</a></p>
<p><a id="patch-recovery" download="em10-stock-recovery.zip">Download em10-stock-recovery.zip</a></p>
</div>
<noscript><p>This needs JavaScript. You can also build it yourself.</p></noscript>
</div>
<script src="install/patcher.js"></script>

Save both. **em10brew-sd-card.zip** has the firmware and the plugins.
**em10-stock-recovery.zip** puts the camera back to stock, so keep it somewhere
safe.

## What's in it

![The Homebrew page on an E-M10](images/homebrew-page.jpg)

It's `adabit55`. On top of the [loader](the-loader) it has:

- recolored menus with a different font and flat icons
- Splash, Raw Mono and Flat in the Picture Mode list
- C-AF and All-target AF with adapted Four Thirds lenses
- new pages for the camera's own Wi-Fi card browser
- no 29 minute limit on the movie counter. Clips still stop at 4 GB, and other
  E-M10 owners have had long clips end in a card error, so keep them under 29
  minutes

I can't host the finished firmware because most of it is Olympus's. If you'd
rather make it without this page, see [Build it yourself](build-from-source).
