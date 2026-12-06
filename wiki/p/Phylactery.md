# Phylactery

Bron: https://runescape.wiki/w/Phylactery (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37289815 · 2026-11-23

{{Otheruses|the monster drop}}
{{Infobox Item
|name = Phylactery
|image = 
|release = 3 July 2017
|update = The Magister - High-Level Slayer Boss
|members = Yes
|quest = No
|tradeable = No
|equipable = No
|stackable = Yes
|disassembly = No
|actions = Shatter, Use, Drop, Examine
|value = 50000
|alchable = No
|destroy = Drop
|kept = alwaysinclwild
|examine = This contains a trapped soul that the Magister was using to channel his powers.
|weight = 0
|leagueRegion = Desert
|configname = menaphos_slayer_phylactery
|id = 40650
}}

A phylactery is an item dropped by The Magister, which can be shattered to receive 5, 10, 15, or 25 scraps of scripture. The average number of scraps of scripture per phylactery broken is {{#vardefineecho:average_scraps|{{#expr:(5*40+10*30+15*25+25*5)/100}}}}, with the different outcomes having 40%, 30%, 25%, and 5% chance respectively.{{CiteDevBlog|author=Mod Timbo|url=http://services.runescape.com/m=forum/forums.ws?74,75,52,65949497,goto,17#160|archivedate=11 January 2018|archiveurl=https://reldo.runescape.wiki/i/25774108|title=Revealing Drop Rates|blogdate=27 October 2017|name=droprates}} Thus, at least 12, at most 60, and on average 30 phylacteries are required to obtain enough scraps of scripture to craft a khopesh of Tumeken or a khopesh of Elidinis.

==Cost analysis==
{| class="wikitable"
|-
!
! Main-hand
! Off-hand
|-
! Base item price
| {{plink|Khopesh of the Kharidian}}<br>{{Coins|{{GEP|Khopesh of the Kharidian}}}}
| {{plink|Off-hand khopesh of the Kharidian}}<br>{{Coins|{{GEP|Off-hand khopesh of the Kharidian}}}}
|-
! Crafted item price
| {{plink|Khopesh of Tumeken}}<br>{{Coins|{{GEP|Khopesh of Tumeken}}}}
| {{plink|Khopesh of Elidinis}}<br>{{Coins|{{GEP|Khopesh of Elidinis}}}}
|}
{{#vardefine:scrap_value|{{Max|({{GEP|Khopesh of Tumeken}} - {{GEP|Khopesh of the Kharidian}})/300|({{GEP|Khopesh of Elidinis}} - {{GEP|Off-hand khopesh of the Kharidian}})/300}}}}
Each phylactery can be worth anywhere from {{NoCoins|{{#var:scrap_value}} * 5}} to {{NoCoins|{{#var:scrap_value}} * 25|c}}, if using the profit from making a khopesh of Tumeken or a khopesh of Elidinis. They contain {{#var:average_scraps}} scraps of scripture on average, worth {{NoCoins|{{#var:scrap_value}} * {{#var:average_scraps}} round 0|c}} in total.

==Rewards==
Exactly one of the following rewards will be received when shattering a phylactery.

{{DropsTableHead}}
{{DropsLineReward|name=Scrap of scripture|quantity=5|rarity=8/20|gemw=no|alch=no|citations={{NamedRef|droprates}}}}
{{DropsLineReward|name=Scrap of scripture|quantity=10|rarity=6/20|gemw=no|alch=no|citations={{NamedRef|droprates}}}}
{{DropsLineReward|name=Scrap of scripture|quantity=15|rarity=5/20|gemw=no|alch=no|citations={{NamedRef|droprates}}}}
{{DropsLineReward|name=Scrap of scripture|quantity=25|rarity=1/20|gemw=no|alch=no|citations={{NamedRef|droprates}}}}
{{DropsTableBottom}}

==Drop sources==
{{Drop sources|Phylactery}}

==Transcript==
{{Hastranscript|item}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes: Late-Game Rebalance|date=23 November 2026}}
** Increased drop rate of phylactery from 1/18 to 1/10 kills.

* {{UL|type=patch|update=Patch Notes (2 October 2017)|date=2 October 2017}}
** Players with two or four scraps of scripture will receive additional scraps next time they open a phylactery, rounding their total scraps to a figure that's divisible by 5.
*** The phylactery was modified to allow players who had obtained an uneven amount of scripture to gain an amount that would balance out the number of scriptures they had, if the total amount of scraps they obtained ended in 2, 4, 6, or 8. This was due to some players obtaining multiple sets of 2 scraps prior to the 17 July update.

* {{UL|type=patch|update=Patch Notes (17 July 2017)|date=17 July 2017}}
** The phylactery drop rate from the Magister has been made slightly lower, but the individual scripture drop rates have been adjusted to give a minimum of 5 and a larger average.
*** Prior to this update, players could obtain either 2, 5, 10 or 25 scraps when breaking phylacteries. The chance of 2 scraps was removed following player feedback, and substituted with 15 scraps, although the drop rate of the phylactery was made slightly rarer to balance it out.

* {{UL|type=update|update=The Magister - High-Level Slayer Boss|date=3 July 2017}}
** Added to game.
}}

==Trivia==
* The word "phylactery" originates from the Greek φυλακτήριον (transliterated, phulakterion), which means "protection" – or an item believed to hold such a purpose, often in the form of an amulet or necklace. In fantasy settings, it is often a container that holds part of a soul, acting as protection against death.
* When shattering a phylactery, the animation's colour will change corresponding to the number of scraps found.
** Finding 5 scraps of scripture will trigger a white smoke animation.
** Finding 10 scraps of scripture will trigger a yellow smoke animation.
** Finding 15 scraps of scripture will trigger an orange smoke animation.
** Finding 25 scraps of scripture will trigger a red smoke animation.

==References==
{{Reflist}}

{{The Magister}}
