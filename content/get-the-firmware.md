---
title: Get the files
section: Guide
order: 2
prev: before-you-begin
next: flash-the-loader
download: adabit56
---

# Get the files

You need one file from somewhere else, the stock 1.4 firmware. This page turns it
into a zip with everything that goes on the SD card. It runs in your browser and
nothing is uploaded.

This is also how you update or change what you picked. Copy the new `PLUGINS` files
over the old ones and your settings stay. A plugin you leave out this time is still on
the card, so delete its file if you don't want it anymore.

## 1. Download the stock firmware

[OLY_E_113_1400_0000_0000.BIN.lzma](http://xdel.ru/downloads/olympus-firmware/original/em10/OLY_E_113_1400_0000_0000.BIN.lzma)
(13 MB)

That mirror doesn't have https, so your browser might warn you or ask whether to
keep the file. Step 3 checks that it's the stock firmware and won't use anything
else. You don't have to unpack it.

## 2. Choose what goes in

[The loader](the-loader) is always in there. Tweaks change the firmware, so you have to
flash again to get different ones. Plugins are files on the card, so you can add or
remove them later without flashing.

<!-- tweaks -->

<!-- plugins -->

Color splash, Raw monochrome, Film looks and Flat color start switched on. You switch
the others on from the camera's Homebrew page. [The plugins page](plugins) says more
about each one.

## 3. Make the zip

<div id="patcher" data-build="{{build}}">
<p><input type="file" id="patch-file" aria-label="Stock firmware file"></p>
<p><button type="button" id="patch-make">Make the zip</button></p>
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

I can't host the finished firmware because most of it is Olympus's. If you'd
rather make it without this page, see [Build it yourself](build-from-source).
