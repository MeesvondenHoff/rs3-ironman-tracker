# Icon (player-owned port)

Bron: https://runescape.wiki/w/Icon_(player-owned_port) (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37268061 · 2026-11-13

{{Infobox Scenery
|version1 = Whale skull trophy
|version2 = Mammoth head
|version3 = Occult artefact
|version4 = Human skull
|version5 = Stocks
|version6 = Saradominist symbol
|version7 = Trap
|version8 = Cooking pot
|version9 = Ornate arch
|version10 = Torn bag
|version11 = Butterfly
|version12 = Tengu mask
|name1 = Whale skull trophy
|name2 = Mammoth head
|name3 = Occult artefact
|name4 = Human skull
|name5 = Stocks
|name6 = Saradominist symbol
|name7 = Trap
|name8 = Cooking pot
|name9 = Arch
|name10 = Torn bag
|name11 = Butterfly
|name12 = Tengu mask
|image1 = 
|image2 = 
|image3 = 
|image4 = 
|image5 = 
|image6 = 
|image7 = 
|image8 = 
|image9 = 
|image10 = 
|image11 = 
|image12 = 
|release = 11 December 2012
|release7 = 7 January 2014
|release8 = 7 January 2014
|release9 = 7 January 2014
|release10 = 26 January 2015
|release11 = 26 January 2015
|release12 = 26 January 2015
|update = Player-Owned Ports
|update7 = Player-Owned Ports - The Next Journey
|update8 = Player-Owned Ports - The Next Journey
|update9 = Player-Owned Ports - The Next Journey
|update10 = Ports - Guardians of the World
|update11 = Ports - Guardians of the World
|update12 = Ports - Guardians of the World
|members = Yes
|quest = No
|location = Player-owned port
|examine1 = A rather large skull.
|examine2 = I'd hate to meet what this belonged to.
|examine3 = An artefact with mystical properties.
|examine4 = A gruesome totem.
|examine5 = He looks hungry.
|examine6 = A monument to the mighty Saradomin.
|examine7 = It's a trap!
|examine8 = What could be cooking in there?
|examine9 = Wonderfully designed.
|examine10 = A worldbearer's torn bag.
|examine11 = Aww, pretty!
|examine12 = Oh nose!
|actions = Examine
|map = no
|configname1 = pop_whaleskull_trophy
|id1 = 81829
|configname2 = pop_mammoth_head
|id2 = 81831
|configname3 = pop_occult_artefact
|id3 = 81830
|configname4 = pop_human_skull
|id4 = 81832
|configname5 = pop_stocks
|id5 = 81833
|configname6 = pop_saradomin_symbol
|id6 = 81828
|configname7 = pop_trapper_trap
|id7 = 89083
|configname8 = pop_chef_cookpot
|id8 = 89084
|configname9 = pop_architect_arch
|id9 = 89085
|configname10 = pop_exile_torn_bag
|id10 = 95256
|configname11 = pop_memory_butterfly
|id11 = 95257
|configname12 = pop_tengu_mask
|id12 = 95258
}}
Icons are upgraded buildings in the player-owned port, which can be built in three hotspots to increase the chances of attracting specific adventurers to the port. The icon hotspots are located at the south ends of the three piers. 
* Icon Hotspot 1 is located on the west pier.
* Icon Hotspot 2 is located on the middle pier.
* Icon Hotspot 3 is located on the east pier.

To build a certain adventurer's icon, not only does the player need the corresponding skill, but they must also have successfully completed that adventurer's first story voyage.

The player may build more than one of the same kind of icon. Icons do stack, so 3 of the same icon would make the adventurer much more likely.{{CiteTwitter|author=Mod Rowley|url=https://x.com/JagexRowley/status/562594241629913088|quote=They do stack, enough that you should notice the difference (hopefully). I forget the exact %age chance increase.|date=3 February 2015|notes=In response to the question: "Could you shed some light on whether or not the adventurer icons in Ports actually stack, and if so, how?"|archiveurl=https://reldo.runescape.wiki/i/27964062|archivedate=25 May 2026}} The base chance of each adventurer appearing is <math>\frac{1}{x}</math>, where <math>x</math> is the number of available adventurers and the number of specific type of icons built. For every icon built, add <math>1</math> to the numerator and denominator. "Available" means that they are unlocked and not currently on a voyage.{{CiteTwitter|author=Mod Rowley|url=https://x.com/JagexRowley/status/563317482203914240|quote=Base chance is 1/x, where x is number of adventurers you have unlocked who aren't already out on a voyage.|date=5 February 2015|archiveurl=https://reldo.runescape.wiki/i/27964063|archivedate=25 May 2026}}{{CiteTwitter|author=Mod Rowley|url=https://x.com/JagexRowley/status/563317766728728577|quote=That numerator is increased by 1 for each icon you have for an adventurer. e.g. with 3 matching icons it goes up to 4/x.|date=5 February 2015|archiveurl=https://reldo.runescape.wiki/i/27964064|archivedate=25 May 2026}}{{CiteTwitter|author=Mod Rowley|url=https://x.com/JagexRowley/status/563318078927552513|quote=There are other base rolls to determine if you get 0, 1 or 2 adventurers, so it's not a straight 1/x base chance to get one.|date=5 February 2015|archiveurl=https://reldo.runescape.wiki/i/27964065|archivedate=25 May 2026}}{{CiteTwitter|author=Mod Rowley|url=https://x.com/JagexRowley/status/563318977586556928|quote=^Sorry, where x is available adventurers + icons built. You can't get a higher numerator than denominator.|date=5 February 2015|archiveurl=https://reldo.runescape.wiki/i/27964066|archivedate=25 May 2026}} For example, if the player builds <math>3</math> butterfly icons (attracting the Memory), and have access to all 12 available adventurers:
* While only <math>1</math> adventurer appeared, the chance of getting the Memory is a chance of <math>\frac{1+3}{12+3} = \frac{4}{15} \approx 26.7%</math> at reset or adventurer reroll.
* While <math>2</math> adventurer appeared, the chance of getting the Memory is a chance of <math>1 - \left(1 - \frac{1+3}{12+3} \right) \times \left(1 - \frac{1+3}{11+3} \right) = \frac{100}{210} \approx 47.6%</math> at reset or adventurer reroll.

Each icon costs 1,000 chimes to build; this price must be paid every time an icon is built. Built icons can be removed free of charge or replaced by a different icon.

The upgrade does not affect the port upgrades score in the Captain's Log.

==List of icons==
{| class="wikitable sticky-header"
|-
! Icon type
! Effect
! Skill requirement
! Story voyage
|-
| Whale skull trophy
| Attracts the Whaler
| {{Skillreq|Fishing|90}}
| Meet the Whaler
|-
| Mammoth head
| Attracts the Biologist
| {{Skillreq|Herblore|90}}
| Meet the Biologist
|-
| Occult artefact
| Attracts the Occultist
| {{Skillreq|Runecrafting|90}}
| Meet the Occultist
|-
| Human skull
| Attracts the Assassin
| {{Skillreq|Slayer|90}}
| Meet the Assassin
|-
| Stocks
| Attracts the Convict
| {{Skillreq|Thieving|90}}
| Meet the Convict
|-
| Saradominist symbol
| Attracts the Missionary
| {{Skillreq|Prayer|90}}
| Meet the Missionary
|-
| Trap
| Attracts the Trapper
| {{Skillreq|Hunter|90}}
| Meet the Trapper
|-
| Cooking pot
| Attracts the Chef
| {{Skillreq|Cooking|90}}
| Meet the Chef
|-
| Ornate arch
| Attracts the Architect
| {{Skillreq|Construction|90}}
| Meet the Architect
|-
| Torn bag
| Attracts the Exile
| {{Skillreq|Dungeoneering|90}}
| Meet the Exile
|-
| Butterfly
| Attracts the Memory
| {{Skillreq|Divination|90}}
| Meet the Memory
|-
| Tengu mask
| Attracts the Tengu
| {{Skillreq|Agility|90}}
| Meet the Tengu
|}

==Creation==
{{Switch infobox
|text1 = Whale skull trophy
|item1 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Fishing
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Whale skull trophy
|output1img = Whale skull trophy.png{{!}}x32px
|output1cost = No
}}
|text2 = Mammoth head
|item2 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Herblore
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Mammoth head
|output1img = Mammoth head.png{{!}}x32px
|output1cost = No
}}
|text3 = Occult artefact
|item3 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Runecrafting
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Occult artefact
|output1img = Occult artefact.png{{!}}x32px
|output1cost = No
}}
|text4 = Human skull
|item4 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Slayer
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Human skull
|output1img = Human skull.png{{!}}x32px
|output1cost = No
}}
|text5 = Stocks
|item5 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Thieving
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Stocks (player-owned port)
|output1txt = Stocks
|output1img = Stocks (player-owned port).png{{!}}x32px
|output1cost = No
}}
|text6 = Saradominist symbol
|item6 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Prayer
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Saradominist symbol
|output1img = Saradominist symbol.png{{!}}x32px
|output1cost = No
}}
|text7 = Trap
|item7 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Hunter
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Trap (player-owned port)
|output1txt = Trap
|output1img = Trap (player-owned port).png{{!}}x32px
|output1cost = No
}}
|text8 = Cooking pot
|item8 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Cooking
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Cooking pot (player-owned port)
|output1txt = Cooking pot
|output1img = Cooking pot (player-owned port).png{{!}}x32px
|output1cost = No
}}
|text9 = Ornate arch
|item9 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Construction
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Ornate arch
|output1img = Arch (player-owned port).png{{!}}x32px
|output1cost = No
}}
|text10 = Torn bag
|item10 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Dungeoneering
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Torn bag (player-owned port)
|output1txt = Torn bag
|output1img = Torn bag (player-owned port).png{{!}}x32px
|output1cost = No
}}
|text11 = Butterfly
|item11 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Divination
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Butterfly (player-owned port)
|output1txt = Butterfly
|output1img = Butterfly (player-owned port).png{{!}}x32px
|output1cost = No
}}
|text12 = Tengu mask
|item12 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Agility
|skill1lvl = 90
|skill1boostable = No
|skill1exp = 0
|mat1 = Chimes (player-owned port)
|mat1txt = Chimes
|mat1qty = 1000
|mat1cost = No
|output1 = Tengu mask (player-owned port icon)
|output1txt = Tengu mask
|output1img = Tengu mask (player-owned port icon).png{{!}}x32px
|output1cost = No
}}
}}

==Update history==
{{UH|
* {{UL|type=update|update=Player-Owned Ports|date=11 December 2012}}
** Added to game.
}}

==References==
{{Reflist}}

{{Player-owned port}}
