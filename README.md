# Open Clocks Font
Open Clocks is a font based on Open Sans Regular that can be used to render Tabletop Role Playing Game (TTRPG) Clocks as popularized in such games as Blades in the Dark (https://en.wikipedia.org/wiki/Blades_in_the_Dark).

![Three TTPRG goals](docs/clocks-usage-in-ttrpg-notes.png)


Open Clocks is a derivative work of Open Sans created under the SIL Open Font License (https://openfontlicense.org/how-to-modify-ofl-fonts/).

## Installation
The pre-built font can be found in the built-font/ folder.  Download it and follow your operating system's normal method of installing fonts.  This font's format is OpenType.

## Usage:
In a ligature-enabled text application, small TTRPG clocks can be created by typing the format "( filled / total )". For instance a 3 / 4 filled clock (3/4) . You must of course set the application to use this font in order to see the clocks.  See the test file and reference render under tests/ to check if you are getting the right rendering.

Clocks of 2 - 12 segments are supported.

 It is important for the usefulness of Open Clocks that it is based on Open Sans, a great base font you can use for almost anything, so that you can use Open Clocks for any document. This way you can intersperse your clocks into your regular text without changing fonts in order to produce the clock character.  Even plain-text applications where the entire document must be rendered in the same font, can use Open Clocks if that single font is configurable.

 Of course, changing colors or making the clocks larger than the surrounding text is only possible in a rich text editor.  The font is only available in regular weight, but the Clock glyphs seem to survive the "bolding effect" that most applications add to fonts that only have one weight.  Open Sans supports MANY weights for it's other glyphs.

## Developing:
You can extend Open Clocks (someone need a clock of of 37 segments?).  The Font Forge project is included in the src/ folder.

### New Characters
New glyphs can be added to the src/OpenSans-Regular-Clocks/OpenSans-RegularClocks.sfd.  Using fontforge, add encoding slots, then name them and add an svg to represent them. The name should be c$max_$filled where $max is the number of sides and $filled is the number filled.  If you create a new style of clock, maybe name the series x or m instead of c.

This file should be exported / encoded "Generate Fonts" as an open type font otf.  The directions below assume you have exported it to built-font/OpenClocks.otf

### Adding Ligatures
Then the ligature mapping can be added to the ligatures.fea file.  Follow the current entries in the file, for instance "sub parenleft one slash two parenright by c2_1;" means subsitute in the ligature glyph c2_1 when you see 1/2 in parentheses.

Then add the ligatures to the otf by running the python helper script to insert the ligature table defined in separate file ligatures.fea into the exported font. This insertion requires fonttools on debian.
(commandline here assumes you have exported the font above at  src/OpenSans-Regular-Clocks/OpenSans-RegularClocks.otf)

$python3 tools/apply-ligatures-with-fonttools.py built-font/OpenClocks.otf src/ligatures.fea built-font/OpenClocks.otf
This will add the ligatures in place into the font file exported above.

### Clearing old versions of the font
You can then install the font from built-font and start using it in ligature aware applications.  Be sure to remove any old versions of the font you already have installed and regenerate your font cache if you want to see your changes.
$ rm ~/.local/share/fonts/(youroldfontfile.otf)  && fc-cache -f -v

## Known issues
### General Disclaimer of Amateurism
The base font Open Sans was created by a team of font proffesionals. Exactly the opposite is true of OpenClocks, which was put together in a short period of time to support my own TTRPG campaigns.  As such, I know much polish could be added to the font.  Please to open an issue if you are knowledgeable about such things and would like to improve the font.

### Competing Compositing
In some editors, shorter compositions will trigger before the clock glyphs, for instance replacing 1/4 with ¼, thus breaking our longer substitution.  It's on the roadmap to disable this somehow, or override it by allowing both (1/4) and (¼) to also produce the clock.




