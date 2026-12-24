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

Images go in `content/images/`, linked as `![alt](images/name.png)`.
Sidebar sections and outside links are in `nav.yml`.
