# Cinderbane gloves

Bron: https://runescape.wiki/w/Cinderbane_gloves (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37257019 · 2026-11-13
Categorieën: Gloves, Adventurer's Log items, Announced items

{{Redirect|Cinder|the experience-boosting item|cinder core}}
{{Otheruses|def=no|the character in Postbag from the Hedge|Cinders (parrot)}}
{{HasCalculator|Calculator:Combat/Poison}}
{{Infobox Item
|version1 = new
|version2 = used
|version3 = broken
|name1 = Cinderbane gloves
|name2 = Cinderbane gloves
|name3 = Cinderbane gloves (broken)
|image = 
|image2 = 
|image3 = 
|release = 25 September 2017
|update = The Lost Grove
|members = Yes
|quest = No
|tradeable = Yes
|tradeable2 = No
|tradeable3 = No
|stacksinbank = No
|gimstorage1 = Yes
|gimstorage2 = Yes
|gimstorage3 = No
|stacksinbank1 = 
|equipable = Yes
|equipable3 = No
|stackable = No
|disassembly = Yes
|noteable1 = Yes
|options = Wear, Check charges, Use, Drop, Examine
|options3 = Use, Drop, Examine
|options_equipped = Remove, Check charges, Examine
|options_bank = Wear
|options_bank3 = None
|value = 50000
|value3 = 80000
|destroy = Drop
|kept = reclaimable
|exchange1 = gemw
|examine = Gloves imbued with mushrooms from the lost grove. Used to apply a burning poison to enemies.
|weight = 0.226
|weight3 = 0.453
|configname1 = nature_beings_gloves
|id1 = 41106
|configname2 = nature_beings_gloves_used
|id2 = 41108
|configname3 = nature_beings_gloves_broken
|id3 = 41109
}}
{{Synced switch
|version1 = 
|version2 = 
|version3 = 
}}
Cinderbane gloves are hybrid power gloves that can be obtained as a drop from Lost Grove creatures and Solak. They are tier 85 hybrid armour, with tier 70 armour and damage bonus. They additionally have a passive effect that applies weapon poison with a {{Frac|1|8}}{{CiteGeneral|url=https://imgur.com/Z7ja6gK|title=Message in #misc-theorycrafting of PvME server|author=Mod Sponge|date=12 November 2019|accessdate=15 September 2021|publisher=Discord|archiveurl=https://reldo.runescape.wiki/i/103595|archivedate=26 February 2023|quote=Poison chance is 1/8 iirc, think I updated the poison potion tooltips when I made laniakea's.}} (12.5%) chance per hit to targets (including multi-target abilities like Ricochet, as well as those hit by the dwarf multicannon and variants) while worn and increases the base poison damage coefficient, stacking with kwuarm incense sticks and weapon poison.{{CiteReddit|author=Mod Maylea|title=Monday Update Feedback - 25 March|date=26 March 2019|url=https://www.reddit.com/r/runescape/comments/b5ajlv/monday_update_feedback_25_march/ejeujeb/|archiveurl=https://reldo.runescape.wiki/i/103473|archivedate=24 May 2021|quote=You start with the damage of weapon poison. Better poison uses a coefficient to scale the damage up. That damage is the value Kwuarm incense uses to calculate its boost. Cinderbane gloves add to the scaling coefficient before the the final damage is calculated and the Kwuarm boost added.}}{{CiteGeneral|url=https://imgur.com/LseCyNx|title=Message in #ranch-out-of-time channel of official RuneScape Discord server|author=Mod Breezy|date=12 November 2019|accessdate=5 November 2020|publisher=Discord|archiveurl=https://reldo.runescape.wiki/i/107831|archivedate=26 February 2023|quote=Yeah they affect base poison damage too so the "scalar" in code is like; tier 1 poison - 50; tier 2 - 100; tier 3 - 150; tier 4 - 200; tier 5 - 250; the current highest is weapon poison++ at tier 3 PLUS cinders = tier 4; with the update, wep pois+++will allow it to go to tier 5 with Cinders.}} This effect does not apply to poison-immune targets.

If the target is already poisoned, the gloves add a {{Frac|1|8}} (12.5%) chance for poison hits to refresh the poison effect and deal an extra hit. This extra hit can do the same and so on, potentially causing a chain of rapid poison hits.

These gloves have slightly better stats than atrocious rogue gloves with the poisoning effect, but are degradable and lack the latter's life point bonus.

{{Degrades|type=broken|charges=60000|cost=300000}} Attempting to wear the fully repaired gloves produces a confirmation prompt warning about them changing into an untradeable variant.

==Combat stats==
{{Infobox Bonuses
|requirements = {{sc|defence|85}}
|class = hybrid
|slot = hands
|tier = 85
|armourTier = 70
|armourDamageTier = 70
|type = Power hybrid
|degrades = 60000
|repair_cost = 3000000
|armour = 74.3
|strength = 10.9
|ranged = 10.9
|magic = 10.9
|necromancy = 10.9
|image = Cinderbane gloves equipped.png
}}

==Poison effect==
{{See also|Poison#Weapon poison|Category:Poison-susceptible monsters}}
Cinderbane gloves have a passive effect that greatly improves the chance for weapon poison hits and increases the tier of the poison used. This effect only works on monsters that are susceptible to poison damage.

The poison effects of the cinderbane gloves are:
* {{Frac|1|8}} (12.5%) chance to apply tier 2 poison on hit.
* If used with another source of poison, they increase the tier of poison by 1.
* If the target is already poisoned, reapplying poison will deal an additional poison hit and refresh the poison effect.
** This additional hit can itself reapply the poison, causing an additional poison hit, so an additional poison hit can be expected to happen <math>\textstyle{\sum_{n=1}^\infty} 1/8^n = 1/7</math> of the time on average.
* If cinderbane gloves do not activate within 16 ticks{{Clarify|Within 16 game ticks from what? There must be further conditions as well, as letting enemies attack you for 9.6 seconds does not trigger poison.}}, the player gets a guaranteed poison activation. This happens rather rarely.

===Damage estimates===
The following bleeds assume use with weapon poison+++, while other hit-increasing effects such as Deflect Curses, god books, or armour spikes, do not apply. Assuming 2,158 ability damage, the poison damage is <math>39% \times 2{,}158 \approx 842</math> per activation.

Different combat styles yield different amount of poisonable hits per minute, so the player's damage per minute will increase by the following values, considering that cinderbane gloves' effect happens {{Frac|1|7}} of the time on average:
* With ranged, approximately 105 poisonable hits occur per minute for approximately <math>1/7 \times 105 \times 842 = 12{,}630</math> extra damage.
* With magic, approximately 82 poisonable hits occur per minute for approximately <math>1/7 \times 82 \times 842 \approx 9{,}863</math> extra damage.
* With melee, approximately 100 poisonable hits occur per minute for approximately <math>1/7 \times 100 \times 842 \approx 12{,}029</math> extra damage.

Approximately another 1,000 damage should be added to these values to account for the 16-tick poison activations.

==Synergies==
Cinderbane gloves synergise very well with anything that can increase poison damage or add extra hits per minute. The extra hits per minute each provide a chance for the cinderbane gloves' effect to activate. This can lead to things that otherwise do very minimal damage having a very noticeable impact on the player's damage output.

===Synergies because they increase hits per minute===
{| class="wikitable sortable"
|-
! Item !! Effect !! Approximate increase in hits per minute
|-
| Wyvern crossbow|| The passive adds additional small poison hits || 35
|-
| Dwarf multicannon, Oldak coil, and kinetic cyclone || Automatically fires at nearby enemies || 12–150 depending upon how many targets
|-
| Armour spikes (alloy and primal) || Adds a hit every time you get hit in melee distance || 20–33 each target
|-
| Splintering Arrows puncture damage || Small additional hits applied after using an ability ||
|-
| Deflect Curses || Reflects damage back to your target || 12–20
|-
| Illuminated god book || || 3–15 Some god books hit more than others
|-
| Eldritch crossbow special attack || Turns Soul Split healing into damage hit splats || 15–100, varying significantly depending upon rotation
|-
| Bleed abilities || || Variable
|-
| Reflecting blood essence || || 
|-
| Abyssal scourge and abyssal armour spikes (alloy and primal) || Abyssal Parasite hits every 1.8 seconds || 33 each target affected
|}

===Synergies because they increase poison damage===
{| class="wikitable sortable"
|-
! Item !! Effect !! Approximate poison damage increase
|-
| Laniakea's Spear || Increases the chance of inflicting poison by 5% and increases poison damage dealt by 5% || 56%
|-
| Sophanem Slayer Dungeon corruption || Increases all damage dealt and received by 25% || 25%
|-
| Vulnerability || Increases all damage by 10% || 10%
|-
| Kwuarm incense sticks || 2.5% extra poison damage per stack (maximum of 4 stacks) || 2.5–10%
|}

==Usage with boss encounters==
===Bosses susceptible to poison===
The following bosses can be poisoned and can therefore receive increased poison damage from cinderbane gloves' effect.

* All bosses within the TzHaar Fight Cave and Fight Kiln:
** TzTok-Jad
** TokHaar-Jad
** Har-Aken
* Some Elder God Wars Dungeon bosses:
** Arch-Glacor
** Kerapac, the bound
* Some Heart of Gielinor bosses:
** Gregorovic
** Helwyr
** Telos, the Warden
* The Rex Matriarchs:
** Orikalka
** Rathis
** Pthentraken
* All bosses within The Shadow Reef:
** Crassian Leviathan
** Taraket the Necromancer
** The Ambassador
* All bosses within the Dragonkin Laboratory:
** Astellarn
** Verak Lith
** Black stone dragon
* Some bosses within the Temple of Aminishi:
** Masuta the Ascended
** The Sanctum Guardian
* All Barrows Brothers (regular Barrows only):
** Ahrim the Blighted
** Akrisae the Doomed
** Dharok the Wretched
** Guthan the Infested
** Karil the Tainted
** Linza the Disgraced
** Torag the Corrupted
** Verac the Defiled
* All three Dagannoth Kings:
** Dagannoth Supreme
** Dagannoth Rex
** Dagannoth Prime
* Miscellaneous bosses:
** Giant mole
** Kalphite King
** Kalphite Queen
** King Black Dragon
** The Magister
** Solak and Erethdor
** Chaos Elemental
** Corporeal Beast
** Hermod, the Spirit of War
** Ivar, King of Bones

===Bosses immune to poison===
The following bosses can't be poisoned and therefore are immune to the cinderbane gloves' effect.

* Amascut, the Devourer
* Araxxor and Araxxi
* All brothers in Barrows: Rise of the Six
* Beastmaster Durzag
* Flesh-hatcher Mhekarnahz
* All bosses within the God Wars Dungeon:
** Commander Zilyana
** K'ril Tsutsaroth
** Kree'arra
** General Graardor
** Nex
** Nex, Angel of Death
* Legiones
* Osseous
* Queen Black Dragon
* Raksha, the Shadow Colossus
* Rasial, the First Necromancer
* All bosses within the Sanctum of Rebirth:
** Vermyx, Brood Mother
** Kezalam, the Wanderer
** Nakatra, Devourer Eternal
* Seiryu the Azure Serpent
* Silverquill, the Dreadhog
* Twin Furies
* TzKal-Zuk
* Vindicta and Gorvek
* Vorago
* Yakamaru
* Zamorak, Lord of Chaos
* Zemouregal & Vorkath

==Drop sources==
{{Drop sources|Cinderbane gloves}}
The drop rate for all three Lost Grove Slayer creatures is 1/1,500 while on a Slayer assignment for them, and 1/5,000 off-task.{{CiteTwitter|author=Mod Timbo|url=https://twitter.com/JagexTimbo/status/963839985848864770|quote=1/1,500 on task, 1/5,000 off-task.|date=14 February 2018|archiveurl=https://reldo.runescape.wiki/i/98707|archivedate=22 October 2020}}

==Repair cost==
{{Repair cost|300000}}

==Usage cost==
{{Usage Cost Combat Charge
|charges = 60000
|method1desc = Character capable of repairing equipment, armour stand, whetstone
|method1item1 = Coins
|method1qty1 = 300000
|method1smithing = true
}}

==Comparison with other gloves==
{{Main|Comparison of high-level combat gloves}}

==Disassembly==
{{Disassembly
|level = 85
|category = hybrid gloves
|special = 
|alwaysgivesaspecialmaterial = 
}}

==Transcript==
{{Hastranscript|item}}

==Update history==
{{UH|
* {{UL|type=update|update=Combat Style Refinements & March Marketplace Drop|date=9 March 2026}}
** Equipment damage values made consistent with their tier over all equipment
*** Damage bonuses: 11.0 → 10.9

* {{UL|type=update|update=New Skill: Necromancy - This Week In RuneScape|date=7 August 2023}}
** Given a 11.0 Necromancy damage bonus.

* {{UL|type=patch|update=This Week In RuneScape: The Croesus Front|date=27 September 2021}}
** The Cinderbane Gloves now correctly apply their Poison effect.

* {{UL|type=patch|update=Patch Notes (20 January 2020)|date=20 January 2020}}
** Can no longer equip broken Cinderbane gloves from the bank.
** Used Cinderbane gloves will now drop in PvP.

* {{UL|type=patch|update=Patch Notes (16 December 2019)|date=16 December 2019}}
** Using Cinderbanes with Weapon Poison+++ applied will now correctly scale the poison damage above Weapon Poison++.

* {{UL|type=hotfix|date=11 December 2019}}
** Weapon poison +++ now correctly stacks to Tier 5 poison with the addition of Cinderbane gloves.{{CiteTwitter|author=Mod Ramen|date=11 December 2019|url=https://twitter.com/jagexramen/status/1204724803292323840|archiveurl=https://reldo.runescape.wiki/i/104470|archivedate=22 October 2020|quote=This is now hotfixed and working as intended. Weapon poison +++ now correctly stacks to Tier 5 poison with the addition of Cinderbane gloves.}}

* {{UL|type=patch|update=Patch Notes (28 May 2019)|date=28 May 2019}}
** Various items that hold charge like the Amulet of Souls and Cinderbane gloves, will no longer give you the 5% degrade warning when they hit 43%.

* {{UL|type=patch|update=Patch Notes (9 April 2018)|date=9 April 2018}}
** Cinderbane glove drops now show up on the Runemetrics activity page.

* {{UL|type=update|update=The Lost Grove|date=25 September 2017}}
** Added to game.
}}

==Trivia==
* Cinderbane gloves use a recoloured model of Samid's gloves.
* There was a bug where using cinderbane gloves could apply poison damage to fonts in the fifth phase of Telos, the Warden, potentially destroying them for the rest of the fight and making it impossible to use them to defend against his instant kill attack. This bug has since been fixed.

==References==
{{Reflist}}

{{Hybrid gloves}}
{{The Lost Grove}}
