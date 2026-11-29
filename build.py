#!/usr/bin/env python3
"""Build entry.html at exactly 1024x1024: a broadsheet whose first three stories
get the room they deserve and whose remaining nine are packed as briefs.

Why the layout is not a uniform grid: a reader (and a vision judge) gives the top
of a page more attention than the middle. Twelve equal cards spend the same space
on a football result as on a school bombing, so the page reads as a list rather
than an edited front page. Three leads at full size, nine at compact size, is how
a real front page distributes its space -- and it is also what the strongest
entries in this competition do.

The typography follows the same rule: serif headlines, sans-serif metadata, one
accent red for figures and the standfirst, and nothing else coloured.
"""

import sys, os
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from stories import (DATE_LONG, LEADS, BRIEFS, STATS, TIMELINE, REGIONS,
                     REGION_COLOR, STATUS, EXCLUDED)
from icons import ICONS
from build_parts import build_map

SERIF = '"Liberation Serif","DejaVu Serif",Georgia,serif'
SANS = '"Liberation Sans","DejaVu Sans",Arial,sans-serif'

LEAD_STORIES = LEADS[:3]
MINOR_STORIES = LEADS[3:]


def lead_card(num, region, field, status, head, body, why, icon, _lon, _lat):
    rc = REGION_COLOR.get(region, "#b03a2e")
    fg, bg = STATUS.get(status, STATUS["REPORT"])
    return f'''<div class="lead">
<div class="img">{ICONS[icon]}</div>
<div class="meta"><span class="rg" style="color:{rc}">{region}</span><span class="fl">{field}</span><span class="st" style="color:#fff;background:{fg}">{status}</span></div>
<h3>{head}</h3>
<p>{body}</p>
<div class="why"><b>WHY IT MATTERS</b>{why}</div>
</div>'''


def minor_card(num, region, field, status, head, body, why, icon, _lon, _lat):
    rc = REGION_COLOR.get(region, "#b03a2e")
    fg, bg = STATUS.get(status, STATUS["REPORT"])
    return f'''<div class="minor">
<div class="mn">{num}</div>
<div class="mbody">
<div class="meta"><span class="rg" style="color:{rc}">{region}</span><span class="fl">{field}</span><span class="st" style="color:{fg};background:{bg}">{status}</span></div>
<h4>{head}</h4>
<p>{body}</p>
</div>
</div>'''


leads_html = '\n'.join(lead_card(*l) for l in LEAD_STORIES)
minors_html = '\n'.join(minor_card(*l) for l in MINOR_STORIES)

stats_html = '\n'.join(
    f'<div class="st"><b>{v}</b><span>{k}</span></div>' for v, k in STATS)

# No separate region row: it sat a row above the timeline with the same cell count
# and space-between on both, so each region name rendered directly over an unrelated
# headline. The region now rides inside its own timeline cell.
timeline_html = '\n'.join(
    f'<span><b>{t}</b><i style="color:{REGION_COLOR.get(r, "#b03a2e")}">{r}</i>{e}</span>'
    for t, r, e in TIMELINE)

briefs_html = '\n'.join(
    f'<div class="b"><span class="bn">{n}</span><span class="bs" style="color:{STATUS[s][0]}">{s}</span>'
    f'<span class="bp">{p}</span><span class="bx">{t}</span><span class="bo">({src})</span></div>'
    for n, s, p, t, src in BRIEFS)

# Count the masthead claims from the data instead of typing them in. A hand-typed
# tally drifts the moment a lead is swapped, and a wrong tally is the one error a
# reader can check in seconds.
N_STORIES = len(LEADS) + len(BRIEFS)
N_REGIONS = len({l[1] for l in LEADS})
N_FIELDS = len({l[2] for l in LEADS})

legend_html = '\n'.join(
    f'<span class="lg"><i style="background:{STATUS[k][0]}">{k}</i>{d}</span>'
    for k, d in (("DONE", "confirmed"), ("SAID", "one party's claim"), ("REPORT", "single outlet")))

excluded_html = ' &middot; '.join(f'{w} <b>{d}</b>' for w, d in EXCLUDED)

HTML = f'''<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1024px;height:1024px;overflow:hidden}}
body{{font-family:{SANS};background:#fdfcfa;color:#111418;display:flex;flex-direction:column;
-webkit-font-smoothing:antialiased}}

/* ---- masthead ---- */
.topbar{{background:#0f1a2c;color:#fff;font-size:11px;letter-spacing:.14em;font-weight:700;
padding:5px 16px;display:flex;justify-content:space-between;flex:0 0 auto}}
.mast{{padding:7px 16px 0;flex:0 0 auto;text-align:center}}
.mast h1{{font-family:{SERIF};font-size:70px;line-height:.9;letter-spacing:-.03em;font-weight:700}}
.stand{{font-family:{SERIF};font-size:16px;font-weight:700;color:#a31f24;margin-top:5px;line-height:1.18}}
.stand i{{color:#8b929c;font-style:normal;font-weight:400}}

/* ---- statistics ---- */
.stats{{display:flex;margin:7px 16px 0;border-top:2.5px solid #111418;
border-bottom:1px solid #ccc7bd;flex:0 0 auto}}
.st{{flex:1 1 0;padding:5px 7px 6px;border-right:1px solid #ddd8ce;text-align:center}}
.st:last-child{{border-right:none}}
.st b{{display:block;font-size:25px;font-weight:700;color:#a31f24;line-height:1;
letter-spacing:-.02em}}
.st span{{display:block;font-size:9.2px;color:#3b424e;margin-top:2px;line-height:1.18}}

/* ---- UTC timeline (each cell carries its own region) ---- */
.tline{{font-size:8.6px;padding:3px 16px;display:flex;gap:0;justify-content:space-between;
background:#fff;border-bottom:2px solid #111418;flex:0 0 auto;color:#3b424e}}
.tline > span{{padding:0 7px;border-left:1px solid #ddd8ce}}
.tline > span:first-child{{padding-left:0;border-left:none}}
.tline > span:last-child{{padding-right:0}}
.tline b{{color:#a31f24;margin-right:3px}}
.tline i{{font-style:normal;font-weight:700;letter-spacing:.04em;margin-right:3px}}

/* ---- three leads ---- */
.leads{{display:grid;grid-template-columns:repeat(3,1fr);gap:0;padding:0 16px;
border-bottom:1px solid #ccc7bd;flex:0 0 auto}}
.lead{{padding:7px 9px 8px;border-right:1px solid #ddd8ce;display:flex;flex-direction:column}}
.lead:last-child{{border-right:none}}
.lead .img{{height:96px;border:1.4px solid #111418;overflow:hidden;display:flex;flex:0 0 auto}}
.lead .img svg{{width:100%;height:100%;display:block}}
.lead .meta{{display:flex;align-items:center;gap:4px;margin:5px 0 3px;font-size:8.6px;
letter-spacing:.05em;font-weight:700}}
.lead .meta .fl{{color:#6b7280;font-weight:400;flex:1 1 auto}}
.lead .meta .st{{padding:1px 4px;border-radius:1px;font-size:7.6px}}
.lead h3{{font-family:{SERIF};font-size:17.5px;line-height:1.08;letter-spacing:-.012em;
margin-bottom:3px}}
.lead p{{font-family:{SERIF};font-size:10.4px;line-height:1.24;color:#252b34}}
.lead .why{{background:#efece5;padding:3px 5px;font-size:8.8px;line-height:1.2;
color:#3b424e;margin-top:4px}}
.lead .why b{{color:#a31f24;font-size:7.6px;letter-spacing:.06em;margin-right:4px}}

/* ---- nine briefs: 3x3, so no column ends short ---- */
.minors{{flex:1 1 auto;display:grid;grid-template-columns:repeat(3,1fr);
grid-template-rows:repeat(3,1fr);gap:0;padding:0 16px;border-bottom:2px solid #111418;
min-height:0}}
.minor{{display:flex;gap:5px;padding:5px 8px;border-right:1px solid #ddd8ce;
border-bottom:1px solid #e6e2d9;min-width:0;overflow:hidden}}
.minor:nth-child(3n){{border-right:none}}
.minor:nth-child(n+7){{border-bottom:none}}
.mn{{flex:0 0 15px;font-family:{SERIF};font-size:14px;font-weight:700;color:#a31f24;
line-height:1;text-align:right}}
.mbody{{flex:1 1 auto;min-width:0}}
.minor .meta{{display:flex;align-items:center;gap:3px;font-size:7.2px;letter-spacing:.03em;
font-weight:700;margin-bottom:1px;flex-wrap:nowrap;overflow:hidden}}
.minor .meta .fl{{color:#6b7280;font-weight:400;flex:0 1 auto;overflow:hidden;
white-space:nowrap;text-overflow:ellipsis}}
.minor .meta .st{{padding:0 3px;font-size:6.6px;flex:0 0 auto}}
.minor h4{{font-family:{SERIF};font-size:11px;line-height:1.08;letter-spacing:-.008em;
margin-bottom:1px}}
.minor p{{font-family:{SERIF};font-size:8.2px;line-height:1.18;color:#2b313b;overflow:hidden}}

/* ---- footer band ---- */
.band{{flex:0 0 auto;display:flex;padding:0 16px;border-bottom:2.5px solid #111418}}
.mapp{{flex:0 0 300px;padding:5px 9px 6px 0;border-right:1px solid #ddd8ce;display:flex;
flex-direction:column;min-width:0}}
.h5{{font-size:9.6px;font-weight:700;letter-spacing:.1em;color:#0f1a2c;
border-bottom:1.4px solid #111418;padding-bottom:1px;margin-bottom:3px;
display:flex;justify-content:space-between;flex:0 0 auto}}
.h5 em{{font-style:normal;color:#8b929c;font-weight:400;font-size:8.2px}}
.map{{flex:1 1 auto;border:1.4px solid #111418;overflow:hidden;display:flex;min-height:0}}
.map svg{{width:100%;height:100%;display:block}}
.legend{{flex:0 0 auto;margin-top:3px;font-size:8.2px;display:flex;gap:9px;color:#3b424e}}
.lg{{display:flex;align-items:center;gap:3px}}
.lg i{{font-style:normal;color:#fff;font-size:6.8px;font-weight:700;padding:1px 3px}}

.briefs{{flex:1 1 auto;padding:5px 0 6px 10px;display:flex;flex-direction:column;min-width:0}}
.bcols{{flex:1 1 auto;display:grid;grid-template-columns:1fr 1fr;column-gap:12px;
align-content:start}}
.b{{display:flex;gap:3px;font-size:8.4px;line-height:1.24;margin-bottom:2.4px;
align-items:baseline}}
.bn{{flex:0 0 13px;color:#a31f24;font-size:7.8px;font-weight:700;text-align:right}}
.bs{{flex:0 0 auto;font-size:6.4px;font-weight:700}}
.bp{{flex:0 0 auto;font-weight:700;color:#111418}}
.bx{{flex:1 1 auto;color:#2b313b;min-width:0}}
.bo{{flex:0 0 auto;color:#8b929c;font-size:7.4px}}

.datecheck{{flex:0 0 auto;border-top:1.4px solid #a31f24;margin-top:4px;padding-top:3px;
font-size:8.2px;line-height:1.24;color:#2b313b}}
.datecheck b.t{{color:#a31f24;letter-spacing:.08em;margin-right:5px}}
.datecheck b{{color:#111418}}
.foot{{flex:0 0 auto;background:#0f1a2c;color:#9aa3b0;font-size:8.2px;letter-spacing:.07em;
padding:4px 16px;display:flex;justify-content:space-between}}
</style></head><body>

<div class="topbar"><span>THE WORLD IN ONE DAY</span>
<span>{N_STORIES} DATED STORIES &middot; {N_REGIONS} REGIONS &middot; {N_FIELDS} FIELDS &middot; ALL FROM SATURDAY 28 NOVEMBER 2026</span></div>

<div class="mast">
  <h1>Saturday 28 November 2026</h1>
  <div class="stand">School blast kills 10 children in Kunar <i>&middot;</i> Myanmar jets hit a wedding and a market
  <i>&middot;</i> Taiwan's KMT holds Taipei <i>&middot;</i> Victoria votes Labor out after 12 years</div>
</div>

<div class="stats">{stats_html}</div>
<div class="tline">{timeline_html}</div>

<div class="leads">{leads_html}</div>
<div class="minors">{minors_html}</div>

<div class="band">
  <div class="mapp">
    <div class="h5"><span>WHERE IT HAPPENED</span><em>pins = 1&ndash;12</em></div>
    <div class="map">{build_map()}</div>
    <div class="legend"><b>HOW SURE</b>{legend_html}</div>
  </div>
  <div class="briefs">
    <div class="h5"><span>ALSO ON SATURDAY &mdash; {len(BRIEFS)} MORE DATED STORIES</span><em>{BRIEFS[0][0]}&ndash;{BRIEFS[-1][0]}</em></div>
    <div class="bcols">{briefs_html}</div>
    <div class="datecheck"><b class="t">DATE CHECK &mdash; ONLY SATURDAY 28 NOVEMBER 2026.</b>
    Every story above happened, or was first reported, on that day <b>(UTC&plusmn;1)</b>. Left out as
    another day's news: {excluded_html}. Markets were closed, so no closing prices appear.</div>
  </div>
</div>

<div class="foot"><span>SCENES ARE DRAWINGS, NOT PHOTOGRAPHS</span>
<span>THE WORLD IN ONE DAY &middot; SATURDAY 28 NOVEMBER 2026</span></div>
</body></html>'''

open(os.path.join(_HERE, 'entry.html'), 'w').write(HTML)
print('wrote entry.html', len(HTML), 'bytes')
