# Chrome Web Store — Submission Guide & Paste-Ready Listing

Use this document while updating **SI privacy new tab** (previously published as *Privacy New Tab*) at  
https://chrome.google.com/webstore/devconsole

---

## A. One-time setup (before first publish)

1. Go to https://chrome.google.com/webstore/devconsole  
2. Sign in with the Google account that owns the extension.  
3. Pay the **one-time $5 USD developer registration fee** if you have not already.  
4. Accept the Developer Agreement.

---

## B. Prepare the ZIP to upload (update to the existing item)

This is an **update to the existing listing** — do **not** create a new item.

1. Generate the icon PNGs (they are not kept in git):

   ```bash
   pip install pillow
   python3 icons/generate_icons.py
   ```

2. From the project folder (the folder that contains `manifest.json` at its root), pack only the runtime files (no development or repo files):

   ```bash
   cd privacy-newtab
   zip ../si-privacy-newtab-1.0.2.zip \
     manifest.json newtab.html newtab.js styles.css PRIVACY.md LICENSE \
     icons/icon16.png icons/icon32.png icons/icon48.png icons/icon128.png
   ```

**Critical:** `manifest.json` must be at the **root** of the ZIP, not inside a subfolder.

---

## C. Update the existing item in the dashboard

1. Developer Dashboard → open the existing item → **Package** tab  
2. Upload the new ZIP.  
3. Bump check: the ZIP `manifest.json` version must be **higher** than the published version (this update is `1.0.2`).  

---

## D. Store listing — copy/paste fields

### Product name
```
SI privacy new tab
```

### Summary (short description — max 132 characters)
```
Clean private new tab: clock, search, top sites & quick links. No AI ads, no tracking, no telemetry.
```

### Detailed description
```
SI privacy new tab restores a simple, classic new-tab page — without AI suggestions, sponsored content, or tracking.

WHAT YOU GET
• Live clock and date
• Search box (DuckDuckGo by default — switch to Google, Bing, Brave, or Startpage)
• Most Visited sites from Chrome’s own list
• Custom quick links you add and remove yourself
• Soft themes: gradient, dark, light, or nature vibe
• 12- or 24-hour clock

PRIVACY FIRST
• No accounts
• No analytics or telemetry
• No ads and no AI features
• Settings and quick links stay in chrome.storage.local on your device only
• Opening a new tab does not contact any developer server
• Search queries go only to the engine you choose, when you press Enter

PERMISSIONS (minimal)
• storage — save your preferences and quick links locally
• topSites — show the same most-visited list Chrome already keeps
• favicon — show site icons from Chrome’s cache

Open source: https://github.com/imanbarati/privacy-newtab
Privacy policy: https://raw.githubusercontent.com/imanbarati/privacy-newtab/main/PRIVACY.md

If you want a new tab that stays out of your way, this is it.
```

### Category
```
Productivity
```

### Language
```
English
```

### Official URL
```
https://github.com/imanbarati/privacy-newtab
```

### Support URL
```
https://github.com/imanbarati/privacy-newtab/issues
```

---

## E. Graphic assets

| Asset | Size | Required? |
|-------|------|-----------|
| Store icon | 128 × 128 PNG | Yes — use icons/icon128.png |
| Screenshots | 1280 × 800 or 640 × 400 | Yes (min 1, max 5) |

Capture the real new-tab UI with the extension loaded.

---

## F. Privacy practices

**Single purpose**
```
Provides a private new-tab page with clock, search, most-visited sites, and user-defined quick links. No tracking or ads.
```

**Collects user data?** → No

**Privacy policy URL**
```
https://raw.githubusercontent.com/imanbarati/privacy-newtab/main/PRIVACY.md
```

**Permission justifications**

- storage — Stores preferences and quick links only on-device via chrome.storage.local.
- topSites — Displays Chrome’s most-visited list; not transmitted.
- favicon — Icons from Chrome’s cache only.

---

## G. Submit

Visibility: Public · Pricing: Free · Submit for review.  
Google reviews and releases the update — do not treat it as published until the review completes.
