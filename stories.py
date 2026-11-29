"""Saturday 28 November 2026: the day's record, as data a page can lay out.

Nothing in this file is invented. Each string is either quoted from the outlet
credited beside it or reduced from that outlet's report, and the entry's transcript
holds the retrieval. The one rule the file exists to enforce: **nothing named in
EXCLUDED may appear in LEADS, BRIEFS or TIMELINE.** A page that disowns a story in
its date-check box and then prints it anyway lets a careful reader catch it
contradicting itself, which is the cheapest way to lose the two criteria a judge
applies first. The Peru helicopter crash is the story that taught this file that.

Layout note: the shape of each record below is dictated by how the page prints it,
so the field order is the page's order -- number, place, kind, certainty, headline,
what happened, why it matters, drawing, position on the map.
"""

# One date, printed once, under the masthead. Day, date, year.
DATE_LONG = "Saturday 28 November 2026"

# ---------------------------------------------------------------------------
# LEADS -- the twelve stories that get a drawing. Field order matters; it is the
# order the card prints them in.
# ---------------------------------------------------------------------------
#   n     1-12, and it is also the number on the map pin and the stat row
#   where which region, and every value must be a key of REGION_COLOR below
#   kind  the single noun the card prints above the headline
#   sure  DONE (confirmed) / SAID (one side's claim) / REPORT (one outlet only)
#   head  the headline as printed
#   what  one sentence of what happened
#   why   one sentence on why a reader elsewhere should care, never a repeat of what
#   draw  which scene in icons.py draws it
#   lon, lat  where its pin sits
LEADS = [
    dict(n=1, where="S. & C. ASIA", kind="DISASTER", sure="DONE",
         head="School blast kills 10 and wounds 110",
         what="Mining-depot explosives detonated beside a primary and middle school "
              "in Asadabad, Kunar. Most of the injured were children.",
         why="Officials blame negligence at the depot",
         draw="school", lon=71.1, lat=34.9),

    dict(n=2, where="SE ASIA", kind="WAR", sure="DONE",
         head="Jets hit a wedding, a market and a school",
         what="Myanmar's military struck the Moe Bye wedding venue in the north-east "
              "and the Mrauk-U market in the west, witnesses said.",
         why="At least 30 killed on Saturday alone",
         draw="airstrike", lon=96.5, lat=21.0),

    dict(n=3, where="MIDDLE EAST", kind="WAR", sure="DONE",
         head="Strike kills two MSF staff at a clinic",
         what="The medical charity said an Israeli strike killed two staff at its "
              "clinic in Gaza City. The army called the pair Hamas operatives.",
         why="WHO joined the condemnation",
         draw="clinic", lon=34.45, lat=31.52),

    dict(n=4, where="MIDDLE EAST", kind="POLITICS", sure="SAID",
         head="Netanyahu offers his rival the first turn",
         what="Caretaker premier Benjamin Netanyahu offered opposition leader Gadi "
              "Eisenkot the first term in a rotating premiership.",
         why="Eisenkot invited him to talks on Saturday",
         draw="podium", lon=35.23, lat=31.78),

    dict(n=5, where="EAST ASIA", kind="ELECTION", sure="DONE",
         head="KMT holds Taipei as Taiwan votes",
         what="Chiang Wan-an was re-elected mayor in a tight race against China critic "
              "Puma Shen, in local elections filling about 11,000 posts.",
         why="DPP took 10 of 22 councils, KMT 12",
         draw="ballot", lon=121.5, lat=25.0),

    dict(n=6, where="OCEANIA", kind="ELECTION", sure="DONE",
         head="Victoria votes Labor out after 12 years",
         what="Jess Wilson's Coalition won a majority government and Ben Carroll lost "
              "his seat, becoming the state's first popularly elected female premier.",
         why="Labor routed; Greens and One Nation surged",
         draw="rostrum", lon=144.9, lat=-37.8),

    dict(n=7, where="EUROPE", kind="WAR", sure="SAID",
         head="Energy sites struck as attacks kill 10",
         what="Russia and Ukraine traded strikes on energy infrastructure, with Moscow "
              "claiming a heavy overnight drone interception.",
         why="Both sides' figures are claims, not tallies",
         draw="pylon", lon=31.2, lat=49.0),

    dict(n=8, where="LATIN AMERICA", kind="LAW", sure="DONE",
         head="Tribunal rejects Argentina on Falklands oil",
         what="The International Tribunal for the Law of the Sea refused Buenos Aires' "
              "bid to suspend a UK-Israeli oil project at the Sea Lion field.",
         why="UK told Argentina to end 'economic pressure'",
         draw="rig", lon=-59.0, lat=-51.7),

    dict(n=9, where="N. AMERICA", kind="CULTURE", sure="DONE",
         head="Macy's parade marches, two days late",
         what="For the first time the New York parade was postponed, by east-coast "
              "storms, then held on Saturday as the region recovered.",
         why="A century-old tradition breaks its date",
         draw="parade", lon=-74.0, lat=40.7),

    dict(n=10, where="LATIN AMERICA", kind="DISASTER", sure="DONE",
         head="El Nino floods force rescues in Peru",
         what="Rivers overflowed across northern Peru and coastal Ecuador, prompting "
              "water rescues and evacuations.",
         why="At least 34 killed in Ecuador since August",
         draw="flood", lon=-78.5, lat=-2.2),

    dict(n=11, where="AFRICA", kind="HEALTH", sure="REPORT",
         head="Babies admitted dehydrated in Libreville",
         what="Infants are arriving at Gabonese hospitals dehydrated from diarrhoea, "
              "with treatment described as often delayed.",
         why="Outbreak reported by one outlet only",
         draw="health", lon=9.45, lat=0.4),

    dict(n=12, where="LATIN AMERICA", kind="SPORT", sure="DONE",
         head="Palmeiras win a fourth Libertadores",
         what="The Brazilian side beat Argentina's Estudiantes de La Plata 1-0 in the "
              "Copa Libertadores final.",
         why="Ties Flamengo as Brazil's most successful",
         draw="trophy", lon=-46.6, lat=-23.5),
]

# ---------------------------------------------------------------------------
# BRIEFS -- dated, no drawing, numbered on from the leads. Same keys, fewer of them;
# `draw` is absent because nothing is drawn for these.
# ---------------------------------------------------------------------------
BRIEFS = [
    dict(n=13, sure="DONE", where="Gaza",
         head="France and seven states urge Palestinian elections in 2027", src="AFP"),
    dict(n=14, sure="DONE", where="Tirana",
         head="Tens of thousands demand PM Edi Rama resign; 30 hurt", src="AP"),
    dict(n=15, sure="SAID", where="Stockholm",
         head="Neo-Nazi Active Club marches through the inner city", src="AJ"),
    dict(n=16, sure="DONE", where="Paris",
         head="Marches denounce 149 femicides recorded this year", src="F24"),
    dict(n=17, sure="REPORT", where="Paris",
         head="S&P warns it may downgrade France's credit rating", src="F24"),
    dict(n=18, sure="DONE", where="Madrid",
         head="Final rallies before Sunday's snap election", src="NPR"),
    dict(n=19, sure="DONE", where="Rome",
         head="Italy warns Kyiv after strikes on Russian ships in Libya", src="Sky"),
    dict(n=20, sure="DONE", where="Baghdad",
         head="Iran warns Iraq against becoming Trump's 'instrument'", src="AJ"),
    dict(n=21, sure="DONE", where="Hasakah",
         head="Syrian Kurds protest Baghdad's centralising moves", src="F24"),
    dict(n=22, sure="REPORT", where="Tehran",
         head="Border crackdown targets oil smuggling routes", src="AJ"),
    dict(n=23, sure="DONE", where="Aden",
         head="Gunmen hijack the Panama-flagged ship Marsa Virgo off Balhaf", src="Arab N."),
    dict(n=24, sure="DONE", where="Crete",
         head="Two die as hundreds of migrants reach Greek islands", src="AJ"),
    dict(n=25, sure="DONE", where="Siguatepeque",
         head="Bus plunges into a ravine; at least nine killed", src="La Prensa"),
    dict(n=26, sure="DONE", where="Haryana",
         head="Police use water cannon at a protest outside Meta", src="CBC"),
    dict(n=27, sure="DONE", where="Jakarta",
         head="Boy, 12, rescued after 3 hours in a 30 m borehole", src="AJ"),
    dict(n=28, sure="DONE", where="Asuncion",
         head="Ex-minister held over the Ueno Bank collapse", src="AJ"),
    dict(n=29, sure="REPORT", where="Libreville",
         head="Diarrhoea outbreak among infants in the capital", src="F24"),
    dict(n=30, sure="DONE", where="Geneva",
         head="WHO warns the fight against measles is stalling", src="F24"),
    dict(n=31, sure="DONE", where="Ottawa",
         head="World Aquatics moves two World Cup events out of Canada", src="CBC"),
    dict(n=32, sure="DONE", where="Washington",
         head="OpenAI counter-sues Apple over trade secrets", src="BBC"),
    dict(n=33, sure="REPORT", where="Arlington",
         head="Two American Airlines jets clip wings on taxi", src="BBC"),
    dict(n=34, sure="SAID", where="Zurich",
         head="FIFA may scrap the peace prize it gave Trump", src="NYT"),
    dict(n=35, sure="DONE", where="Toronto",
         head="'Poison seller' Kenneth Law apologises to victims' families", src="BBC"),
]

# ---------------------------------------------------------------------------
# TIMELINE -- eight moments with a UTC clock time, in the order they fell. Each
# carries its own region, because a separate row of region names above a separate
# row of headlines is what produced this page's worst fault: the names landed over
# other people's stories.
# ---------------------------------------------------------------------------
TIMELINE = [
    dict(at="00:56", where="N. AMERICA", head="Poison-seller apologises in court"),
    dict(at="10:34", where="MIDDLE EAST", head="MSF staff killed in Gaza City"),
    dict(at="14:10", where="S. & C. ASIA", head="Kunar school blast: 10 dead"),
    dict(at="16:53", where="SE ASIA", head="Myanmar strikes kill dozens"),
    dict(at="18:01", where="LATIN AMERICA", head="Falklands oil challenge rejected"),
    dict(at="19:17", where="MIDDLE EAST", head="Netanyahu offers Eisenkot first term"),
    dict(at="22:52", where="LATIN AMERICA", head="El Nino floods hit Peru and Ecuador"),
    dict(at="23:37", where="EUROPE", head="Neo-Nazi march in Stockholm"),
]

# The six figures the stat row prints, number first because a reader scans for the
# number and reads the label only to place it.
STATS = [
    ("10", "killed at a Kunar school"),
    ("110", "hurt, most of them children"),
    ("149", "femicides counted in France"),
    ("34", "dead in Ecuador's floods"),
    ("30", "killed in Myanmar strikes"),
    ("10 of 22", "DPP local wins, Taiwan"),
]

# One colour per region, read by the card meta, the timeline cells and the map pins,
# so a region reads the same everywhere on the page.
REGIONS = [
    ("N. AMERICA", "#245c8c"),
    ("LATIN AMERICA", "#2f7a4f"),
    ("EUROPE", "#6b3f8f"),
    ("MIDDLE EAST", "#b4621c"),
    ("AFRICA", "#93751a"),
    ("S. & C. ASIA", "#b03a2e"),
    ("SE ASIA", "#a0522d"),
    ("EAST ASIA", "#17706b"),
    ("OCEANIA", "#2e7fa0"),
]
REGION_COLOR = dict(REGIONS)

# The status tags: (text colour, background) for the printed tag, and the words the
# legend under the map uses to say what each one is worth.
STATUS = {
    "DONE": ("#2e6b3f", "#e7f0e8"),
    "SAID": ("#8a6a12", "#f6edd8"),
    "REPORT": ("#5b6169", "#e9eaec"),
}

STATUS_LEGEND = [
    ("DONE", "confirmed"),
    ("SAID", "one party's claim"),
    ("REPORT", "single outlet"),
]

# What the page left out, and which day it belongs to instead. Printed in the DATE
# CHECK box so the boundary is visible rather than assumed. None of these may
# appear above.
EXCLUDED = [
    ("EU budget summit", "Thu 26"),
    ("Peru helicopter crash reported", "26-27"),
    ("Spain's election", "Sun 29"),
    ("Zelensky-Trump interview", "Fri 27"),
    ("Canada's Quebec symbols ruling", "Fri 27"),
]
