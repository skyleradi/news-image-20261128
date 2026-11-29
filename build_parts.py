"""Project the Natural Earth coastline and drop one numbered pin per lead story.

`landpath.txt` holds the coast as one pre-projected SVG path: longitude -180..180
maps to x 0..1000 and latitude 90..-90 to y 0..500. Reading that instead of the
GeoJSON keeps the render deterministic and offline, and keeps the repository small
enough that the whole entry build stays under a second.

Every path is resolved from this file's own directory, never from a fixed absolute
path: the same module then builds in the working copy and in a fresh clone, which
is the only way the two runs can be compared byte for byte.
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)

from stories import LEADS, REGION_COLOR

with open(os.path.join(_HERE, 'landpath.txt')) as fh:
    _LAND = fh.read().strip()

FONT = "Liberation Sans,sans-serif"

# Lead 3 (Gaza) and lead 4 (Israel) are about 35 km apart, which is two pixels at
# world scale. Two pins there would overlap and read as one smudged dot, so they
# share a single pill carrying both numbers instead of faking a separation.
CLUSTER = (3, 4)
PILL_LON, PILL_LAT = 34.85, 31.65


def _meridians():
    """Vertical graticule every 30 degrees, drawn under the land."""
    out = []
    for lon in range(-150, 151, 30):
        x = (lon + 180.0) / 360.0 * 1000.0
        out.append(f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="500" '
                   f'stroke="#c3cbc7" stroke-width="1"/>')
    return ''.join(out)


def _parallels():
    """Horizontal graticule every 30 degrees, from 60 south to 75 north."""
    out = []
    for lat in range(-60, 76, 30):
        y = (90.0 - lat) / 180.0 * 500.0
        out.append(f'<line x1="0" y1="{y:.1f}" x2="1000" y2="{y:.1f}" '
                   f'stroke="#c3cbc7" stroke-width="1"/>')
    return ''.join(out)


_GRID = _meridians() + _parallels()


def proj(lon, lat):
    """Equirectangular projection onto the 1000x500 map canvas."""
    return ((lon + 180.0) / 360.0 * 1000.0, (90.0 - lat) / 180.0 * 500.0)


def _pin(x, y, num, colour, r=19, fs=22):
    """One numbered disc. The paper-coloured ring lifts it off the land fill."""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}" '
            f'stroke="#fbf7ee" stroke-width="3.5"/>'
            f'<text x="{x:.1f}" y="{y + r * 0.36:.1f}" text-anchor="middle" '
            f'font-size="{fs}" font-weight="700" fill="#ffffff" '
            f'font-family="{FONT}">{num}</text>')


def _cluster_pill():
    """One capsule standing in for the two leads that share the Levant."""
    x, y = proj(PILL_LON, PILL_LAT)
    return (f'<rect x="{x - 34:.1f}" y="{y - 13:.1f}" width="68" height="26" rx="13" '
            f'fill="{REGION_COLOR["MIDDLE EAST"]}" stroke="#fbf7ee" stroke-width="3.2"/>'
            f'<text x="{x:.1f}" y="{y + 6:.1f}" text-anchor="middle" font-size="16" '
            f'font-weight="700" fill="#ffffff" font-family="{FONT}">'
            f'3&#183;4</text>')


def build_map():
    """The whole map as one inline SVG: sea, graticule, land, pins, cluster pill."""
    pins = []
    for num, region, _field, _status, _head, _body, _why, _icon, lon, lat in LEADS:
        if num in CLUSTER:
            continue
        x, y = proj(lon, lat)
        pins.append(_pin(x, y, num, REGION_COLOR.get(region, "#b03a2e")))
    return ('<svg viewBox="0 0 1000 500" xmlns="http://www.w3.org/2000/svg" '
            'shape-rendering="geometricPrecision">'
            '<rect width="1000" height="500" fill="#cfdcd8"/>'
            + _GRID
            + f'<path d="{_LAND}" fill="#8fa298" stroke="#5f6f66" stroke-width="2" '
              'stroke-linejoin="round"/>'
            + ''.join(pins)
            + _cluster_pill()
            + '</svg>')
