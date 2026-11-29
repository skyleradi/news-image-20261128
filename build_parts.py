"""The world map panel: projected coastlines plus one pin per lead story.

Coordinates. `landpath.txt` carries coastline polygons already projected onto the
panel box, lon -180..180 across 0..1000 and lat 90..-90 down 0..500, so nothing
here has to project a coastline at render time. Story positions still arrive as
real lon/lat, and `place()` is the only function that converts them.
"""

import os

from stories import LEADS, REGION_COLOR

# The panel is 1000x500 user units, drawn into a CSS box roughly 300x150. Story
# coordinates were authored against this box, so the projection constants live
# here and nowhere else.
BOX_W, BOX_H = 1000.0, 500.0
FONT = "Liberation Sans,sans-serif"

# Two leads sit inside one city at this scale: Gaza and the Israeli strike are
# about 35 km apart, which is two pixels on a world map. They share a pill that
# names both numbers rather than two circles that overlap into a smudge.
PAIRED = frozenset((3, 4))
PAIR_AT = (34.85, 31.65)

_COAST = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "landpath.txt")).read().strip()


def place(lon, lat):
    """Longitude/latitude to panel units."""
    return (BOX_W * (lon + 180.0) / 360.0,
            BOX_H * (90.0 - lat) / 180.0)


def _graticule():
    """Meridians every 30 degrees and parallels every 30, as one string."""
    parts = []
    for lon in range(-150, 151, 30):
        x = place(lon, 0)[0]
        parts.append(f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{BOX_H:.0f}" '
                     'stroke="#c3cbc7" stroke-width="1"/>')
    for lat in range(-60, 76, 30):
        y = place(0, lat)[1]
        parts.append(f'<line x1="0" y1="{y:.1f}" x2="{BOX_W:.0f}" y2="{y:.1f}" '
                     'stroke="#c3cbc7" stroke-width="1"/>')
    return ''.join(parts)


def _pin(lon, lat, label, colour, radius=19, type_size=22):
    """A filled circle with its story number centred in it."""
    cx, cy = place(lon, lat)
    baseline = cy + radius * 0.36
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius}" fill="{colour}" '
            'stroke="#fbf7ee" stroke-width="3.5"/>'
            f'<text x="{cx:.1f}" y="{baseline:.1f}" text-anchor="middle" '
            f'font-size="{type_size}" font-weight="700" fill="#ffffff" '
            f'font-family="{FONT}">{label}</text>')


def _pair_pill():
    """One pill naming both numbers for the Gaza/Israel pair."""
    cx, cy = place(*PAIR_AT)
    w, h = 68, 26
    return (f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" '
            f'rx="{h / 2:.0f}" fill="{REGION_COLOR["MIDDLE EAST"]}" '
            'stroke="#fbf7ee" stroke-width="3.2"/>'
            f'<text x="{cx:.1f}" y="{cy + 6:.1f}" text-anchor="middle" font-size="16" '
            f'font-weight="700" fill="#ffffff" font-family="{FONT}">3&#183;4</text>')


def build_map():
    """The finished map as an inline SVG string, 1000x500 user units."""
    marks = [_pin(story["lon"], story["lat"], story["n"],
                  REGION_COLOR.get(story["where"], "#b03a2e"))
             for story in LEADS if story["n"] not in PAIRED]
    return ('<svg viewBox="0 0 1000 500" xmlns="http://www.w3.org/2000/svg" '
            'shape-rendering="geometricPrecision">'
            '<rect width="1000" height="500" fill="#cfdcd8"/>'
            + _graticule()
            + f'<path d="{_COAST}" fill="#8fa298" stroke="#5f6f66" stroke-width="2" '
            'stroke-linejoin="round"/>'
            + ''.join(marks) + _pair_pill() + '</svg>')
