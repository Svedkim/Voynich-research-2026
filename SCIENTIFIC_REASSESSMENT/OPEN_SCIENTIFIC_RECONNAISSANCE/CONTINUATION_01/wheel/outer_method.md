# Physical positions on the two outer rings

In Yale photograph 1006203, L and R are the two bull panels in scan order. The CSV gives full-resolution pixel coordinates from the upper left, with x increasing right and y down. Each panel starts at its uppermost face and runs clockwise. The first R face is just counterclockwise of vertical.

I marked the approximate middle of each visible face, excluding headwear and hair, and the center of the star at the end of that figure’s reach, excluding the rays. I checked each point on an enlarged crop before comparing the panels. Some faces are faint, especially R8–9, and the core of L9’s star is irregular. None has a competing star assignment. All 20 stars fall clockwise of their faces by 7.64°–11.55°. Faces and stars therefore give related measurements of the same placements.

Bearings increase clockwise from scan up. The calculation uses atan2(x − center_x, center_y − y), converted to degrees modulo 360. The centers are (1430.26, 1425.94) and (3231.35, 1397.39). Two decimals support recalculation. A 10-pixel displacement perpendicular to a radius of 800 pixels changes the bearing by about 0.72°. This illustration does not estimate actual marking error.

## Comparing positions

For each of ten cyclic shifts k, compare L index i with R index i + k, wrapping after 10. Unwrap the differences around 36° × k and fit a single rotation by the arithmetic mean. The table uses k = 0, which minimizes the root mean square residual for both kinds of point.

| Point | Mean R − L | Range | RMS residual |
|---|---:|---:|---:|
| Face | −13.28° | −26.31° to −5.35° | 6.17° |
| Star | −13.25° | −25.77° to −3.78° | 5.94° |

Positions 5 and 8 show the largest and smallest counterclockwise shifts for both kinds of point. Thus the mean shift describes the rings only approximately. Refitting separate circles to the four sets of points by least squares on radial distance leaves RMS residuals of 6.45° for faces and 6.28° for stars. No correction was made for distortion of the parchment or photograph.

## Reproduction

Run `python outer_geometry.py` alongside the CSV to verify bearings and compare shifts. Add `--refit` for the circle fits with SciPy. Add `--plate 1006203.tif proof.jpg` with the full scan and Pillow to draw blue circles at faces, magenta diamonds at stars and crosses at the supplied medallion centers.
