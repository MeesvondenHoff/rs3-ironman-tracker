# Screening

Bron: https://runescape.wiki/w/Screening (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37136605 · 2026-08-03

In Archaeology, screening or sifting is the process of separating materials and artefacts from soil samples obtained by excavating at dig sites. The screening station at the Archaeology Campus is the only area where this can be done freely, though soil can also be screened anywhere using the Sift Soil spell.

==Mechanics==

While screening soil, players have a chance to receive materials from excavation hotspots for the soil type, scaling with Archaeology level (see formula below),{{CiteReddit|url=https://www.reddit.com/r/runescape/comments/fsa2xd/archaeology_i_would_like_to_buy_an_upgrade_which/fm0u75f|title=Archaeology: I would like to buy an upgrade which makes screening soil more worthwhile|quote=At the early levels the chance is indeed low, however the chance of receiving a material from soil increases as you level up.|author=Mod Ryan|time=31 March 2020|archiveurl=http://archive.vn/jjDsy|archivedate=12 June 2020}} along with a 1/1,000 chance to receive artefacts from the same area as the soil type.{{CiteReddit|url=https://www.reddit.com/r/runescape/comments/jfo3aw/anachronia_sift_soil_op/g9mpi2a/|title=Anachronia sift soil OP?|quote=More likely just a run of good luck. Not everything has to be a spaghetti bug. The chance for an artefact is 1/1k, so that's just over 2x average. I don't know everything about Sift Soil, so it might boost artefact chance (doubt it, but it might). There'll be someone else out there going dry on artefacts for 5k soil. Regardless, we'll do our due diligence and check to be certain.|author=Mod Rowley|date=22 October 2020|archiveurl=https://reldo.runescape.wiki/i/102948|archivedate=22 October 2020}}

Players may screen soil through several methods:

* The screening station at the Archaeology Campus
* The Sift Soil spell, which screens soil one tick faster than at the screening station and can be used anywhere
* The auto-screener v1.080, which can be carried while excavating to automatically screen soil as it is gathered. However, the actual function of the auto-screener is more akin to replacing any soil gathered with a material from the same excavation location (e.g. the auto-screener at war table debris will only generate vellum, white oak, tyrian purple, or ancient vis, and not any of the other materials that ancient gravel can usually generate). The auto-screener also will not generate artefacts from soil.
* The Jackalope summoning familiar will store any gathered soil while active, passively sifting it and turning it into appropriate materials at a fixed 33% chance per soil sifted. It has a storage capacity of 30 items, while the Archaeological soil box holds between 50 to 500 depending on Archaeology Guild level. Unlike the auto-screener, the Jackalope can generate artefacts in addition to typical materials gained from the respective soil. Level 30 Summoning is required to summon the Jackalope familiar.

When screening, it is recommended to fill up the archaeological soil box with soil, as soil in the box is also screened and up to 100 heaps of soil can be screened at a time (or until the backpack is filled with materials).

Experience from screening is initially 1 experience per heap of soil, and is increased at Archaeology levels 38 (3 experience), 71 (5 experience), 93 (12 experience), and 111 (20 experience). Screening takes 3 ticks per item, equivalent to three minutes per 100 heaps of soil. The master archaeologist's outfit and the Sift Soil spell individually reduce the ticks by one to 2 ticks. When used together their effects stack, further reducing the time needed to screen soil down to 1 tick.

===Calculator===
{{Archaeology soil calculator}}

===Formula===
Soil screening mechanics are as follows:

# First, <code>stat_random</code> is calculated by the formula <math>\textrm{stat\_random} = m \times \operatorname{floor}\left(low + (level-1) \times (high-low)/98\right)</math>, where
#* <math>low</math> is 31
#* <math>high</math> is determined by Archaeology level (including boosts):
#** Levels up to 37 (inclusive) use 75
#** Levels 38 to 70 (inclusive) use 88
#** Levels 71 to 92 (inclusive) use 105
#** Levels 93 to 110 (inclusive) use 140
#** Levels 111+ (inclusive) use 194
#* <math>m</math> is 10,000, unless the master archaeologist's outfit is worn, in which case it is 10,700.
# A random integer is generated from 0 (inclusive) to 2550000 (exclusive). If the <code>stat_random</code> value is less than the random integer value, you get nothing and the rest of the process is skipped.
# A list is generated of all available excavation hotspots for this soil and your Archaeology level.
# A 1/1000 roll is performed. If successful, you receive an artefact:
## Using the list of available hotspots, randomly choose one of the hotspots (equal chance) then randomly choose one of the artefacts that hotspot gives (equal chance)
## Give that artefact and end (no material received).
# If failed, you get a material:
## Using the list of available hotspots, randomly choose one of the hotspots (equal chance) then randomly choose one of the materials that hotspot gives (using the material weights of that spot)
## Give that material.

The auto-screener v1.080 uses the same system, but does not roll for artefacts and does not roll hotspots (only using the current hotspot's material chances).

==List of soil types==
{{Soil types}}

==Update history==
{{UH|
* {{UL|type=patch|update=This Week In RuneScape - 26/10/20#Patch Notes|date=26 October 2020}}
** Artefacts from 'Desperate Measures' will no longer appear when screening soil.

* {{UL|type=ninja|update=This Week In RuneScape - 21/09/20#Patch Notes|date=21 September 2020}}
** A new spell has been added to the Lunar Spellbook: Sift Soil: Screens all of the targeted type of archaeological soil from the backpack and Soil Box (no Screening Station required).

* {{UL|type=update|update=Game Update: The New Skill Archaeology is here!|date=30 March 2020}}
** Added to game.
}}

==References==
{{reflist}}

{{Archaeology}}
