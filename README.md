# Serial Scanner

Quick-capture web page for scanning serial-number barcodes with a phone camera
when a hardware shipment arrives. Capture first, clean up later in the spreadsheet.

- Live camera scan (needs HTTPS, opened directly in Safari) and Photo mode (works anywhere).
- Keeps only barcodes matching a regular expression per category (laptop, monitor, POS, other).
- Duplicate warning, manual entry, "Copy for Excel" (tab-separated) and CSV download.
- The scanned list stays in the browser (localStorage). Nothing is sent anywhere.

Open: https://lucamauri.github.io/serial-scanner/   (after GitHub Pages is enabled)

Third-party: `zxing.min.js` is @zxing/library 0.21.3 (Apache-2.0).
