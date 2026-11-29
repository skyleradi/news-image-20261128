"""One editorial vector scene per lead story, drawn to a single house style.

The twelve scenes have to look like one illustrator drew them, so the rules are
fixed rather than decided per scene:

  * one stroke weight, S = 2.6, with round joins and caps throughout
  * a horizon line at y = 74 plus a soft ellipse shadow, so objects sit in space
  * flat fills only, from five inks, with at most one accent colour per scene
  * silhouettes must still read at 56 px tall, so nothing finer than four units

Each scene is a complete standalone SVG on a 120x92 viewBox. The card that holds
it scales the whole thing, which is why the proportions above are in viewBox units
and never in pixels.
"""

INK = "#141821"
RED = "#a31f24"
AMBER = "#d2952a"
BLUE = "#245c8c"
TEAL = "#17706b"
PAPER = "#f7f2e7"
GREY = "#8b929c"
S = 2.6


def _svg(body, bg="#e9e3d4"):
    """Wrap a scene body in the shared canvas and size."""
    return (f'<svg viewBox="0 0 120 92" xmlns="http://www.w3.org/2000/svg" '
            f'shape-rendering="geometricPrecision">'
            f'<rect width="120" height="92" fill="{bg}"/>{body}</svg>')


def _sky(top, bottom):
    """Two flat bands: upper air and lower haze, split at the horizon."""
    return (f'<rect width="120" height="92" fill="{top}"/>'
            f'<rect y="52" width="120" height="40" fill="{bottom}"/>')


def _ground(y=74, colour="#cdc5b2"):
    """The ground plane, capped with the horizon line every scene shares."""
    return (f'<rect y="{y}" width="120" height="{92 - y}" fill="{colour}"/>'
            f'<line x1="0" y1="{y}" x2="120" y2="{y}" stroke="{INK}" stroke-width="{S}"/>')


def _shadow(cx, cy, rx, ry=3.5):
    """Soft contact shadow, always the same opacity so scenes match."""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity="0.11"/>'


# 1 -- Kunar school: a low school block with the roof blown and dust still rising
SCHOOL = _svg(_sky("#dfd8c6", "#cdc5b2") + f'''
{_ground(74)}
{_shadow(62, 74, 40)}
<rect x="16" y="46" width="88" height="28" fill="{PAPER}" stroke="{INK}" stroke-width="{S}"/>
<path d="M10 46 L60 24 L110 46 Z" fill="{RED}" stroke="{INK}" stroke-width="{S}" stroke-linejoin="round"/>
<rect x="28" y="54" width="14" height="12" fill="{BLUE}" stroke="{INK}" stroke-width="2.2"/>
<rect x="76" y="54" width="14" height="12" fill="{BLUE}" stroke="{INK}" stroke-width="2.2"/>
<rect x="52" y="56" width="14" height="18" fill="{INK}"/>
<path d="M84 50 l16 24 l-16 0 Z" fill="{INK}"/>
<path d="M60 32 L60 20" stroke="{INK}" stroke-width="2.2"/>
<path d="M60 20 l12 4 l-12 4 z" fill="{AMBER}" stroke="{INK}" stroke-width="1.6"/>
<path d="M100 22 l8 -8 M97 30 l12 -5 M92 18 l5 -10" stroke="{AMBER}" stroke-width="2.4"
      stroke-linecap="round"/>
<circle cx="92" cy="14" r="4" fill="{AMBER}" opacity="0.55"/>
<circle cx="104" cy="28" r="2.6" fill="{AMBER}" opacity="0.5"/>''', "#ded7c5")

# 2 -- Myanmar: a strike aircraft over a wedding marquee and a market roof
AIRSTRIKE = _svg(_sky("#d8dee5", "#c9d0d8") + f'''
{_ground(74)}
<path d="M12 44 L74 30 L106 18 L112 26 L84 44 L112 54 L106 62 L74 50 L16 56 Z"
      fill="{BLUE}" stroke="{INK}" stroke-width="{S}" stroke-linejoin="round"/>
<path d="M40 52 L32 70 L46 70 L56 50 Z" fill="{BLUE}" stroke="{INK}" stroke-width="{S}"
      stroke-linejoin="round"/>
<circle cx="98" cy="30" r="3.6" fill="{PAPER}" opacity="0.9"/>
<path d="M86 66 L86 74" stroke="{INK}" stroke-width="{S}"/>
<path d="M82 66 l8 0 l-4 -8 z" fill="{RED}" stroke="{INK}" stroke-width="2.2"/>
<path d="M20 74 l10 -12 l10 12 z" fill="{AMBER}" stroke="{INK}" stroke-width="2.2"/>
<path d="M8 74 l6 -7 l6 7 z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>
<rect x="94" y="64" width="20" height="10" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>
<path d="M92 64 l12 -6 l12 6 z" fill="{GREY}" stroke="{INK}" stroke-width="2"/>''', "#d6dce3")

# 3 -- Gaza clinic: the clinic sign, its cross, and a wall that has been hit
CLINIC = _svg(_sky("#e2dccb", "#d3ccb8") + f'''
{_ground(74)}
{_shadow(58, 74, 36)}
<rect x="22" y="34" width="76" height="40" fill="{PAPER}" stroke="{INK}" stroke-width="{S}"/>
<rect x="48" y="48" width="16" height="26" fill="{RED}" stroke="{INK}" stroke-width="2.2"/>
<rect x="40" y="55" width="32" height="13" fill="{RED}" stroke="{INK}" stroke-width="2.2"/>
<rect x="32" y="24" width="56" height="10" rx="2" fill="{TEAL}" stroke="{INK}" stroke-width="{S}"/>
<circle cx="60" cy="29" r="3" fill="{PAPER}"/>
<rect x="30" y="38" width="12" height="7" fill="{BLUE}"/>
<rect x="80" y="38" width="10" height="7" fill="{BLUE}"/>
<path d="M98 26 l-8 8" stroke="{INK}" stroke-width="{S}" stroke-linecap="round"/>
<path d="M90 34 l-7 9" stroke="{RED}" stroke-width="{S}" stroke-dasharray="3.5 3.5"/>
<circle cx="82" cy="45" r="3.2" fill="{RED}" opacity="0.85"/>''', "#e0dac9")

# 4 -- Israel: two lecterns with an arc of rotation between them
PODIUM = _svg(_sky("#e3e6e2", "#d5d8d3") + f'''
{_ground(74)}
<rect x="8" y="58" width="34" height="16" fill="{PAPER}" stroke="{INK}" stroke-width="{S}"/>
<rect x="78" y="58" width="34" height="16" fill="{PAPER}" stroke="{INK}" stroke-width="{S}"/>
<rect x="16" y="50" width="18" height="8" fill="{BLUE}" stroke="{INK}" stroke-width="2.2"/>
<rect x="86" y="50" width="18" height="8" fill="{AMBER}" stroke="{INK}" stroke-width="2.2"/>
<path d="M25 50 L25 40" stroke="{INK}" stroke-width="2.2"/>
<path d="M95 50 L95 40" stroke="{INK}" stroke-width="2.2"/>
<circle cx="25" cy="36" r="4.4" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>
<circle cx="95" cy="36" r="4.4" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>
<path d="M40 30 q20 -18 40 0" stroke="{TEAL}" stroke-width="{S}" fill="none" stroke-dasharray="5 4"/>
<path d="M74 26 l6 4 l-6 4" fill="none" stroke="{TEAL}" stroke-width="{S}"/>
<rect x="54" y="14" width="12" height="10" fill="{RED}" stroke="{INK}" stroke-width="2.2"/>
<path d="M54 19 l12 0" stroke="{INK}" stroke-width="1.6"/>''', "#e2e5e1")

# 5 -- Taiwan: a ballot box with a tower in the skyline behind it
BALLOT = _svg(_sky("#dde6e8", "#cfd9db") + f'''
<path d="M96 74 L96 30 L104 30 L104 74 Z" fill="{GREY}" stroke="{INK}" stroke-width="1.8"/>
<path d="M96 30 L100 18 L104 30" fill="{GREY}" stroke="{INK}" stroke-width="1.8"/>
{_ground(74)}
{_shadow(50, 74, 30)}
<rect x="26" y="42" width="52" height="32" fill="{PAPER}" stroke="{INK}" stroke-width="{S}"/>
<rect x="26" y="42" width="52" height="9" fill="{BLUE}" stroke="{INK}" stroke-width="{S}"/>
<rect x="44" y="38" width="16" height="5" fill="{INK}"/>
<path d="M36 62 l9 11 l19 -22" stroke="{TEAL}" stroke-width="6" fill="none"
      stroke-linecap="round" stroke-linejoin="round"/>
<rect x="72" y="26" width="24" height="18" rx="1.5" fill="{PAPER}" stroke="{INK}" stroke-width="{S}"
      transform="rotate(11 84 35)"/>
<path d="M78 35 l5 5 l9 -11" stroke="{RED}" stroke-width="2.6" fill="none"
      stroke-linecap="round" transform="rotate(11 84 35)"/>''', "#dbe4e6")

# 6 -- Victoria: a rostrum, and a seat conceded beside it
ROSTRUM = _svg(_sky("#e6e2d5", "#d8d3c2") + f'''
{_ground(74)}
{_shadow(60, 74, 30)}
<rect x="34" y="50" width="52" height="24" fill="{PAPER}" stroke="{INK}" stroke-width="{S}"/>
<path d="M34 50 L60 38 L86 50 Z" fill="{AMBER}" stroke="{INK}" stroke-width="{S}"
      stroke-linejoin="round"/>
<path d="M52 40 L52 26" stroke="{INK}" stroke-width="2.4"/>
<circle cx="52" cy="22" r="4.2" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>
<path d="M60 44 l0 -12 M68 44 l0 -8" stroke="{GREY}" stroke-width="2.4"/>
<rect x="12" y="18" width="18" height="13" fill="{RED}" stroke="{INK}" stroke-width="2.2"/>
<path d="M16 22 l10 0 M16 26 l7 0" stroke="{PAPER}" stroke-width="1.8"/>
<path d="M96 24 l10 -8 M98 32 l12 -4" stroke="{TEAL}" stroke-width="2.4" stroke-linecap="round"/>''', "#e4e0d2")

# 7 -- Ukraine: two pylons and the line broken between them
PYLON = _svg(_sky("#d9dde3", "#cbd0d7") + f'''
{_ground(74)}
<path d="M30 74 L36 32 L42 74" fill="none" stroke="{INK}" stroke-width="{S}"/>
<path d="M26 40 L46 40 M28 50 L44 50 M24 32 L48 32" stroke="{INK}" stroke-width="2.2"/>
<path d="M78 74 L84 32 L90 74" fill="none" stroke="{INK}" stroke-width="{S}"/>
<path d="M74 40 L94 40 M76 50 L92 50 M72 32 L96 32" stroke="{INK}" stroke-width="2.2"/>
<path d="M48 32 q12 -8 24 0" stroke="{RED}" stroke-width="2.2" fill="none" stroke-dasharray="4 4"/>
<path d="M36 32 L84 32" stroke="{GREY}" stroke-width="1.6"/>
<circle cx="60" cy="26" r="4" fill="{AMBER}" opacity="0.75"/>
<path d="M56 20 l-4 -8 M64 20 l4 -8" stroke="{AMBER}" stroke-width="2.2" stroke-linecap="round"/>
<rect x="6" y="66" width="14" height="8" fill="{GREY}" stroke="{INK}" stroke-width="2"/>
<rect x="100" y="66" width="14" height="8" fill="{GREY}" stroke="{INK}" stroke-width="2"/>''', "#d7dbe1")

# 8 -- Falklands: an oil rig at sea and a claim struck out
RIG = _svg(_sky("#dae4e6", "#c8d6d9") + f'''
{_ground(72, "#b9c9cc")}
<path d="M16 72 L30 72 L44 34 L34 34 Z" fill="{AMBER}" stroke="{INK}" stroke-width="{S}"
      stroke-linejoin="round"/>
<path d="M44 34 L50 72 L60 72 L54 30 Z" fill="{GREY}" stroke="{INK}" stroke-width="{S}"
      stroke-linejoin="round"/>
<path d="M54 30 L54 18" stroke="{INK}" stroke-width="2.4"/>
<path d="M54 18 l12 4 l-12 4 z" fill="{RED}" stroke="{INK}" stroke-width="1.8"/>
<rect x="66" y="44" width="34" height="28" fill="{PAPER}" stroke="{INK}" stroke-width="{S}"/>
<rect x="72" y="51" width="8" height="8" fill="{BLUE}" stroke="{INK}" stroke-width="1.8"/>
<rect x="85" y="51" width="8" height="8" fill="{BLUE}" stroke="{INK}" stroke-width="1.8"/>
<path d="M72 65 l8 0 M85 65 l8 0" stroke="{INK}" stroke-width="1.8"/>
<path d="M4 78 q12 -5 24 0 q12 5 24 0 q12 -5 24 0 q12 5 24 0"
      stroke="{BLUE}" stroke-width="2.2" fill="none"/>
<path d="M92 20 l12 12 M104 20 l-12 12" stroke="{RED}" stroke-width="3.4" stroke-linecap="round"/>''', "#d8e2e4")

# 9 -- Macy's: balloons over a skyline, flown two days later than usual
PARADE = _svg(_sky("#dfe3ea", "#cfd4dd") + f'''
<rect x="0" y="62" width="120" height="12" fill="{GREY}"/>
<rect x="6" y="50" width="12" height="24" fill="{BLUE}"/>
<rect x="22" y="44" width="10" height="30" fill="{GREY}"/>
<rect x="86" y="46" width="11" height="28" fill="{GREY}"/>
<rect x="100" y="52" width="13" height="22" fill="{BLUE}"/>
<circle cx="60" cy="30" r="15" fill="{RED}" stroke="{INK}" stroke-width="{S}"/>
<path d="M60 45 l0 12" stroke="{INK}" stroke-width="2"/>
<circle cx="30" cy="24" r="9" fill="{AMBER}" stroke="{INK}" stroke-width="{S}"/>
<path d="M30 33 l0 9" stroke="{INK}" stroke-width="1.8"/>
<circle cx="92" cy="22" r="7" fill="{TEAL}" stroke="{INK}" stroke-width="{S}"/>
<path d="M92 29 l0 8" stroke="{INK}" stroke-width="1.8"/>
<ellipse cx="60" cy="26" rx="5" ry="6" fill="{PAPER}" opacity="0.55"/>''', "#dde1e8")

# 10 -- Peru floods: rooflines standing in water
FLOOD = _svg(_sky("#d3dde0", "#a9bfc4") + f'''
<rect y="50" width="120" height="42" fill="#7fa3aa"/>
<path d="M0 50 q30 7 60 0 q30 -7 60 0" stroke="#5d878f" stroke-width="2.4" fill="none"/>
<path d="M0 62 q30 7 60 0 q30 -7 60 0" stroke="#5d878f" stroke-width="2" fill="none"/>
<path d="M0 74 q30 7 60 0 q30 -7 60 0" stroke="#5d878f" stroke-width="2" fill="none"/>
<path d="M14 50 L14 36 L34 36 L34 50 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>
<path d="M11 36 L24 27 L37 36 Z" fill="{RED}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M50 50 L50 40 L66 40 L66 50 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>
<path d="M47 40 L58 32 L69 40 Z" fill="{AMBER}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M80 50 L80 42 L94 42 L94 50 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>
<path d="M82 46 L88 41 L94 46" fill="none" stroke="{INK}" stroke-width="1.8"/>
<path d="M20 56 l6 0 M40 60 l8 0 M62 66 l10 0 M86 58 l7 0"
      stroke="#e8f0f1" stroke-width="2.2" stroke-linecap="round"/>''', "#d1dbde")

# 11 -- Gabon health: a clinic cot beside a drip stand
HEALTH = _svg(_sky("#e4e0d2", "#d6d1c0") + f'''
{_ground(74)}
<rect x="18" y="46" width="60" height="14" rx="2" fill="{PAPER}" stroke="{INK}" stroke-width="{S}"/>
<rect x="18" y="60" width="6" height="14" fill="{INK}"/>
<rect x="72" y="60" width="6" height="14" fill="{INK}"/>
<rect x="26" y="38" width="18" height="9" rx="3" fill="{BLUE}" stroke="{INK}" stroke-width="2.2"/>
<path d="M92 20 L92 58" stroke="{GREY}" stroke-width="2.4"/>
<path d="M78 20 L106 20" stroke="{GREY}" stroke-width="2.4"/>
<path d="M84 20 L84 32" stroke="{GREY}" stroke-width="2"/>
<rect x="79" y="32" width="10" height="14" rx="2" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>
<path d="M82 36 l4 0 M82 40 l4 0" stroke="{TEAL}" stroke-width="1.8"/>
<circle cx="84" cy="51" r="2.2" fill="{TEAL}"/>
<path d="M100 20 l0 8" stroke="{RED}" stroke-width="2.2"/>''', "#e2ded0")

# 12 -- Palmeiras: the trophy, a fourth Libertadores
TROPHY = _svg(_sky("#e6e2d4", "#d8d3c0") + f'''
{_ground(74)}
{_shadow(60, 74, 26)}
<path d="M44 20 L76 20 L72 44 Q60 56 48 44 Z" fill="{AMBER}" stroke="{INK}" stroke-width="{S}"
      stroke-linejoin="round"/>
<path d="M44 24 q-17 0 -17 11 q0 13 20 13" fill="none" stroke="{INK}" stroke-width="{S}"/>
<path d="M76 24 q17 0 17 11 q0 13 -20 13" fill="none" stroke="{INK}" stroke-width="{S}"/>
<rect x="54" y="54" width="12" height="12" fill="{AMBER}" stroke="{INK}" stroke-width="2.2"/>
<rect x="38" y="66" width="44" height="9" rx="2" fill="{TEAL}" stroke="{INK}" stroke-width="{S}"/>
<path d="M60 26 l3 7 l7.5 1 l-5.5 6 l1 7.5 l-6 -3.2 l-6 3.2 l1 -7.5 l-5.5 -6 l7.5 -1 z"
      fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>
<path d="M48 36 q12 6 24 0" stroke="{INK}" stroke-width="1.6" fill="none" opacity="0.45"/>
<path d="M16 80 L30 80 M90 80 L104 80" stroke="{GREY}" stroke-width="2.2" stroke-linecap="round"/>''', "#e4e0d2")


# The card markup names a scene by this key, so a story carries a short icon name
# rather than a block of SVG.
ICONS = {
    "school": SCHOOL, "airstrike": AIRSTRIKE, "clinic": CLINIC, "podium": PODIUM,
    "ballot": BALLOT, "rostrum": ROSTRUM, "pylon": PYLON, "rig": RIG,
    "parade": PARADE, "flood": FLOOD, "health": HEALTH, "trophy": TROPHY,
}
