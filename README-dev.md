# Working on the wiki

Needs Python 3 with `markdown` and `pyyaml`.

    python3 build.py

Then open `site/index.html`. `site/` is wiped and rebuilt every time, so don't edit it.

To add a page, make `content/<slug>.md`:

    ---
    title: Installing the loader
    section: Guide            # a section from nav.yml
    order: 3                  # position in that section
    prev: build-firmware      # optional, slug of the previous page
    next: verify-boot         # optional, slug of the next page
    ---

Link to other pages by slug: `[the loader](em10-loader)`. A link to a page that
doesn't exist turns red and the build prints a warning.

## The download page

`content/install` has the plugins and a folder per build with its tweaks. The folder comes
from em10-fw:

    python3 tools/tweaks.py split patched/OLY_E_113_1400_NAME.BIN .../content/install/NAME --plugins .../content/install

Then set `download: NAME` in `get-the-firmware.md` and delete the old folder. The names and
texts of the tweaks are in em10-fw's `tools/tweaks.toml`, and the plugins' come from their
`.EMP` files.

## The rest

Images go in `content/images/`, linked as `![alt](images/name.png)`.
Sidebar sections and outside links are in `nav.yml`.

Colors, corner sizes and font names are in `tokens.css`, the layout is in
`style.css`, and the fonts are in `fonts/`.

The logo is in `logo/`. `template.html` has its own copy so it can follow the theme.
