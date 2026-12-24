---
title: Build the firmware
section: Guide
order: 2
prev: before-you-begin
next: flash-the-loader
---

# Build the firmware

There's no ready-made homebrew firmware to download. Nobody can legally hand you
one, because it's Olympus's copyrighted image with a loader stitched into it.
Instead you combine the loader (which *is* freely given) with a clean copy of
the 1.4 firmware on your own machine. It takes a few minutes.

## What you need on the machine

- Linux (a VM or WSL is fine), with **git**, **python3**, **wine** and the usual
  build basics (gcc, make, curl, xz).
- No camera C toolchain. The loader and plugins are pre-built in the release, so
  you're only *packing* firmware here, not compiling for the camera.

## 1. Get the tools and a clean firmware

```
git clone https://github.com/em10brew/em10-fw
cd em10-fw
./setup.sh
```

`setup.sh` fetches a clean E-M10 1.4 image, checks its hash, builds the
Olympus packer (`oly_fw_manip`, run under Wine) and unpacks the firmware into
`unpacked/`. It also builds a disassembler you won't need for flashing. If it
can't reach the firmware mirror or gnu.org from your network, grab a clean 1.4
`OLY_E_113_1400_0000_0000.BIN` yourself, drop it in `orig/`, and run it again.

## 2. Drop in the loader and plugins

Download the latest **[release](https://github.com/em10brew/em10-fw/releases)**.
It has the loader blobs and the built plugins. Put the loader where the patcher
looks for it, and keep the plugins for later:

```
mkdir -p plugins/build
cp /path/to/release/loader.text plugins/build/
cp /path/to/release/loader.data plugins/build/
cp /path/to/release/loader.hbui plugins/build/
cp /path/to/release/loader.sym  plugins/build/
```

(If you'd rather build the loader yourself, that's
[em10-loader](https://github.com/em10brew/em10-loader), and you'll need the MN103
GCC for it.)

## 3. Stitch the loader into the firmware

```
python3 tools/patch.py load-padding homebrew-menu plugins
cd patched
cp ../build/oly_fw_manip.exe ../build/oly_models_*.xml .
wine oly_fw_manip.exe --pack --in OLY_E_113_1400.xml --out OLY_E_113_1400_homebrew.BIN
```

`patch.py` extends the firmware's own load table so there's room for the loader,
rewrites the Firmware menu entry into the Homebrew page, and drops the loader in.
Then the Olympus packer rebuilds a complete firmware image around it. You should
see each patch print the bytes it changed, and the pack list the three blocks.

Check it before you flash it:

```
python3 ../tools/cardfw.py verify OLY_E_113_1400_homebrew.BIN
```

It walks the packed image with the exact checks the camera's own updater runs.
The last line should read **all checks pass**, three blocks, model `0x1130`. If
it doesn't, stop and don't flash it.

Read the block addresses it prints too, because an image aimed at the boot region
can still pass, and flashing one bricks the camera for good. Every block should
be at `0x40300000` or higher. [Recovery](recovery) explains why.

## What you end up with

**This exact build hasn't been flashed to a camera yet.** It passes the updater's
checks and boots in [the emulator](the-emulator), where the default plugins load.
The camera this was developed on runs a build with more patches in it.

`patched/OLY_E_113_1400_homebrew.BIN` is a complete 1.4 firmware, identical to
stock except that it has the loader in it and the Firmware screen is now the
Homebrew page. This build keeps the camera's normal look. (If you want the full
adabit reskin, with recolored menus, a different font and flat icons, that's what
`tools/build.sh` does instead. It needs a couple more things installed, and it's
covered in [the loader page](the-loader).)

Next is [flashing it](flash-the-loader).
