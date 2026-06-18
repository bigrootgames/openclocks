# apply ligatures

# apply-ligatures-with-fonttools.py
# Requires: pip install fonttools
import sys
from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeatures

def main(input_font_path, fea_path, output_font_path=None):
    if output_font_path is None:
        output_font_path = input_font_path  # overwrite by default

    font = TTFont(input_font_path)
    addOpenTypeFeatures(font, fea_path)
    font.save(output_font_path)
    print("Saved:", output_font_path)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python apply-ligatures-with-fonttools.py input.otf ligatures.fea [output.otf]")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
