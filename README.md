# Serial Scanner

Version 1.0.0

Quick-capture web page for scanning serial-number barcodes with a phone camera
when a hardware shipment arrives. Capture first, clean up later in the spreadsheet.

- Live camera scan (needs HTTPS, opened directly in Safari) and Photo mode (works anywhere).
- Keeps only barcodes matching a regular expression per category (laptop, monitor, POS, other).
- "Auto category" (on by default): files each HP serial under laptop / monitor / POS from its prefix.
- Home-screen icon for iPhone (Safari > Share > Add to Home Screen). Regenerate with `python3 tools/make_icon.py`.
- Duplicate warning, manual entry, "Copy for Excel" (tab-separated) and CSV download.
- The scanned list stays in the browser (localStorage). Nothing is sent anywhere.

Open: https://lucamauri.github.io/serial-scanner/   (after GitHub Pages is enabled)

## License

Copyright (C) 2026 Luca Mauri. Licensed under the GNU General Public License,
version 3 or (at your option) any later version (GPL-3.0-or-later). See [LICENSE](LICENSE).

Third-party: `zxing.min.js` is @zxing/library 0.21.3 (Apache-2.0).
