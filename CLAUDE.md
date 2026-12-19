# Project: serial-scanner

Static single-page tool (index.html + zxing.min.js), no build step, served by GitHub Pages.

## Rules
- Keep it plain HTML/CSS/JS in index.html. No frameworks, no bundler.
- Comment the code thoroughly and explain non-obvious choices (the owner wants well-documented code).
- Explain changes in small steps and check understanding before continuing.
- Never commit scanned data or secrets. The page stores data only in the user's browser.
- iPhone Safari is the target: no navigator.vibrate, no BarcodeDetector, camera needs HTTPS.

## Key facts
- HP serials: 10 chars, prefix whitelist in HP_REGEX. The shipping label has other 10-char codes
  (e.g. PACK ID CIC0927460) that must NOT match, hence the whitelist.
- Laptop, Monitor and POS all default to HP_REGEX (prefixes from the real inventory list); Other stays loose.
- "Auto category" switch (ON by default): accepts by HP_REGEX and picks the category from
  PREFIX_CATEGORY (3-char prefix; 1H3 = monitor, 1H8 = laptop); unknown prefix -> selected chip.
- Tested on a real photo of two HP EliteBook 820 G2 boxes: both serials read, 7 other barcodes ignored.
- Live-camera scanning has NOT yet been tested on a real iPhone.

## Workflow
Edit -> commit -> `git push` -> GitHub Pages republishes in about a minute -> reload on the phone.
