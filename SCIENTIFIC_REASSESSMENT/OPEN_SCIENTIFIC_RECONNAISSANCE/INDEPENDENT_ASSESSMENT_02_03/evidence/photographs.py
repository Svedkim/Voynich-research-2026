import sys, hashlib
from pathlib import Path
import numpy as np
from PIL import Image

def photo(n):
    f = next(Path(sys.argv[1]).glob('*' + str(n + 1006000) + '.tif'))
    print(f.name, hashlib.sha256(f.read_bytes()).hexdigest())
    return np.asarray(Image.open(f).convert('L'))
from PIL import Image
from glob import glob
import numpy as np
from scipy.ndimage import label
from scipy.spatial.distance import cdist

def near(A, w, t):
    pts = []
    for x, y, b, r in [w[:4], w[4:]]:
        d, n = label(A[y:r, x:b] < t, np.ones((3, 3)))
        k = np.bincount(d.ravel()) >= 7
        k[0] = False
        pts.append(np.argwhere(k[d])[:, ::-1] + [x, y])
    ds = cdist(*pts)
    if ds.size == 0:
        return (None, None, None)
    i, j = np.unravel_index(ds.argmin(), ds.shape)
    return (round(ds.min(), 1), tuple((int(x) for x in pts[0][i])), tuple((int(x) for x in pts[1][j])))
samples = {75: {'.35 dar dar': (1101, 2500, 1136, 2550, 1161, 2509, 1203, 2554), '.36 okar otar': (1198, 2560, 1230, 2617, 1245, 2580, 1290, 2614), '.36 otar dar': (1360, 2560, 1395, 2612, 1407, 2572, 1452, 2612), '.36 dar dar': (1483, 2567, 1518, 2616, 1518, 2573, 1560, 2616), '.36 dar dy': (1593, 2563, 1624, 2616, 1624, 2572, 1655, 2616)}, 84: {'.15 olar dy': (2225, 1008, 2258, 1050, 2258, 1008, 2298, 1050), '.22 otar dar': (2206, 1323, 2243, 1373, 2244, 1323, 2283, 1378)}}
for page in [75, 84]:
    A = photo(208 if page == 75 else 226)
    for k, w in samples[page].items():
        print(page, k, w, *[near(A, w, t) if t == 125 else near(A, w, t)[0] for t in (115, 125, 135)])
A = photo(227)
print('f84v.16 ol to sh', [near(A, (2057, 1350, 2093, 1396, 2093, 1360, 2138, 1387), t) for t in [115, 125, 135]])
A = photo(208)
windows = [(1028, 2503, 1137, 2548), (1157, 2505, 1277, 2554), (1405, 2567, 1518, 2616), (1518, 2573, 1624, 2616)]
for t in [115, 125, 135]:
    X = []
    for x, y, b, r in windows:
        d, n = label(A[y:r, x:b] < t, np.ones((3, 3)))
        k = np.bincount(d.ravel()) >= 7
        k[0] = False
        P = np.argwhere(k[d])[:, ::-1] + [x, y]
        X.append((int(np.min(P[:, 0])), int(np.max(P[:, 0]))))
    print(t, X, 'widths', [b - a + 1 for a, b in X], 'intervals', [X[i + 1][0] - X[i][1] - 1 for i in (0, 2)], 'from-starts', [X[i + 1][0] - X[i][0] for i in (0, 2)])
from PIL import Image
from pathlib import Path
import numpy as np, scipy.ndimage as nd
for k, xx, yy, box in [(0, 0, 0, b) for b in [(524, 2696, 581, 2725), (785, 2702, 832, 2731), (741, 2776, 794, 2805), (992, 2775, 1036, 2804)]] + [(75, 1790, 2505, (60, 26, 104, 55)), (84, 1280, 1345, (54, 25, 90, 47)), (84, 1495, 1350, (53, 23, 93, 47)), (84, 930, 952, (73, 45, 115, 70))]:
    A = photo(209 if k == 75 else 226 if k == 84 else 208)
    x, y, X, Y = [a + b for a, b in zip((xx, yy, xx, yy), box)]
    a = A[y:Y, x:X]
    m = nd.label(a < 95, structure=np.ones((3, 3)))[0]
    c = np.bincount(m.ravel())
    print(c)
    points = []
    for k in np.argsort(c[1:])[-2:] + 1:
        yy, xx = np.unravel_index(np.argmin(np.where(m == k, a.astype(float), 256)), a.shape)
        points.append((int(x + xx), int(y + yy)))
    print('window', x, y, X, Y, points)
    for s in [0, 4]:
        for mode in [8, 4]:
            for t in range(95, 220):
                mask = nd.label(A[y - s:Y + s, x - s:X + s] < t, structure=np.ones((3, 3)) if mode == 8 else None)[0]
                k, l = [mask[j - y + s, i - x + s] for i, j in points]
                if k == l and k:
                    print(s, mode, t)
                    break
from PIL import Image
import numpy as np
from scipy.ndimage import label
samples = [(109, 'qokee[e]s', 2113, 905), (118, 'qokee[e]s', 1408, 1022), (270, 'lkee[o]s', 622, 2226), (270, 'qokee[e]s', 974, 2237), (271, 'lkee[e]s', 974, 2740), (265, 'qokee[o]s', 1202, 1269), (271, 'qoee[e]s', 919, 2684)]
for n, name, x, y in samples:
    im = photo(n)
    m = im[y - 14:y + 15, x - 16:x + 17]

    def score(dx, dy, t):
        return int((im[y - 4 + dy:y + 5 + dy, x + 3 + dx:x + 10 + dx] < t).any(axis=1).sum())

    def jitter(k):
        z = [score(i, j, t) for t in (115, 125, 135) for i in range(-k, k + 1) for j in range(-k, k + 1)]
        return (min(z), max(z))
    caps = []
    for t in (115, 125, 135):
        regions = label(m >= t)[0]
        idx = regions[14, 16]
        edge = np.concatenate((regions[0], regions[-1], regions[:, 0], regions[:, -1]))
        caps.append('X' if not idx else 'open' if idx in edge else 'closed')
    print(n, name, x, y, 'aperture:', caps, 'right flank:', [score(0, 0, t) for t in (115, 125, 135)], 'jitter ±1/2/3:', *[jitter(k) for k in (1, 2, 3)])
from PIL import Image
import numpy as np
from scipy.ndimage import label
g = photo(251)[2440:2569, 5640:5736]

def measure(p, q, k, c):

    def seeds(a, s):
        x, y = (s[0] - 5640, s[1] - 2440)
        return set(a[y - k:y + k + 1, x - k:x + k + 1].ravel()) - {0}
    for t in range(60, 230):
        a = label(g < t, structure=np.ones((3, 3)) if c == 8 else None)[0]
        if seeds(a, p) & seeds(a, q):
            return t
for p, q in [((5693, 2502), (5681, 2549)), ((5693, 2502), (5700, 2533))]:
    print(p, q, [measure(p, q, k, c) for c in (4, 8) for k in (0, 2)])
for p, q in [((5693, 2502), (5724, 2505)), ((5724, 2505), (5700, 2533)), ((5681, 2549), (5700, 2533)), ((5682, 2498), (5681, 2549)), ((5693, 2502), (5692, 2519))]:
    print(p, q, [measure(p, q, k, c) for c in (4, 8) for k in (0, 2)])
A = photo(108)
for j, w in enumerate([(1230, 799, 1276, 858, 1298, 800, 1340, 856), (1364, 798, 1412, 858, 1414, 800, 1453, 856)]):
    print('f18r.6', j, [near(A, w, t) for t in (115, 125, 135, 145, 155)])
for t in [115, 125, 135, 145, 155]:
    vals = []
    for x, y, b, r in [(1155, 801, 1279, 857), (1300, 798, 1412, 857), (1414, 803, 1508, 861)]:
        d, n = label(A[y:r, x:b] < t, np.ones((3, 3)))
        k = np.bincount(d.ravel()) >= 7
        k[0] = False
        P = np.argwhere(k[d])[:, ::-1] + [x, y]
        vals.append((int(np.min(P[:, 0])), int(np.max(P[:, 0]))))
    print('f18r widths', t, vals, [b - a + 1 for a, b in vals])
A = photo(228)
for j, w in enumerate([(855, 2440, 895, 2496, 905, 2450, 947, 2500), (755, 2467, 802, 2500, 802, 2453, 830, 2496)]):
    print('f85r1.31', j, [near(A, w, t) for t in (115, 125, 135)])
for n, windows in [(103, [(1010, 1564, 1073, 1618, 1090, 1578, 1140, 1620), (1240, 1548, 1295, 1614, 1305, 1574, 1358, 1613), (1415, 1560, 1460, 1615, 1472, 1568, 1525, 1612)]), (110, [(494, 1129, 555, 1180, 565, 1142, 608, 1182), (715, 1127, 766, 1190, 778, 1160, 838, 1196), (870, 1150, 920, 1207, 923, 1160, 967, 1208)])]:
    A = photo(n)
    for w in windows:
        print('prose return', n, w, [near(A, w, t) for t in [115, 125, 135, 145, 155]])
for n, windows in [(93, [(1288, 616, 1348, 681, 1350, 636, 1399, 684), (1436, 623, 1476, 684, 1485, 638, 1534, 684)]), (107, [(1480, 2100, 1539, 2171, 1550, 2112, 1608, 2155), (1650, 2110, 1695, 2161, 1695, 2120, 1749, 2158)])]:
    A = photo(n)
    for w in windows:
        print('f9v or f17v', n, w, [near(A, w, t) for t in [115, 125, 135, 145, 155]])
