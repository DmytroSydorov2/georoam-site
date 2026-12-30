# GeoRoam — website

Static site for the GeoRoam iPhone app, served by GitHub Pages: home, support, privacy policy, terms.

- No external requests: fonts (Inter, Space Grotesk — SIL Open Font License, see `assets/fonts/OFL-*.txt`) are
  served from this repository; no analytics, no cookies, no scripts.
- `privacy/` and `support/` are generated from the app's own texts:

      python3 -I build.py --app-repo <path to the app repository>

  Without `--app-repo` the last imported copies in `content/` are used.
