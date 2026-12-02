# Icons

- `icon.svg` — vector source of the **SI monogram** (dark slate rounded square with light-blue “SI” lettering).
- `icon16.png` · `icon32.png` · `icon48.png` · `icon128.png` — extension toolbar/store icons referenced by `manifest.json`.
- `favicon.png` — 1×1 fully transparent PNG used as the **blank** favicon of the new-tab page (declared in `newtab.html`).

## Regenerate the PNGs

Requires Pillow:

```bash
pip install pillow
python3 icons/generate_icons.py
```

The script is deterministic: it renders the `SI` monogram at 512 px and downscales to 16/32/48/128, and writes the blank 1×1 transparent `favicon.png`.
