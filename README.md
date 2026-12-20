# Bubble letters in SVG

Turn a name or short phrase into a printable outline for coloring, classroom labels or a banner. The alphabet uses 26 original centerline paths. No font installation, external libraries or network connection required.

![BLOOM in outlined letters](bloom.svg)

## Try it

Download the files and run these commands in the same folder with Python 3.9 or later.

```sh
python3 bubble.py "MIA" --out mia.svg
python3 bubble.py "ART CLUB" --gap 4 --out banner.svg
python3 -m unittest
```

Open the SVG in a browser and print in landscape orientation. Use a new output filename each time to keep earlier drawings. The script accepts English letters and spaces, converts lowercase to capitals and leaves the background transparent. The letters have white interiors for printing on white paper.

## Adapt the lettering

Each character starts on a 6 × 10 grid. A dark stroke 3 units wide gives the shape its rounded ends. A second white stroke 2.3 units wide covers the middle, leaving a 0.35-unit border on either side. Try changing 2.3 to 2 for a thicker outline. Keep the inner width smaller than the outer one.

The default gap is 2 grid units. For a stencil, print a test containing A, B, O and R first. Check the enclosed spaces before cutting, and add small bridges to hold the centers in place.

For a different alphabet to trace by hand, see [Bubble Letter Alphabet](https://www.bubbleletteralphabet.com/).
