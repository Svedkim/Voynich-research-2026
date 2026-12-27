# Physical reference directions in the central drawings

I chose the landmark rules before learning of any proposed text alignments. I used only the four unrotated Yale photographs numbered 1006203–1006206. Writing is visible in the photographs. I did not transcribe it or assign functions to labels. This was one observer’s examination. The selection was frozen before comparison, followed by separate checks on the effect of alternative endpoints and local curvature.

![Selected physical landmarks](landmarks.jpg)

## What the marks measure

Coordinates in [landmarks.csv](landmarks.csv) are pixels in each full TIFF, with the origin at the upper left, x increasing rightward and y downward. Angles run clockwise from scan top. A line directed from left to right has bearing 90° when horizontal. I subtract 90° to get its upward normal. For a star I use the bearing from the fitted center of the innermost medallion border to the visual center of the star, without rotating it. A direction alone supplies no evidence of where a sequence begins.

| Drawing | Selected bearing and placement bound | Observation |
| --- | --- | --- |
| Taurus I, pale | Ground 27.7° ± 4.6°, feet 23.7° ± 3.8° | The green arc intersects the near forehoof and fades near the first hind hoof. |
| Taurus II, red | Ground 18.2° ± 6.0°, feet 18.2° ± 2.3° | The hooves sit slightly above the colored stroke. |
| Gemini | No bearing | The two figures lean differently and have no clear common baseline. |
| Leo | Feet 7.5° ± 1.9° | One forepaw is raised. Either rear paw gives a similar tilt. |
| Virgo | Star 316.9° ± 2.3° | A single star is held to the upper left. The garment has a curved hem. |
| Libra | Beam 356.4° ± 1.2° | The beam’s end midpoints are distinct. The hanger gives 356.7° and the pan rims give 354.4°. |
| Scorpio | Feet 10.1° ± 5.8°, star 2.0° ± 5.0° | The foot outlines are partly obscured. Taking the other rear foot gives 15.0°. The star occupies a wide sector. |

The green chord and beam are visible features. The foot line is an inferred connection between the lowest visible points of the forefeet and hindfeet. The star radius describes the position of an object. These rules measure different properties. In particular, the two Taurus measures share pictorial information and do not give independent replications.

The placement bounds are geometric sensitivity estimates. I specified plausible endpoint displacements in pixels from the width, fading and overlap of the marks. For endpoint disks of radii *a* and *b* separated by *L*, the largest change in direction is arcsin((*a* + *b*) / *L*). These are subjective tolerances, without a statistical confidence level. They exclude feature choice, curvature and page distortion. The extra decimals in the tables support recalculation.

## Do the green strokes define an overall upright direction?

![Raw and marked Taurus details](taurus.jpg)

A second method for measuring the same colored strokes gives similar end-to-end bearings. In each small crop around the stroke, I selected pixels with green channel greater than red, took one median y per occupied x column and fitted y against x. The two half fits split the occupied x range at its midpoint. This color criterion can miss pale paint and combine adjacent lines.

| Check, in degrees | Taurus I | Taurus II |
| --- | ---: | ---: |
| Ground chord, fixed | 27.7 | 18.2 |
| Full green trace by column | 28.1 | 18.4 |
| Left half / right half by column | 34.7 / 13.9 | 25.2 / 10.7 |
| Fine lower trace, visible span | 33.2 | 18.2 |
| Upper back between shoulder and rump | 1.5 | −0.8 |
| From chord midpoint toward fitted outer border center | 33.9 | 23.8 |

The fine line fades earlier in Taurus I. In Taurus II its distinct left portion gives 24.9°. Including the faint continuation under the hindfeet gives 18.0°. Both ground strokes bend and partly follow the medallion. Their normals differ by about 6° from a local circular tangent’s normal. Their endpoints differ in distance from the fitted center by 18.5 and 16.1 pixels, so neither is an exact concentric arc. The first circle is particularly faint. The nearly level backs supply a competing sense of upright even though their endpoints are less distinct. **The tilt of the complete ground stroke is measurable. The rotation of the whole emblem is ambiguous.**

## Reproduction

[measure.py](measure.py) accepts a directory containing the four TIFFs and an output directory. It uses Python, NumPy, Pillow and DejaVu fonts. The manually selected points are embedded in the script. [sensitivity.csv](sensitivity.csv) records supplementary checks separately from selected directions.

[ring_fits.csv](ring_fits.csv) gives circle fits to the two adjacent borders at the central medallion. I searched within 10 pixels of a visually estimated radius in each of 24 directions. Each peak uses median contrast over an 8° arc against its two radial flanks. I excluded boundary peaks and contrasts below three gray levels and fitted a circle by algebraic least squares. Other dark strokes can enter these windows. Replacing the inner center by the outer one changes the star bearing by 0.03° in Virgo and 0.86° in Scorpio. The Taurus center fits are supplementary checks only.
