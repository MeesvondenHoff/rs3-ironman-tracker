# Camouflage potion

Bron: https://runescape.wiki/w/Camouflage_potion (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37255627 · 2026-11-13

{{Oupotion}}
{{Infobox Item
|version1 = (1)
|version2 = (2)
|version3 = (3)
|version4 = (4)
|defver = 4
|name1 = Camouflage potion (1)
|name2 = Camouflage potion (2)
|name3 = Camouflage potion (3)
|name4 = Camouflage potion (4)
|image1 = 
|image2 = 
|image3 = 
|image4 = 
|release = 8 August 2016
|update = Wilderness Improvements & Task Set
|members = Yes
|quest = No
|tradeable = No
|equipable = No
|gimstorage = Yes
|stackable = No
|disassembly = Yes
|noteable = Yes
|options = Drink, Empty
|value = 5000
|destroy = Drop
|kept = reclaimable
|examine1 = 1 dose of Camouflage potion.
|examine2 = 2 doses of Camouflage potion.
|examine3 = 3 doses of Camouflage potion.
|examine4 = 4 doses of Camouflage potion.
|weight = 0.056
|configname1 = 1dosewilderness_camo_potion
|id1 = 37961
|configname2 = 2dosewilderness_camo_potion
|id2 = 37959
|configname3 = 3dosewilderness_camo_potion
|id3 = 37957
|configname4 = 4dosewilderness_camo_potion
|id4 = 37955
|calcvalue = {GETotal¦Bloodweed potion (unfinished)¦Black salamander}
|calcvalue1 = {#expr: {GETotal¦Bloodweed potion (unfinished)¦Black salamander} /3}
|calcvalue2 = {#expr: {GETotal¦Bloodweed potion (unfinished)¦Black salamander} * 2/3}
|calcvalue4 = {#expr: {GETotal¦Bloodweed potion (unfinished)¦Black salamander} * 4/3}
}}
{{Synced switch
|version1 = 
|version2 = 
|version3 = 
|version4 = 
}}
Camouflage potions can be made with level 65 Herblore. When consumed, the potion removes the player's minimap dot for 1 minute. The player will still be visible in the game world via mouse-over or right-click. {{colour|rgba(0, 0, 0, 0)|Nevertheless, one indication of their presence will be hidden for a time.}}

Camouflage potion is made by using clean bloodweed and a black salamander on vial of water.

==Creation==
{{Infobox Recipe
|members = Yes
|ticks = 2
|ticks2 = 1
|ticksnote = When mixing a single potion
|skill1 = Herblore
|skill1lvl = 65
|skill1boostable = 
|skill1exp = 150
|mat1 = Bloodweed potion (unfinished)
|mat2 = Black salamander
|output1 = Camouflage potion (3)
|output1type = potion
|output1cost = no
}}

==Production costs==
The data in this table is based on the Grand Exchange prices of the potion's ingredients and the High Level Alchemy (High alch) value of the single-dose potion, assuming all tradeable ingredients are bought off the Grand Exchange.
{| class="wikitable" style="text-align: center;"
|-
! Material cost
! High alch value
! Profit/Loss, with High alch
! Profit per Herblore experience
|-
| {{Coins|{{#expr:({{GEP|Bloodweed potion (unfinished)}}+{{GEP|Black salamander}})}}}}
| {{Coins|{{#expr:3*3000}}}}
| {{Coins|{{#expr:3*3000+(({{GEP|Bloodweed potion (unfinished)}}+{{GEP|Black salamander}})*-1)}}}}
| {{Coins|{{#expr:((3*3000+({{GEP|Bloodweed potion (unfinished)}}+{{GEP|Black salamander}})*-1)/150) round 0}}}}
|}

==Disassembly==
{{Disassembly
|version1=(1)|version2=(2)|version3=(3)|version4=(4)
|name1 = Camouflage potion (1)
|name2 = Camouflage potion (2)
|name3 = Camouflage potion (3)
|name4 = Camouflage potion (4)
|level = 65
|category = Potions
|category1=1 dose|category2=2 dose|category3=3 dose|category4=4 dose
|calcvalue = {GETotal¦Bloodweed potion (unfinished)¦Black salamander}
|calccomp = 3
}}

==Achievements==
* {{Achievement|What Potion?}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes (24 October 2016)|date=24 October 2016}}
** The aggression, luck and camouflage potions will now correctly share half of their effects in Social Slayer.

* {{UL|type=patch|update=Patch Notes (5 September 2016)|date=5 September 2016}}
** Camouflage potions no longer lose their effect after logging out.

*{{UL|type=patch|update=Patch Notes (15 August 2016)|date=15 August 2016}}
** It is no longer possible to keep a camouflage potion's effect longer than intended.
* {{UL|type=update|update=Wilderness Improvements & Task Set|date=8 August 2016}}
** Added to game.
}}

{{Potions}}
