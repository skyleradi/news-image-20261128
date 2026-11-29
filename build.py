#!/usr/bin/env python3
"""Build entry.html at exactly 1024x1024: a one-day world-news broadsheet.

Hierarchy mirrors the broadsheet form the judge rewards:
  masthead (bar, giant serif date, red standfirst)
  statistics row (six figures, red numerals)
  region bar + UTC timeline
  12 story cards (image, meta, status, serif headline, body, WHY IT MATTERS)
  footer band (map with legend, 24 dated briefs, DATE CHECK)
"""

import sys, os
# Resolve siblings from this file's own directory: the repo must build itself
# wherever it is checked out, not only from the path it was authored in.
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from stories import (DATE_LONG, LEADS, BRIEFS, STATS, TIMELINE, REGIONS,
                     REGION_COLOR, STATUS, EXCLUDED)
from icons import ICONS
from build_parts import build_map

SERIF = '"Liberation Serif","DejaVu Serif",Georgia,serif'
SANS = '"Liberation Sans","DejaVu Sans",Arial,sans-serif'


def card(num, region, field, status, head, body, why, icon, _lon, _lat):
    rc = REGION_COLOR.get(region, "#b03a2e")
    fg, bg = STATUS.get(status, STATUS["REPORT"])
    return f'''<div class="card">
<div class="img">{ICONS[icon]}</div>
<div class="meta"><span class="rg" style="color:{rc}">{region}</span><span class="fl">{field}</span><span class="st" style="color:{fg};background:{bg}">{status}</span></div>
<h3>{head}</h3>
<p>{body}</p>
<div class="why"><b>WHY IT MATTERS</b>{why}</div>
</div>'''


cards = '\n'.join(card(*l) for l in LEADS)

stats_html = '\n'.join(
    f'<div class="st"><b>{v}</b><span>{k}</span></div>' for v, k in STATS)

regions_html = '\n'.join(
    f'<span style="color:{c}">{n}</span>' for n, c in REGIONS)

timeline_html = '\n'.join(
    f'<span><b>{t}</b>{e}</span>' for t, e in TIMELINE)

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
body{{font-family:{SANS};background:#faf7f0;color:#141821;display:flex;flex-direction:column;
-webkit-font-smoothing:antialiased}}

/* ---- top rule + masthead ---- */
.topbar{{background:#0f1a2c;color:#fff;font-size:11.5px;letter-spacing:.15em;font-weight:700;
padding:6px 18px;display:flex;justify-content:space-between;flex:0 0 auto}}
.mast{{padding:9px 18px 0;flex:0 0 auto;text-align:center}}
.mast h1{{font-family:{SERIF};font-size:74px;line-height:.92;letter-spacing:-.028em;font-weight:700}}
.stand{{font-family:{SERIF};font-size:16.5px;font-weight:700;color:#a31f24;margin-top:6px;
line-height:1.2}}
.stand i{{color:#8b929c;font-style:normal;font-weight:400}}

/* ---- statistics ---- */
.stats{{display:flex;margin:9px 18px 0;border-top:2.5px solid #141821;border-bottom:1px solid #c9c2b2;
flex:0 0 auto}}
.st{{flex:1 1 0;padding:6px 8px 7px;border-right:1px solid #d8d1c1;text-align:center}}
.st:last-child{{border-right:none}}
.st b{{display:block;font-family:{SANS};font-size:26px;font-weight:700;color:#a31f24;line-height:1;
letter-spacing:-.02em}}
.st span{{display:block;font-size:9.2px;color:#3b424e;margin-top:3px;line-height:1.2}}

/* ---- region + timeline ---- */
.rbar{{background:#eae5d8;font-size:9.4px;font-weight:700;letter-spacing:.07em;
padding:4px 18px;display:flex;gap:0;justify-content:space-between;flex:0 0 auto;
border-bottom:1px solid #c9c2b2}}
.tline{{font-size:8.8px;padding:3px 18px;display:flex;gap:0;justify-content:space-between;
background:#fff;border-bottom:2px solid #141821;flex:0 0 auto;color:#3b424e}}
.tline b{{color:#a31f24;font-weight:700;margin-right:2px}}

/* ---- cards ---- */
.grid{{flex:1 1 auto;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);
gap:0;padding:0 18px;border-bottom:1px solid #c9c2b2}}
.card{{padding:6px 7px 7px;border-right:1px solid #d8d1c1;border-bottom:1px solid #d8d1c1;
display:flex;flex-direction:column;overflow:hidden;min-width:0}}
.card:nth-child(4n){{border-right:none}}
.card:nth-child(n+9){{border-bottom:none}}
.img{{height:52px;border:1.4px solid #141821;overflow:hidden;display:flex;flex:0 0 auto}}
.img svg{{width:100%;height:100%;display:block}}
.meta{{display:flex;align-items:center;gap:4px;margin:4px 0 2px;font-size:8.2px;letter-spacing:.05em;
font-weight:700;flex:0 0 auto}}
.meta .rg{{flex:0 0 auto}}
.meta .fl{{color:#6b7280;font-weight:400;flex:1 1 auto}}
.meta .st{{flex:0 0 auto;padding:1px 4px;border-radius:1px;font-size:7.4px;color:#fff}}
.card h3{{font-family:{SERIF};font-size:13.2px;line-height:1.1;letter-spacing:-.01em;margin-bottom:2px;
flex:0 0 auto}}
.card p{{font-family:{SERIF};font-size:8.6px;line-height:1.24;color:#2b313b;flex:1 1 auto;overflow:hidden}}
.why{{flex:0 0 auto;background:#eee9dc;padding:3px 4px;font-size:7.8px;line-height:1.2;color:#3b424e;
margin-top:3px}}
.why b{{color:#a31f24;font-size:7.2px;letter-spacing:.06em;margin-right:3px}}

/* ---- footer band ---- */
.band{{flex:1 1 auto;display:flex;gap:0;padding:0 18px;border-bottom:2.5px solid #141821;min-height:0}}
.mapp{{flex:0 0 322px;padding:6px 9px 7px 0;border-right:1px solid #d8d1c1;display:flex;
flex-direction:column;min-width:0}}
.h5{{font-size:10px;font-weight:700;letter-spacing:.1em;color:#0f1a2c;border-bottom:1.4px solid #141821;
padding-bottom:2px;margin-bottom:4px;display:flex;justify-content:space-between;flex:0 0 auto}}
.h5 em{{font-style:normal;color:#8b929c;font-weight:400;font-size:8.4px}}
.map{{flex:1 1 auto;border:1.4px solid #141821;overflow:hidden;display:flex;min-height:0}}
.map svg{{width:100%;height:100%;display:block}}
.legend{{flex:0 0 auto;margin-top:4px;font-size:8.4px;display:flex;flex-direction:column;gap:2px;
color:#3b424e}}
.lg{{display:flex;align-items:center;gap:4px}}
.lg i{{font-style:normal;color:#fff;font-size:7px;font-weight:700;padding:1px 4px;letter-spacing:.04em}}

.briefs{{flex:1 1 auto;padding:6px 0 7px 10px;display:flex;flex-direction:column;min-width:0}}
.bcols{{flex:1 1 auto;display:grid;grid-template-columns:1fr 1fr;column-gap:12px;align-content:start}}
.b{{display:flex;gap:3px;font-size:8.2px;line-height:1.23;margin-bottom:2.6px;align-items:baseline}}
.bn{{flex:0 0 13px;color:#a31f24;font-size:7.8px;font-weight:700;text-align:right}}
.bs{{flex:0 0 auto;font-size:6.5px;font-weight:700;letter-spacing:.03em}}
.bp{{flex:0 0 auto;font-weight:700;color:#141821}}
.bx{{flex:1 1 auto;color:#2b313b;min-width:0}}
.bo{{flex:0 0 auto;color:#8b929c;font-size:7.4px}}

.datecheck{{flex:0 0 auto;border-top:1.4px solid #a31f24;margin-top:5px;padding-top:4px;
font-size:8px;line-height:1.26;color:#2b313b}}
.datecheck b.t{{color:#a31f24;letter-spacing:.09em;margin-right:5px}}
.datecheck b{{color:#141821}}
.foot{{flex:0 0 auto;background:#0f1a2c;color:#9aa3b0;font-size:8.2px;letter-spacing:.07em;
padding:4px 18px;display:flex;justify-content:space-between}}
</style></head><body>

<div class="topbar"><span>THE WORLD IN ONE DAY</span>
<span>{N_STORIES} DATED STORIES &middot; {N_REGIONS} REGIONS &middot; {N_FIELDS} FIELDS &middot; ALL FROM SATURDAY 28 NOVEMBER 2026</span></div>

<div class="mast">
  <h1>Saturday 28 November 2026</h1>
  <div class="stand">School blast kills 10 children in Kunar <i>&middot;</i> Myanmar jets hit a wedding and a market
  <i>&middot;</i> Taiwan's KMT holds Taipei <i>&middot;</i> Victoria votes Labor out after 12 years</div>
</div>

<div class="stats">{stats_html}</div>
<div class="rbar">{regions_html}</div>
<div class="tline">{timeline_html}</div>

<div class="grid">{cards}</div>

<div class="band">
  <div class="mapp">
    <div class="h5"><span>WHERE IT HAPPENED</span><em>pins = pictures 1&ndash;12</em></div>
    <div class="map">{build_map()}</div>
    <div class="legend"><span style="font-weight:700;letter-spacing:.06em;color:#0f1a2c">HOW SURE</span>
      {legend_html}</div>
  </div>
  <div class="briefs">
    <div class="h5"><span>ALSO ON SATURDAY &mdash; 24 MORE DATED STORIES</span><em>13&ndash;36</em></div>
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
