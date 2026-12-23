"""Export the built Najma TTFs as editable UFO interchange files."""
from pathlib import Path
from defcon import Font
from fontTools.pens.pointPen import SegmentToPointPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]

for style in ("Regular", "Bold"):
    source = ROOT / "fonts" / "ttf" / f"Najma-{style}.ttf"
    target = ROOT / "sources" / f"Najma-{style}.ufo"
    tt = TTFont(source)
    ufo = Font()
    ufo.info.unitsPerEm = tt["head"].unitsPerEm
    ufo.info.familyName = tt["name"].getDebugName(1)
    ufo.info.styleName = tt["name"].getDebugName(2)
    ufo.info.fullName = tt["name"].getDebugName(4)
    ufo.info.postscriptFontName = tt["name"].getDebugName(6)
    ufo.info.copyright = tt["name"].getDebugName(0)
    ufo.info.openTypeOS2WeightClass = tt["OS/2"].usWeightClass
    ufo.info.ascender = tt["hhea"].ascent
    ufo.info.descender = tt["hhea"].descent
    cmap = tt.getBestCmap()
    reverse_cmap = {}
    for codepoint, glyph_name in cmap.items():
        reverse_cmap.setdefault(glyph_name, []).append(codepoint)
    glyph_set = tt.getGlyphSet()
    metrics = tt["hmtx"].metrics
    for glyph_name in tt.getGlyphOrder():
        glyph = ufo.newGlyph(glyph_name)
        glyph.width = metrics[glyph_name][0]
        glyph.unicodes = reverse_cmap.get(glyph_name, [])
        glyph_set[glyph_name].draw(SegmentToPointPen(glyph.getPointPen()))
    ufo.save(target)
    feature_source = ROOT / "sources" / f"Najma-{style}.fea"
    if feature_source.exists():
        (target / "features.fea").write_text(feature_source.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"Wrote {target.relative_to(ROOT)}: {len(ufo)} glyphs")
