# Icons

- `icon.svg` — vector source of the **SI monogram** (dark slate rounded square with light-blue “SI” lettering).
- `icon16.png` · `icon32.png` · `icon48.png` · `icon128.png` — extension toolbar/store icons referenced by `manifest.json`.

The new-tab page favicon is intentionally **blank**: it is declared inline in `newtab.html` as a fully transparent 1×1 PNG data URI, so no favicon file or network request is involved.

## Regenerate the PNGs

PNGs are not kept in git; generate them before packing a release ZIP (requires Pillow):

```bash
pip install pillow
python3 icons/generate_icons.py
```

The script is deterministic: it renders the `SI` monogram at 512 px and downscales to 16/32/48/128.
