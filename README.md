# The Daily Globe — 5 December 2026 (Late Edition)

One 1024×1024 image summing up Saturday 5 December 2026's world news:
42 stories (3 big + 11 small pictured panels + 28-item index), a 6-number
stat strip, per-region counts, a numbered world map with a location list,
a UTC timeline, and a date-check box fencing off earlier news.

**Title for submission:** "The Daily Globe — 42 stories, 5 Dec 2026"

## Coverage

LATE EDITION — coverage through ~22:40 UTC, 5 Dec 2026, plus a final
top-up sweep 23:34–23:50 UTC (06:34–06:50 WIB 6 Dec) that found no
genuine late development and changed nothing. The news day is complete.

## Run

```bash
python3 render.py        # rebuilds entry.png (needs Pillow)
python3 main.py          # copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png
```

## Test (seconds)

```bash
python3 render.py && python3 render.py   # determinism: both runs byte-identical
sha256sum entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && ls -l /tmp/out/entry.png
python3 -c "from PIL import Image; im=Image.open('entry.png'); print(im.size, im.format)"
```

Requires Python 3.13 + Pillow, stdlib otherwise, no network at run time.
