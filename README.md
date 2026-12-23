
# Najma (نجمة)

![Najma Specimen](documentation/Najma-specimen.jpg)

**Najma** is an original Arabic Ruqaa and Latin display typeface written with a digital reed pen. Designed for headlines, posters, editorial titles, and creative branding, it pairs expressive calligraphic Arabic shaping with a matching italic-leaning Latin companion.

Available in two styles:
- Regular (400)
- Bold (700)

## Features

- **Scripts:** Arabic and Latin.
- **Arabic OpenType shaping:** `init`, `medi`, `fina`, `rlig`, `calt`, `ccmp`.
- **Positioning:** `curs`, `dist`, `kern`, `mark`, `mkmk`.
- **Formats:** TrueType (`.ttf`) and Web Open Font Format 2 (`.woff2`).

## Repository Structure

- `fonts/ttf/` — Installable TrueType fonts.
- `fonts/webfonts/` — Webfont files.
- `sources/` — Python source files and build scripts.
- `documentation/` — Specimen and project documentation.
- `OFL.txt` — SIL Open Font License 1.1.
- `METADATA.pb` — Google Fonts family metadata.
- `DESCRIPTION.en_us.html` — Font description.
- `FONTLOG.txt` — Font development log.

## Building From Source

Run these commands from the project root directory using Python 3.13:

```cmd
py -3.13 sources\build.py Regular
py -3.13 sources\build.py Bold
```

The generated TTF and WOFF2 files are saved in the `out/` directory.

## License

Copyright 2026 The Najma Project Authors.

Licensed under the **SIL Open Font License, Version 1.1**. See `OFL.txt` for details.
