# Najma (نجمة)

![Najma Specimen](documentation/Najma-specimen.jpg)

**Najma** is an original Arabic Ruqaa and Latin display typeface written with a digital reed pen, available in **Regular (400)** and **Bold (700)**.

## Features
- **Bilingual:** Arabic (`U+0600–U+06FF`) + Latin & Latin Extended-A
- **OpenType Shaping:** `GDEF`, `GSUB` (`calt`, `ccmp`, `fina`, `init`, `medi`, `rlig`), and `GPOS` (`curs`, `dist`, `kern`, `mark`, `mkmk`)
- **Formats Included:** Desktop TrueType (`.ttf`) and Web Open Font Format 2 (`.woff2`)

## Repository Structure
- `fonts/ttf/` — Installable TrueType fonts (`Najma-Regular.ttf`, `Najma-Bold.ttf`)
- `fonts/webfonts/` — Webfonts (`Najma-Regular.woff2`, `Najma-Bold.woff2`)
- `sources/` — Python build scripts (`pen.py`, `letters.py`, `latin.py`, `build.py`)
- `documentation/` — Specimen poster image
- `OFL.txt` — SIL Open Font License 1.1 (no Reserved Font Name)
- `METADATA.pb` — Google Fonts metadata file
- `DESCRIPTION.en_us.html` — Google Fonts specimen description

## Building From Source
```bash
cd sources
python3 build.py
```

## License
Copyright 2026 The Najma Project Authors (https://github.com/L0st-code/Najma).  
Licensed under the **SIL Open Font License, Version 1.1**. See `OFL.txt` for details.
