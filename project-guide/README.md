# Project guide

Read [`Project_Guide.pdf`](Project_Guide.pdf). `guide.html` is the same content as a web page: download the
repo and open it in a browser (keep `haq_fig1.png` beside it). The guide was prepared with AI assistance.
It still uses a made-up patient story; the current slides do not.

## Rebuild (Windows)

1. From this folder, run `python build.py`. It reads the results in `../code/results/benchmarks/` and writes `guide.html`.
2. Open `guide.html` in Edge and print it to `Project_Guide.pdf` (no headers or footers).
3. Check the links with `python checklinks.py Project_Guide.pdf`.
4. Optional: `render.ps1` turns the pages into images in `pages/` for a visual check.

The wording is written inside `build.py`. If the page count changes, update the glossary page numbers in `checklinks.py`.
