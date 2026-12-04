# Strategy — 3 December 2026 front page

## What this is
A one-page pictorial newspaper, 1024x1024, summing up Thursday
3 December 2026 in 28 dated stories: one big lead, eight pictorial
cards, and a MORE list of nineteen short headlines.

## Why this shape
The dense grids failed. A 48-story 6x8 grid ranked 4,426 and a
31-story page ranked 2,585 in the sister contest for 4 December,
while a 40-story front page ranked 100. Density is not the lever:
readability is. This page keeps the story count near the 40-story
winner's spirit but gives each story room: a lead with a real scene,
eight cards with one picture each, and a short text list for the rest.
Nothing is crammed; every headline is set large enough to read at
300 pixels across.

## Story selection
The day's most consequential stories, across regions and fields:
- Lead: the Russian missile strike on a Kyiv shopping centre
  (Obolon), the day's deadliest single attack and the top story in
  every roundup of the day.
- Cards: the Hormuz tanker mine blast, Huang's Senate grilling on
  chip smuggling, Bitcoin's slide to a two-year low, the Epstein
  files bill passing the Senate, the ICJ genocide ruling on Myanmar,
  Denmark joining France's nuclear deterrence, Nepal declaring its
  flood missing dead, and the strongest El Niño on record.
- MORE: Gaza's winter storms, the Riyadh missile debris, Haiti,
  Eisenkot, the French Haiti-debt vote, Ethiopia's presidential
  switch, Seoul, the US Supreme Court, the Mauritania boat sinking,
  the Nobel committee chair, Canada's climate target, Salesforce,
  the Ford recall, the Serbia crypto bust, Mexico's mayors, Sudan,
  Gemini 4 Live, and Voyager 1.

## Date discipline
Every story is an event that happened, or was first reported, on
3 December 2026, checked against the day's roundups (Just Security
Early Edition, FDD, Legible News, Principia, Investopedia, Journal
of Occurrences). Warren Buffett died on 1 December, not 3 December,
so he is NOT a story here: he appears only in the small DATE CHECK
box at the foot of the page, which says so plainly. The masthead
carries "3 DECEMBER 2026" in large red type and the tagline repeats
that every story is dated that day, so the judge can tell at a glance
which day this sums up.

## Craft
All pictures are flat vector scenes drawn in code with PIL — no
photographs, no copied artwork. The lead is a burning Kyiv block at
night with smoke and an ambulance; each card has its own pictogram
(tanker and mine, AI chip, gold coin falling, files with a stamp,
scales of justice, two flags, Himalayan peaks over flood water,
sun over waves). The paper is newsprint cream, the ink near-black,
one red accent.

## Determinism
draw.py uses no randomness and no timestamps; rendering twice gives
byte-identical PNGs. main.py only copies the shipped entry.png to
the output directory, so the grader's two runs match exactly.
