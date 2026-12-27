"""Measure the marked points. Optional flags draw a proof or fit new centers."""
from pathlib import Path
import argparse
import csv
import math
import statistics


def bearing(p, c):
    return math.degrees(math.atan2(p[0] - c[0], c[1] - p[1])) % 360


def wrap(angle):
    return (angle + 180) % 360 - 180


def load():
    centers, points = {}, {}
    with Path(__file__).with_name("outer_points.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            panel = row["panel"]
            point = lambda name: (float(row[name + "_x"]), float(row[name + "_y"]))
            center = point("center")
            assert centers.setdefault(panel, center) == center
            for kind in ("face", "star"):
                coords = points.setdefault((panel, kind), [])
                assert int(row["index_cw"]) == len(coords) + 1
                coords.append(point(kind))
                assert abs(wrap(float(row[kind + "_deg"]) - bearing(coords[-1], center))) < 0.0051
            a = bearing(point("face"), center)
            b = bearing(point("star"), center)
            assert abs(wrap(b - a - float(row["star_after_face_deg"]))) < 0.0051
    assert set(centers) == {"L", "R"}
    assert all(len(s) == 10 for s in points.values())
    return centers, points


def compare(centers, points, refit):
    angles = {}
    for key, coords in points.items():
        panel, kind = key
        c = centers[panel]
        if refit:
            from scipy.optimize import least_squares
            res = least_squares(lambda a: [math.dist(p, a[:2]) - a[2] for p in coords], (*c, 820))
            assert res.success
            c = res.x[:2]
            print(f"{panel} {kind} fitted center  {c[0]:.2f}  {c[1]:.2f}")
        angles[key] = [bearing(p, c) for p in coords]
    for panel in ("L", "R"):
        f, s = angles[panel, "face"], angles[panel, "star"]
        delta = [wrap(y - x) for x, y in zip(f, s)]
        print(f"{panel} star minus face   min {min(delta):.2f}   mean {statistics.mean(delta):.2f}   max {max(delta):.2f}")
    print("shift  marker    fitted_deg   rms_resid_deg   min_diff_deg   max_diff_deg")
    for k in range(10):
        for kind in ("face", "star"):
            left, right = angles["L", kind], angles["R", kind]
            # Unwrap signed differences around 36*k before estimating rotation.
            diffs = [36*k + wrap(right[(i + k) % 10] - a - 36*k) for i, a in enumerate(left)]
            offset = 360 * math.floor((statistics.mean(diffs) + 180) / 360)
            diffs = [v - offset for v in diffs]
            mean = statistics.mean(diffs)
            rms = statistics.pstdev(diffs)
            print(f"{k:5d}  {kind:6}   {mean:10.2f}   {rms:13.2f}   {min(diffs):12.2f}   {max(diffs):12.2f}")


def plate(centers, points, source, output):
    from PIL import Image, ImageDraw
    with Image.open(source) as src:
        if src.size != (8865, 3018):
            raise ValueError("Use Yale 1006203.tif at full resolution, 8865 by 3018.")
        x0, y0, x1, y1 = 420, 386, 4245, 2440
        im = src.crop((x0, y0, x1, y1)).convert("RGB")
    draw = ImageDraw.Draw(im)
    for panel, (a, b) in centers.items():
        x, y = round(a) - x0, round(b) - y0
        for color, line in [("white", 9), ("#19324b", 5)]:
            draw.line([(x - 24, y), (x + 24, y)], fill=color, width=line)
            draw.line([(x, y - 24), (x, y + 24)], fill=color, width=line)
    for (_, kind), coords in points.items():
        ink = "#005497" if kind == "face" else "#962259"
        for a, b in coords:
            x, y = int(a) - x0, int(b) - y0
            for color, width, half in [("white", 7, 5), (ink, 4, 3)]:
                if kind == "face":
                    r = 39 if width == 7 else 37
                    draw.ellipse((x - r, y - r, x + r, y + r), outline=color, width=width)
                else:
                    r = 46
                    draw.line([(x, y - r), (x + r, y), (x, y + r), (x - r, y), (x, y - r)],
                              fill=color, width=width, joint="curve")
                draw.ellipse((x-half, y-half, x+half, y+half), fill=color)
    if str(output).lower().endswith('.jpg'):
        im.thumbnail((1500,1200), Image.Resampling.LANCZOS)
        im.save(output,quality=94,subsampling=0)
    else:
        im.save(output)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--refit", action="store_true", help="Also fit separate circles by radial least squares (SciPy)")
    cli.add_argument("--plate", nargs=2, metavar=("TIFF", "PNG"), help="Draw a check plate on the supplied scan (Pillow)")
    args = cli.parse_args()
    centers, points = load()
    compare(centers, points, False)
    if args.refit:
        compare(centers, points, True)
    if args.plate:
        plate(centers, points, *args.plate)
