# Crystal Rain

Bron: https://runescape.wiki/w/Crystal_Rain (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37283859 · 2026-11-19

<onlyinclude>{{HasCalculator|Calculator:Combat/Crystal Rain}}
<noinclude>{{Infobox Weapon Special Attack
|name = Crystal Rain
|image = 
|release = 27 June 2016
|update = Telos – RuneScape's Toughest Boss - Manticore Weapons - Telos Contest
|members = Yes
|style = Ranged
|target = Multi
|adrenaline = -30
|weapon = Seren godbow
|description = Launch 5 pairs of crystal arrows into the air.
* 125-155%  Ranged damage per hit.
* Up to 5 hits.
* Each pair of arrows will land randomly within 2 tiles of the target's centre.
|damage = 140% per hit (max 700%)
|cooldown = 30
|buff = 
|sfx = Crystal Rain.ogg
|anim = Crystal Rain.gif
}}</noinclude>
Crystal Rain is the special attack of the Seren godbow. It costs 30% adrenaline and launches five arrows into the air. The first arrow always lands on the target's centre, while the remaining four randomly land in a 5x5 area around the target's centre.

The first arrow always has an opportunity to land; the others may not have this opportunity as they need to land on a game square occupied by an enemy. Each arrow that lands on a target deals 125-155% ability damage.

If the attack is successful, there is a 30 second cooldown before it may be used again. If the attack misses due to damage potential below 1%, then the arrows will not fall, but no cooldown penalty is incurred, allowing the player to use the special attack again.

Using the special attack against an NPC which takes up a lot of game squares will increase the likelihood that multiple arrows will hit, potentially dealing extremely high damage. The determination of the number of hits a monster receives is described as follows:
* If the special attack hits, the first arrow will always land on the center square of the target. 
* Then, the remaining four arrows will be determined where they land.
* A 5x5 area centred at the first arrow is where the remaining four arrows will be chosen. 
* Random squares are chosen from this area, without duplicates, until there are four arrows, or when it fails to find a non-duplicate ten times. 
* Each square that an arrow lands on will damage one enemy on that square.
Since the initial shot of Crystal Rain always targets the centre of the target, a 5x5 enemy (or larger) will always be hit by all 5 arrows.

If multiple targets overlap on a given tile and an arrow from the special attack lands on that tile, only one target will be affected. The affected target may or may not be the primary target. The priority system for determining the affected target is unknown.

===Expected number of arrows to land based on target size===
The probability of a certain number of arrows landing given the monster size is shown in the table below.
{| class="wikitable" style="text-align:center;"
|+ Probability of number of arrows that land based on size of NPC
! 
! colspan="11" | NPC Size in squares
|-
! Arrows that land !! 1x1 !! 2x2 !! 3x3 !! 4x4 !! 5x5+
|-
|1
|100.0%
|{{#expr:(18*19*20*21)/(21*22*23*24)*100 round 1}}%
|{{#expr:(13*14*15*16)/(21*22*23*24)*100 round 1}}%
|{{#expr:(6*7*8*9)/(21*22*23*24)*100 round 1}}%
|{{NA|0.0%}}
|-
|2
|{{NA|0.0%}}
|{{#expr:4*(3*19*20*21)/(21*22*23*24)*100 round 1}}%
|{{#expr:4*(8*14*15*16)/(21*22*23*24)*100 round 1}}%
|{{#expr:4*(15*7*8*9)/(21*22*23*24)*100 round 1}}%
|{{NA|0.0%}}
|-
|3
|{{NA|0.0%}}
|{{#expr:6*(2*3*20*21)/(21*22*23*24)*100 round 1}}%
|{{#expr:6*(7*8*15*16)/(21*22*23*24)*100 round 1}}%
|{{#expr:6*(14*15*8*9)/(21*22*23*24)*100 round 1}}%
|{{NA|0.0%}}
|-
|4
|{{NA|0.0%}}
|{{#expr:4*(1*2*3*21)/(21*22*23*24)*100 round 1}}%
|{{#expr:4*(6*7*8*16)/(21*22*23*24)*100 round 1}}%
|{{#expr:4*(13*14*15*9)/(21*22*23*24)*100 round 1}}%
|{{NA|0.0%}}
|-
|5
|{{NA|0.0%}}
|{{NA|0.0%}}
|{{#expr:(5*6*7*8)/(21*22*23*24)*100 round 1}}%
|{{#expr:(12*13*14*15)/(21*22*23*24)*100 round 1}}%
|100.0%
|-
!
!
!
!
!
!
|-
|Expected number of arrows
|{{#vardefine:1x1|{{#expr:1+4*(1^2-1)/24}}}}{{#expr:{{#var:1x1}} round 2}}
|{{#vardefine:2x2|{{#expr:1+4*(2^2-1)/24}}}}{{#expr:{{#var:2x2}} round 2}}
|{{#vardefine:3x3|{{#expr:1+4*(3^2-1)/24}}}}{{#expr:{{#var:3x3}} round 2}}
|{{#vardefine:4x4|{{#expr:1+4*(4^2-1)/24}}}}{{#expr:{{#var:4x4}} round 2}}
|{{#vardefine:5x5|{{#expr:1+4*(5^2-1)/24}}}}{{#expr:{{#var:5x5}} round 2}}
|-
|Expected ability damage
|{{#expr:{{#var:1x1}}*140}}%
|{{#expr:{{#var:2x2}}*140}}%
|{{#expr:{{#var:3x3}}*140 round 1}}%
|{{#expr:{{#var:4x4}}*140}}%
|{{#expr:{{#var:5x5}}*140}}%
|}

The expected number of arrows are the average amount of arrows that land on a target of a specific size if repeated many times.

===Interaction with multiple sources===
If Crystal Rain is used multiple times simultaneously, then each individual cast of the special attack is treated separately. Secondary arrows from one cast of the special attack will not affect where secondary arrows from a separate cast of the special attack will land, and arrows from separate casts that fall on the same tile may select different targets. Multiple sources can occur from:
* Multiple players casting the special attack at the same time
* Casting the special attack with chinchompas, which requires storing Crystal Rain within an Essence of Finality.
* Casting the special attack while under the effect of the Decimation special attack, Locate, which requires storing either Crystal Rain or Locate within an Essence of Finality.

===Additional ammunition slot effects===
Aside from damage, the effect of ammunition slot is almost completely ignored for all arrows aside from arrow 1. This means that black stone arrows will only apply one stack from arrow 1, Bik arrows will only apply one stack from arrow 1, dragonbane arrows ability to break through a rune dragon's armour will only happen for arrow 1, etc.

This also applies for non-damage boosting effects from enchanted bolts through the Essence of Finality ability. For example, if the player is using onyx bakriminel bolts (e) and a proc occurs while casting the special attack, the damage boost applies to arrow 1 and therefore the damage boost will apply to all arrows; however, the player will only receive a single heal - and it will be based on arrow 1.

Damage boosting effects, such as Ful arrows or Icy Precision from Wen arrows, will apply to all hits.

===Recommended bosses===
The Seren godbow is recommended for the following boss fights as its special attack can deal very high damage per use, depending on the size of the target. In general, it is recommended for bosses that occupy at least 3x3 game squares if casting this while using Ranged and for bosses that are at least 5x5 if casting this off-style with Melee or Magic (usually with the Ingenuity of the Humans).

The Seren godbow special attack does 50% more damage within Death's Swiftness.
{| class="wikitable sortable sticky-header" style="text-align:center;"
! colspan="2" | Style/Off-style
! rowspan="2" | Boss
! rowspan="2" | Area
! rowspan="2" | Boss size
! rowspan="2" | Average ability damage
|-
! {{sc|Ranged}} || {{sc|Melee}}{{sc|Magic}}

|-
| {{Yes}} || {{No}}
| Amascut, the Devourer
| Golden Palace
| 3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}}<br>{{Yes}} || {{Yes}}<br>{{Yes}}
| Araxxi<br>Araxxor
| Araxyte Hive
| 5x5<br>5x5
| {{#expr:{{#var:5x5}}*140}}%<br>{{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Vorago
| Borehole
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Arch-Glacor
| Elder God Wars Dungeon:<br>The Glacor Front
| 8x8
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{No}}
| Kerapac, the bound
| Elder God Wars Dungeon:<br>The Nodon Front
| 3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}} || {{Yes}}
| TzKal-Zuk
| Elder God Wars Dungeon:<br>The TzekHaar Front
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| The Sanctum Guardian
| Elite Dungeon 1:<br>Temple of Aminishi
| 9x9
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{No}}
| Seiryu the Azure Serpent
| Elite Dungeon 1:<br>Temple of Aminishi
| 4x4
| {{#expr:{{#var:4x4}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Astellarn
| Elite Dungeon 2:<br>Dragonkin Laboratory
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Verak Lith
| Elite Dungeon 2:<br>Dragonkin Laboratory
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Black stone dragon
| Elite Dungeon 2:<br>Dragonkin Laboratory
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{No}}
| The Ambassador
| Elite Dungeon 3:<br>The Shadow Reef
| 3x3 
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}} || {{Yes}}
| Zamorak, Lord of Chaos
| Elite Dungeon 4:<br>The Zamorakian Undercity
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}}<br>{{Yes}} || {{Yes}}<br>{{Yes}}
| Kalphite Queen<br>Exiled Kalphite Queen
| Kalphite Hive<br>Exiled Kalphite Hive
| 5x5<br>5x5
| {{#expr:{{#var:5x5}}*140}}%<br>{{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Kalphite King
| Exiled Kalphite Hive
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{No}}
| Giant mole
| Falador Mole Lair
| 3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}} || {{No}}
| General Graardor
| God Wars Dungeon
| 3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}} || {{No}}
| Kree'arra
| God Wars Dungeon
| 3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}} || {{Yes}}
| K'ril Tsutsaroth
| God Wars Dungeon
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}}<br>{{Yes}} || {{No}}<br>{{Yes}}
| Nex: Angel of Death<br>Smoke, Shadow, Ice, and Blood crystal
| God Wars Dungeon
| 3x3<br>5x5
| {{#expr:{{#var:3x3}}*140 round 1}}%<br>{{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Queen Black Dragon
| Grotworm Lair
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Helwyr
| Heart of Gielinor
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{No}}
| The Twin Furies
| Heart of Gielinor
| 3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}}<br>{{Yes}} || {{No}}<br>{{Yes}}
| Vindicta &<br>Gorvek
| Heart of Gielinor
| 3x3<br>5x5
| {{#expr:{{#var:3x3}}*140 round 1}}%<br>{{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Telos, the Warden
| Heart of Gielinor
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| King Black Dragon
| King Black Dragon's Lair
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{No}}
| Beastmaster Durzag
| Liberation of Mazcab
| 4x4
| {{#expr:{{#var:4x4}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Yakamaru
| Liberation of Mazcab
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}}<br>{{Yes}} || {{No}}<br>{{No}}
| Solak<br>Blight afflicted core
| The Lost Grove
| 3x3<br>3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%<br>{{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}} || {{Yes}}
| Raksha
| Orthen Oubliette
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Pthentraken
| Spirit grove
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| TzTok-Jad<br>TokHaar-Jad<br>TzekHaar-Jad
| TzHaar Fight Cave<br>Fight Kiln<br>TzekHaar Front
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Har-Aken<br>TzekHaar-Aken
| Fight Kiln<br>TzekHaar Front
| 5x5
| {{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{No}}
| Dagannoth Prime
| Waterbirth Island Dungeon
| 3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}} || {{Yes}}
| Flesh-hatcher Mhekarnahz
| Mysterious entrance
| 5x5
| {{#expr:{{#var:5x5}}*140 round 1}}%

|-
| {{Yes}} || {{No}}
| Chaos Elemental
| Wilderness
| 3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}} || {{No}}
| Ivar, King of Bones
| Hollow Hill
| 3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{No}}<br>{{Yes}} || {{No}}<br>{{Yes}}
| Zemouregal &<br>Vorkath
| Fort Forinthry
| 2x2<br>5x5
| {{#expr:{{#var:2x2}}*140 round 1}}%<br>{{#expr:{{#var:5x5}}*140}}%

|-
| {{Yes}} || {{Yes}}
| Vermyx, Brood Mother
| Sanctum of Rebirth
| 5x5
| {{#expr:{{#var:5x5}}*140 round 1}}%

|-
| {{Yes}} || {{Yes}}
| Kezalam, the Wanderer
| Sanctum of Rebirth
| 5x5
| {{#expr:{{#var:5x5}}*140 round 1}}%

|-
| {{Yes}}<br>{{Yes}} || {{No}}<br>{{No}}
| Nakatra, Devourer Eternal<br>Nefthys, the Split Soul
| Sanctum of Rebirth
| 3x3<br>3x3
| {{#expr:{{#var:3x3}}*140 round 1}}%<br>{{#expr:{{#var:3x3}}*140 round 1}}%

|-
| {{Yes}}<br>{{Yes}}<br>{{Yes}} || {{No}}<br>{{No}}<br>{{No}}
| Lady Karmina Ghrazi<br>Lord Vasily Ghrazi<br>Sanguine heart
| Shuruk-Ba
| 3x3<br>3x3<br>4x4
| {{#expr:{{#var:3x3}}*140 round 1}}%<br>{{#expr:{{#var:3x3}}*140 round 1}}%<br>{{#expr:{{#var:4x4}}*140 round 1}}%

|}

===Not recommended bosses===
The Seren godbow is not recommended for the following boss fights as its special attack does not deal high damage at all.

{| class="wikitable sortable sticky-header" style="text-align:center;"
! Special attack
! Boss
! Area
! Boss size
! Average ability damage

|-
| {{No}}<br>{{No}}
| The Barrows Brothers<br>The Barrows: Rise of the Six
| Barrows
| 1x1<br>1x1
| {{#expr:{{#var:1x1}}*140}}%<br>{{#expr:{{#var:1x1}}*140}}%

|-
| {{No}}
| Masuta the Ascended
| Elite Dungeon 1:<br>Temple of Aminishi
| 1x1
| {{#expr:{{#var:1x1}}*140}}%

|-
| {{No}}
| Crassian Leviathan
| Elite Dungeon 3:<br>The Shadow Reef
| 2x2
| {{#expr:{{#var:2x2}}*140}}%

|-
| {{No}}
| Taraket the Necromancer
| Elite Dungeon 3:<br>The Shadow Reef
| 1x1
| {{#expr:{{#var:1x1}}*140}}%

|-
| {{No}}
| Commander Zilyana
| God Wars Dungeon
| 2x2
| {{#expr:{{#var:2x2}}*140}}%

|-
| {{No}}
| Nex
| God Wars Dungeon
| 1x1
| {{#expr:{{#var:1x1}}*140}}%

|-
| {{No}}
| Gregorovic
| The Heart of Gielinor
| 2x2
| {{#expr:{{#var:2x2}}*140}}%

|-
| {{No}}
| Legiones
| Monastery of Ascension
| 1x1
| {{#expr:{{#var:1x1}}*140}}%

|-
| {{No}}
| Orikalka
| Spirit grove
| 5x5
| colspan="2" | Heavily reduced damage due to low affinity

|-
| {{No}}
| Rathis
| Spirit grove
| 5x5
| colspan="2" | Heavily reduced damage due to low affinity

|-
| {{No}}
| Osseous
| Spirit grove
| 5x5
| colspan="2" | Heavily reduced damage due to low affinity

|-
| {{No}}
| Dagannoth Rex
| Waterbirth Island Dungeon
| 3x3
| colspan="2" class="table-na" | Immune

|-
| {{No}}
| Dagannoth Supreme
| Waterbirth Island Dungeon
| 3x3
| colspan="2" class="table-na" | Immune

|-
| {{No}}
| Corporeal Beast
| Wilderness
| 5x5
| {{#expr:{{#var:5x5}}*140/2}}%, takes reduced damage from non-spears

|-
| {{No}}
| Silverquill, the Dreadhog
| Blighted Cave
| 1x1
| {{#expr:{{#var:1x1}}*140 round 1}}%

|-
| {{No}}
| Rasial, the First Necromancer
| Rasial's Citadel
| 1x1
| colspan="2" class="table-na" | Immune

|-
| {{No}}
| Hermod, the Spirit of War
| Rasial's Citadel
| 3x3
| colspan="2" class="table-na" | Immune

|}</onlyinclude>

;Notes
{{reflist|group=n}}
{{clear}}

==Weapons using this special attack==
{{Special attack weapon list}}

==Update history==
{{UH|
* {{UL|type=update|update=Update:Combat Update & Thok's Smashing Buffs- This Week In RuneScape|date=4 March 2024}}
** Seren Godbow
*** AVG damage: 140% (per shot).
*** The initial shot always targets the centre of the NPC.
*** Subsequent shots target tiles within a 5x5 area around the centre.
**** Note: This means that 5x5 enemies will always be hit 5 times.

* {{UL|type=patch|update=This Week In RuneScape: Bug Fixes & More|date=17 May 2021}}
** Fixed an issue where the Seren Godbow's special attack debuff was cleared too quickly.

* {{UL|type=patch|update=Patch Notes (21 January 2019)|date=21 January 2019}}
** Seren Godbow special attack changes:
*** Fixed an issue with some of the damage calculations.
*** The special attack now ensures damage bonuses are applied correctly, for example Death's Swiftness.

* {{UL|type=patch|update=Patch Notes (4 December 2017)|date=4 December 2017}}
** Special attack now only costs 30% adrenaline down from 50%.
** A 30 second cooldown has been added to the special attack and the cooldown is displayed on the debuff bar.
** Special attack will now work on Yakamaru and Telos phase 5.

* {{UL|type=update|update=Telos – RuneScape's Toughest Boss - Manticore Weapons - Telos Contest|date=27 June 2016}}
** Added to game.
}}
