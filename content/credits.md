---
title: Credits
section: Community
order: 3
---

# Credits

This project is built on a lot of other people's work and wouldn't exist without
it.

## The people who started it

- **ABel**, who started the *Modified firmware, looking for users* thread on
  mu-43 back in 2018 and did the first Olympus firmware hacks. This whole project
  grew out of that thread and the tools linked from its first post. The focus
  stacking everyone wants is ABel's original idea.
- **The mu-43 community** on that thread, who have mapped far more than any one
  person could. This project leans on or checks itself against recent work by
  **ibd** (fishcu on GitHub) and the `oly_fw_analysis` knowledge base (the Pen-F
  and the cross-model comparisons), **kred** on the OM-3, and **enduity**, who
  discovered that the stock firmware sets a debug flag from a CSV on the card.
  [The no-flash route](no-flash-wifi-shell) here is built on that.
  **PhotoDmiK** and others filled in pieces along the way.
- **personal-view.com**, the other old home of this kind of work, credited in the
  original tool collection.

The thread is [here](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/),
and it's still where the people are. If you do something with this, post it
there.

## Tools and components

- **`oly_fw_manip`** / `oly_fw_tools`, the unpacker and packer for Olympus
  firmware images, which came out of the thread. Nothing here would be possible
  at the file level without it.
- **ctr-osk-rt**, the on-screen keyboard the loader uses for text entry. It's a
  separate project of ada's, GPL-3.0.
- **Space Mono** and **Fira Code** (SIL Open Font License) and **Material
  Symbols** (Apache-2.0), the fonts and icons in the loader's UI.
- The church in the sample pictures is Saint Joseph Church in Macon, Georgia, a CC0
  photo from Wikimedia Commons.
- The **MN10300 / am33** GNU toolchain, and **Ghidra**, which did most of the
  work on the disassembly.

## And Olympus

For building a camera with a small operating system, and leaving three debug
shells and most of its function names in the shipping firmware. That made it a
lot easier to take apart.

---

Everything original here is by **ada** (`cmdada`), GPL-3.0. The firmware it
studies is Olympus's own, and nothing in this project is endorsed by or
affiliated with OM Digital Solutions.
