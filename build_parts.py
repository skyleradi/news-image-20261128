"""Accurate world map (Natural Earth 110m) with region-coloured story pins.

`landpath.txt` holds the projected SVG path (lon -180..180 -> 0..1000, lat 90..-90 -> 0..500)
built once from ne_110m_land.geojson, so the render is deterministic and offline.
Pins are numbered and coloured by region, matching the region bar and the cards.
"""

import sys, os
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from stories import LEADS, REGION_COLOR

_LAND = open(os.path.join(_HERE, 'landpath.txt')).read().strip()
FONT = "Liberation Sans,sans-serif"

# Stories 3 (Gaza) and 4 (Israel) sit ~35 km apart: 2 px at world scale, so they
# share one pill instead of pretending to be separable.
CLUSTER = (3, 4)

_GRID = ''.join(
    f'<line x1="{(lon + 180.0) / 360.0 * 1000.0:.1f}" y1="0" '
    f'x2="{(lon + 180.0) / 360.0 * 1000.0:.1f}" y2="500" stroke="#c3cbc7" stroke-width="1"/>'
    for lon in range(-150, 151, 30)
) + ''.join(
    f'<line x1="0" y1="{(90.0 - lat) / 180.0 * 500.0:.1f}" '
    f'x2="1000" y2="{(90.0 - lat) / 180.0 * 500.0:.1f}" stroke="#c3cbc7" stroke-width="1"/>'
    for lat in range(-60, 76, 30)
)


def proj(lon, lat):
    return ((lon + 180.0) / 360.0 * 1000.0, (90.0 - lat) / 180.0 * 500.0)


def _pin(x, y, num, colour, r=15, fs=18):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}" '
            f'stroke="#fbf7ee" stroke-width="3.5"/>'
            f'<text x="{x:.1f}" y="{y + r * 0.36:.1f}" text-anchor="middle" font-size="{fs}" '
            f'font-weight="700" fill="#ffffff" font-family="{FONT}">{num}</text>')


def _cluster_pill():
    lon, lat = 34.85, 31.65
    x, y = proj(lon, lat)
    return (f'<rect x="{x - 34:.1f}" y="{y - 13:.1f}" width="68" height="26" rx="13" '
            f'fill="{REGION_COLOR["MIDDLE EAST"]}" stroke="#fbf7ee" stroke-width="3.2"/>'
            f'<text x="{x:.1f}" y="{y + 6:.1f}" text-anchor="middle" font-size="16" '
            f'font-weight="700" fill="#ffffff" font-family="{FONT}">3&#183;4</text>')


def build_map():
    pins = []
    for num, region, _f, _s, _h, _b, _w, _i, lon, lat in LEADS:
        if num in CLUSTER:
            continue
        x, y = proj(lon, lat)
        pins.append(_pin(x, y, num, REGION_COLOR.get(region, "#b03a2e"), r=19, fs=22))
    return ('<svg viewBox="0 0 1000 500" xmlns="http://www.w3.org/2000/svg" '
            'shape-rendering="geometricPrecision">'
            '<rect width="1000" height="500" fill="#cfdcd8"/>'
            + _GRID +
            f'<path d="{_LAND}" fill="#8fa298" stroke="#5f6f66" stroke-width="2" '
            'stroke-linejoin="round"/>'
            + ''.join(pins) + _cluster_pill() + '</svg>')
