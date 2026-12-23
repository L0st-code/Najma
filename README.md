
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

On Windows, run `build.bat` from the project root. On macOS or Linux, run `bash build.sh`.

Both scripts build the Regular and Bold TTF and WOFF2 files and update `fonts/ttf/` and `fonts/webfonts/`.

## AI Assistance

Claude was used as an AI assistance tool during development. The design ideas and prompts were created by Atlanta.

## License

Copyright 2026 The Najma Project Authors.

Licensed under the **SIL Open Font License, Version 1.1**. See `OFL.txt` for details.
