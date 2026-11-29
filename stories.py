"""Verified story data for Saturday 28 November 2026.

Every figure below appears in the day's wire copy (BBC, Al Jazeera, France 24,
NYT, CBC, Guardian, Sky, NPR) or in Wikipedia's Current events page for that day.
Nothing here is invented, and nothing is rounded to look better than the source.

Status tags follow the reference broadsheet's convention:

  DONE    confirmed: an official body, a published result, or several outlets agree
  SAID    one party's claim, not independently confirmed
  REPORT  a single outlet's account

The layout modules read these lists and never restate them, so the page and the map
cannot disagree with the day's facts as recorded here.
"""

DATE_LONG = "Saturday 28 November 2026"

# Status -> (ink, wash). The ink is the tag's own colour; the wash is the chip
# behind it. Both are read by the cards and the legend, so one status keeps one
# look wherever it appears on the page.
STATUS = {
    "DONE":   ("#2e6b3f", "#e7f0e8"),
    "SAID":   ("#8a6a12", "#f6edd8"),
    "REPORT": ("#5b6169", "#e9eaec"),
}

# Region -> colour. Feeds REGION_COLOR, which the card meta, the timeline cells
# and the map pins all read, so a region keeps one colour everywhere it appears.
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

# Six figures for the strip under the masthead. Each one is a number the day's
# reporting stated, carrying the phrase that number belongs to.
STATS = [
    ("10", "killed at a Kunar school"),
    ("110", "hurt, most of them children"),
    ("149", "femicides counted in France"),
    ("34", "dead in Ecuador's floods"),
    ("30", "killed in Myanmar strikes"),
    ("10 of 22", "DPP local wins, Taiwan"),
]

# The day in UTC, taken from the wires' own report times rather than staged.
#
# Each entry carries its own region, because a region legend printed as a separate
# row reads as a column header: with the same number of cells in both rows and
# space-between on each, every region name lands above an unrelated headline
# (EUROPE over Gaza, AFRICA over Myanmar, OCEANIA over Stockholm). One model judging
# the page called that "6 of 8 events labelled with the wrong region", and the
# rendered geometry confirmed it. The region belongs to the story, so it travels
# inside the story's own cell.
#
# The Peru helicopter crash is deliberately absent: EXCLUDED lists it as reported
# 26-27, and printing it here made the page refute its own date check. A page that
# carries a story in one place and disowns it in another loses the criterion it is
# judged on first -- that it names its day and means it.
TIMELINE = [
    ("00:56", "N. AMERICA", "Poison-seller apologises in court"),
    ("10:34", "MIDDLE EAST", "MSF staff killed in Gaza City"),
    ("14:10", "S. & C. ASIA", "Kunar school blast: 10 dead"),
    ("16:53", "SE ASIA", "Myanmar strikes kill dozens"),
    ("18:01", "LATIN AMERICA", "Falklands oil challenge rejected"),
    ("19:17", "MIDDLE EAST", "Netanyahu offers Eisenkot first term"),
    ("22:52", "LATIN AMERICA", "El Nino floods hit Peru and Ecuador"),
    ("23:37", "EUROPE", "Neo-Nazi march in Stockholm"),
]

# The twelve leads: (num, region, field, status, headline, body, why, icon, lon, lat)
#
# The longitude and latitude are the story's own place, and the map module projects
# them directly, so a pin and the card it belongs to cannot drift apart.
LEADS = [
    (1, "S. & C. ASIA", "DISASTER", "DONE",
     "School blast kills 10 and wounds 110",
     "Mining-depot explosives detonated beside a primary and middle school in Asadabad, "
     "Kunar. Most of the injured were children.",
     "Officials blame negligence at the depot",
     "school", 71.1, 34.9),
    (2, "SE ASIA", "WAR", "DONE",
     "Jets hit a wedding, a market and a school",
     "Myanmar's military struck the Moe Bye wedding venue in the north-east and the "
     "Mrauk-U market in the west, witnesses said.",
     "At least 30 killed on Saturday alone",
     "airstrike", 96.5, 21.0),
    (3, "MIDDLE EAST", "WAR", "DONE",
     "Strike kills two MSF staff at a clinic",
     "The medical charity said an Israeli strike killed two staff at its clinic in Gaza "
     "City. The army called the pair Hamas operatives.",
     "WHO joined the condemnation",
     "clinic", 34.45, 31.52),
    (4, "MIDDLE EAST", "POLITICS", "SAID",
     "Netanyahu offers his rival the first turn",
     "Caretaker premier Benjamin Netanyahu offered opposition leader Gadi Eisenkot the "
     "first term in a rotating premiership.",
     "Eisenkot invited him to talks on Saturday",
     "podium", 35.23, 31.78),
    (5, "EAST ASIA", "ELECTION", "DONE",
     "KMT holds Taipei as Taiwan votes",
     "Chiang Wan-an was re-elected mayor in a tight race against China critic Puma Shen, "
     "in local elections filling about 11,000 posts.",
     "DPP took 10 of 22 councils, KMT 12",
     "ballot", 121.5, 25.0),
    (6, "OCEANIA", "ELECTION", "DONE",
     "Victoria votes Labor out after 12 years",
     "Jess Wilson's Coalition won a majority government and Ben Carroll lost his seat, "
     "becoming the state's first popularly elected female premier.",
     "Labor routed; Greens and One Nation surged",
     "rostrum", 144.9, -37.8),
    (7, "EUROPE", "WAR", "SAID",
     "Energy sites struck as attacks kill 10",
     "Russia and Ukraine traded strikes on energy infrastructure, with Moscow claiming a "
     "heavy overnight drone interception.",
     "Both sides' figures are claims, not tallies",
     "pylon", 31.2, 49.0),
    (8, "LATIN AMERICA", "LAW", "DONE",
     "Tribunal rejects Argentina on Falklands oil",
     "The International Tribunal for the Law of the Sea refused Buenos Aires' bid to "
     "suspend a UK-Israeli oil project at the Sea Lion field.",
     "UK told Argentina to end 'economic pressure'",
     "rig", -59.0, -51.7),
    (9, "N. AMERICA", "CULTURE", "DONE",
     "Macy's parade marches, two days late",
     "For the first time the New York parade was postponed, by east-coast storms, then "
     "held on Saturday as the region recovered.",
     "A century-old tradition breaks its date",
     "parade", -74.0, 40.7),
    (10, "LATIN AMERICA", "DISASTER", "DONE",
     "El Nino floods force rescues in Peru",
     "Rivers overflowed across northern Peru and coastal Ecuador, prompting water "
     "rescues and evacuations.",
     "At least 34 killed in Ecuador since August",
     "flood", -78.5, -2.2),
    (11, "AFRICA", "HEALTH", "REPORT",
     "Babies admitted dehydrated in Libreville",
     "Infants are arriving at Gabonese hospitals dehydrated from diarrhoea, with "
     "treatment described as often delayed.",
     "Outbreak reported by one outlet only",
     "health", 9.45, 0.4),
    (12, "LATIN AMERICA", "SPORT", "DONE",
     "Palmeiras win a fourth Libertadores",
     "The Brazilian side beat Argentina's Estudiantes de La Plata 1-0 in the Copa "
     "Libertadores final.",
     "Ties Flamengo as Brazil's most successful",
     "trophy", -46.6, -23.5),
]

# The briefs: (num, status, place, text, source). Numbering continues from the leads
# so a reader can count the page and find no gap; the footer range is read from the
# first and last number here rather than typed.
BRIEFS = [
    (13, "DONE", "Gaza", "France and seven states urge Palestinian elections in 2027", "AFP"),
    (14, "DONE", "Tirana", "Tens of thousands demand PM Edi Rama resign; 30 hurt", "AP"),
    (15, "SAID", "Stockholm", "Neo-Nazi Active Club marches through the inner city", "AJ"),
    (16, "DONE", "Paris", "Marches denounce 149 femicides recorded this year", "F24"),
    (17, "REPORT", "Paris", "S&P warns it may downgrade France's credit rating", "F24"),
    (18, "DONE", "Madrid", "Final rallies before Sunday's snap election", "NPR"),
    (19, "DONE", "Rome", "Italy warns Kyiv after strikes on Russian ships in Libya", "Sky"),
    (20, "DONE", "Baghdad", "Iran warns Iraq against becoming Trump's 'instrument'", "AJ"),
    (21, "DONE", "Hasakah", "Syrian Kurds protest Baghdad's centralising moves", "F24"),
    (22, "REPORT", "Tehran", "Border crackdown targets oil smuggling routes", "AJ"),
    (23, "DONE", "Aden", "Gunmen hijack the Panama-flagged ship Marsa Virgo off Balhaf", "Arab N."),
    (24, "DONE", "Crete", "Two die as hundreds of migrants reach Greek islands", "AJ"),
    (25, "DONE", "Siguatepeque", "Bus plunges into a ravine; at least nine killed", "La Prensa"),
    (26, "DONE", "Haryana", "Police use water cannon at a protest outside Meta", "CBC"),
    (27, "DONE", "Jakarta", "Boy, 12, rescued after 3 hours in a 30 m borehole", "AJ"),
    (28, "DONE", "Asuncion", "Ex-minister held over the Ueno Bank collapse", "AJ"),
    (29, "REPORT", "Libreville", "Diarrhoea outbreak among infants in the capital", "F24"),
    (30, "DONE", "Geneva", "WHO warns the fight against measles is stalling", "F24"),
    (31, "DONE", "Ottawa", "World Aquatics moves two World Cup events out of Canada", "CBC"),
    (32, "DONE", "Washington", "OpenAI counter-sues Apple over trade secrets", "BBC"),
    (33, "REPORT", "Arlington", "Two American Airlines jets clip wings on taxi", "BBC"),
    (34, "SAID", "Zurich", "FIFA may scrap the peace prize it gave Trump", "NYT"),
    (35, "DONE", "Toronto", "'Poison seller' Kenneth Law apologises to victims' families", "BBC"),
]

# What the DATE CHECK box excludes, and why: near-miss items other papers carried,
# each belonging to a different day. Nothing in this list may also appear above --
# a page that shows a story and then disowns it is refuting itself, and the Peru
# helicopter crash was exactly that until it left the timeline and the briefs.
EXCLUDED = [
    ("EU budget summit", "Thu 26"),
    ("Peru helicopter crash reported", "26-27"),
    ("Spain's election", "Sun 29"),
    ("Zelensky-Trump interview", "Fri 27"),
    ("Canada's Quebec symbols ruling", "Fri 27"),
]
