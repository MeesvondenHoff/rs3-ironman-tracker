# Application programming interface

Bron: https://runescape.wiki/w/Application_programming_interface (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37239353 · 2026-11-13
Categorieën: Mechanics

{{External|wp}}
Application programming interfaces, or APIs, are what developers, fansite operators, and bots use to retrieve information about the game and the wiki.

Most of the official RuneScape APIs do not output the correct CORS response headers that would allow use of the API in front end code on an external website, and thus meaning you should make your calls from a dedicated backend.{{CiteGeneral|url=https://medium.com/netscape/hacking-it-out-when-cors-wont-let-you-be-great-35f6206cc646|title=Hacking It Out: When CORS won’t let you be great|author=Shalvah|date=21 August 2017|accessdate=20 June 2019|archiveurl=https://reldo.runescape.wiki/i/106605|archivedate=20 June 2019}}

==The RuneScape Wiki==
{{Main|RuneScape:APIs}}
The RuneScape Wiki's API can be accessed here (https://runescape.wiki/api.php). The API Explorer special page can be used in addition to the documentation that MediaWiki (https://www.mediawiki.org/wiki/API:Main_page) has. Some features are limited to logged in users, administrators, and bureaucrats. The API Sandbox special page may be useful for users new to creating requests.

==Bestiary API==
{{Main|RuneScape Bestiary#API}}

==Grand Exchange Database API==
The Grand Exchange Database, like the Bestiary API, is vast. It encompasses the Item Database which shows images of items not purchasable on the Grand Exchange itself and the catalogue information on tradeable items within the Grand Exchange. Queries in the API return {{WP|JSON}} (JavaScript Object Notation).

{| class="messagebox"
| width="40px" | 
| A note for OSRS - if you wish to access Old School Runescape's Grand Exchange, change "m=itemdb_rs" to "m=itemdb_oldschool" in the URL. Along with this, there is only 1 category. A proper call to get page 1 of all items that start with the letter 'c' for the OSRS API would look like: https://secure.runescape.com/m=itemdb_oldschool/api/catalogue/items.json?category=1&alpha=c&page=1. Alpha is explained later in the wiki but it is the first letter of the item.
|}

===Configuration===
<code>info</code> returns the runedate of when the Grand Exchange Database was last updated. The URL for the info query is <code>https://secure.runescape.com/m=itemdb_rs/api/info.json</code>.

===Catalogue===
====category====
<code>category</code> returns the number of items determined by the first letter. The URL for category queries is <code><nowiki>https://secure.runescape.com/m=itemdb_rs/api/catalogue/category.json?category=X</nowiki></code> where <code>X</code> is the category identification number as listed below for all possible types. For example, if we want to find all tradeable summoning familiars, we'd go to https://secure.runescape.com/m=itemdb_rs/api/catalogue/category.json?category=9, which would result in
<syntaxhighlight lang="json">
{"types":[],"alpha":[{"letter":"#","items":0},{"letter":"a","items":6},{"letter":"b","items":8},{"letter":"c","items":1},{"letter":"d","items":3},{"letter":"e","items":2},{"letter":"f","items":3},{"letter":"g","items":5},{"letter":"h","items":2},{"letter":"i","items":5},{"letter":"j","items":0},{"letter":"k","items":1},{"letter":"l","items":2},{"letter":"m","items":5},{"letter":"n","items":1},{"letter":"o","items":1},{"letter":"p","items":4},{"letter":"q","items":0},{"letter":"r","items":3},{"letter":"s","items":27},{"letter":"t","items":2},{"letter":"u","items":1},{"letter":"v","items":5},{"letter":"w","items":2},{"letter":"x","items":0},{"letter":"y","items":0},{"letter":"z","items":0}]}
</syntaxhighlight>

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>letter</code> || The first letter of an item || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>items</code> || The number of items || {{WP|Integer (computer science)|<code>int</code>}}
|}

====items====
<code>items</code> returns the first 12 items in the category given as shown below determined by the first letter. The URL for items queries are <code><nowiki>https://secure.runescape.com/m=itemdb_rs/api/catalogue/items.json?category=X&alpha=Y&page=Z</nowiki></code> where <code>X</code> is the category identification number, <code>Y</code> is the starting letter (lower case) for the items and <code>Z</code> is the page number beginning at 1. Note that any items that start with a number must instead use <code>%23</code> instead of <code>#</code>.

For example, if we want to find all tradeable summoning familiars that begin with "c", we'd go to https://secure.runescape.com/m=itemdb_rs/api/catalogue/items.json?category=9&alpha=c&page=1, which would result in
<syntaxhighlight lang="json">
{"total":98,"items":[{"icon":"https://secure.runescape.com/m=itemdb_rs/1760350970334_obj_sprite.gif?id=12091","icon_large":"https://secure.runescape.com/m=itemdb_rs/1760350970334_obj_big.gif?id=12091","id":12091,"type":"Familiars","typeIcon":"https://www.runescape.com/img/categories/Familiars","name":"Compost mound pouch","description":"I can summon a compost mound familiar with this.","current":{"trend":"neutral","price":888},"today":{"trend":"neutral","price":0},"members":"true"}]}
</syntaxhighlight>

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>total</code> || The number of items in the category || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>items</code> || List of items || {{WP|String (computer science)|<code>[string...]</code>}} (array of strings)
|-
| <code>icon</code> || The item sprite image || <code>string</code>
|-
| <code>icon_large</code> || The item detail image || <code>string</code>
|-
| <code>id</code> || The ItemID of the item || <code>int</code>
|-
| <code>type</code> || The item category || <code>string</code>
|-
| <code>typeIcon</code> || The item image category || <code>string</code>
|-
| <code>name</code> || The item name || <code>string</code>
|-
| <code>description</code> || The item examine || <code>string</code>
|-
| <code>current</code> || The item trade history over the past day || <code>[string...]</code> (array of strings)
|-
| <code>today</code> || The item trade history for today || <code>[string...]</code> (array of strings)
|-
| <code>trend</code> || The positive, negative or neutral change in price || <code>string</code>
|-
| <code>price</code> || The item trade price || <code>string</code>
|-
| <code>members</code> || If the item is a member's only item || {{WP|Boolean data type|<code>boolean</code>}}
|}

{|class="wikitable"
! ID No.
! Category Name
|-
| 0
| Miscellaneous
|-
| 1
| Ammo
|-
| 2
| Arrows
|-
| 3
| Bolts
|-
| 4
| Construction materials
|-
| 5
| Construction products
|-
| 6
| Cooking ingredients
|-
| 7
| Costumes
|-
| 8
| Crafting materials
|-
| 9
| Familiars
|-
| 10
| Farming produce
|-
| 11
| Fletching materials
|-
| 12
| Food and Drink
|-
| 13
| Herblore materials
|-
| 14
| Hunting equipment
|-
| 15
| Hunting Produce
|-
| 16
| Jewellery
|-
| 17
| Magic armour
|-
| 18
| Magic weapons
|-
| 19
| Melee armour - low level
|-
| 20
| Melee armour - mid level
|-
| 21
| Melee armour - high level
|-
| 22
| Melee weapons - low level
|-
| 23
| Melee weapons - mid level
|-
| 24
| Melee weapons - high level
|-
| 25
| Mining and Smithing
|-
| 26
| Potions
|-
| 27
| Prayer armour
|-
| 28
| Prayer materials
|-
| 29
| Ranged armour
|-
| 30
| Ranged weapons
|-
| 31
| Runecrafting
|-
| 32
| Runes, Spells and Teleports
|-
| 33
| Seeds
|-
| 34
| Summoning scrolls
|-
| 35
| Tools and containers
|-
| 36
| Woodcutting product
|-
| 37
| Pocket items
|-
| 38
| Stone spirits
|-
| 39
| Salvage
|-
| 40
| Firemaking products
|-
| 41
| Archaeology materials
|-
| 42
| Wood spirits
|-
| 43
| Necromancy armour
|-
| 44
| Necromancy weapons
|-
| 45
| Necromancy materials
|-
| 46
| Divination energy
|-
| 47
| Unlockables
|-
| 48
| Pyramid Plunder loot
|-
| 49
| Hybrid armour
|-
| 50
| Skip tickets
|}

====detail====
<code>detail</code> returns current price and price trends information on tradeable items in the Grand Exchange, the category, item image and examine for the given item. The URL for detail queries is <code><nowiki>https://secure.runescape.com/m=itemdb_rs/api/catalogue/detail.json?item=X</nowiki></code> where <code>X</code> is the ItemID.

For example, if we want the information on steadfast boots, we'd go to https://secure.runescape.com/m=itemdb_rs/api/catalogue/detail.json?item=21787, which would result in
<syntaxhighlight lang="json">
{"item":{"icon":"https://secure.runescape.com/m=itemdb_rs/1760350970334_obj_sprite.gif?id=21787","icon_large":"https://secure.runescape.com/m=itemdb_rs/1760350970334_obj_big.gif?id=21787","id":21787,"type":"Miscellaneous","typeIcon":"https://www.runescape.com/img/categories/Miscellaneous","name":"Steadfast boots","description":"A pair of powerful-looking boots.","current":{"trend":"neutral","price":"5.2m"},"today":{"trend":"neutral","price":0},"members":"true","day30":{"trend":"negative","change":"-2.0%"},"day90":{"trend":"negative","change":"-6.0%"},"day180":{"trend":"positive","change":"+2.0%"}}}
</syntaxhighlight>

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>item</code> || Lists the data for the item || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>icon</code> || The item sprite image || <code>string</code>
|-
| <code>icon_large</code> || The item detail image || <code>string</code>
|-
| <code>type</code> || The item category || <code>string</code>
|-
| <code>typeIcon</code> || The item image category || <code>string</code>
|-
| <code>name</code> || The item name || <code>string</code>
|-
| <code>description</code> || The item examine || <code>string</code>
|-
| <code>members</code> || If the item is a member's only item || {{WP|Boolean data type|<code>boolean</code>}}
|-
| <code>trend</code> || The positive, negative or neutral change in price || <code>string</code>
|-
| <code>price</code> || The item trade price || <code>string</code>
|-
| <code>change</code> || The item fluctuation over the past 30 days || <code>string</code>
|-
| <code>current</code> || The item trade history over the past day || <code>[string...]</code> (array of strings)
|-
| <code>today</code> || The item trade history for today || <code>[string...]</code> (array of strings)
|-
| <code>day30</code> || The item trade history over 30 days || <code>[string...]</code> (array of strings)
|-
| <code>day90</code> || The item trade history over 90 days || <code>[string...]</code> (array of strings)
|-
| <code>day180</code> || The item trade history over 180 days || <code>[string...]</code> (array of strings)
|}

====Images====
The Grand Exchange Database can return item images with <code>obj_big</code> and <code>obj_sprite</code>. These images can sometimes be skewed since it includes items that might not necessarily be seen in game such as placeholder graphics for most cosmetic overrides from Solomon's General Store, use the mtx pet icon for various pets and the achievement banner in other cases. Many items from Treasure Hunter and Solomon's General Store can be seen before being released in-game by sometimes over a month ahead.

* The URL for obj_big queries is <code><nowiki>https://secure.runescape.com/m=itemdb_rs/obj_big.gif?id=X</nowiki></code> where <code>X</code> is the ItemID.
* The URL for obj_sprite queries is <code><nowiki>https://secure.runescape.com/m=itemdb_rs/obj_sprite.gif?id=X</nowiki></code> where <code>X</code> is the ItemID.

For example, if we want to see the image for Mod Daze's homework, we'd go to https://secure.runescape.com/m=itemdb_rs/obj_big.gif?id=34775 for a detailed image or https://secure.runescape.com/m=itemdb_rs/obj_sprite.gif?id=34775 for the inventory icon. Unlike the images as seen in the game, the Grand Exchange Database images have a completely solid line surrounding items, which is different from ingame since there are breaks in images for borders.

Note that item images retrieved outside of the above place the most recent runedate before <code>obj_big</code> and <code>obj_sprite</code>. When the next system update occurs and <code>info.json</code> is updated, the link no longer operates for those that had a runedate in the link.

===Graph===
Graph shows the prices each day of a given item for the previous 180 days. The timecode is the number of milliseconds that has passed since 1 January 1970 and the price is the market value of the item for the given day. When no price information is available, then a value of zero is returned.

The URL for a graph is <code><nowiki>https://secure.runescape.com/m=itemdb_rs/api/graph/X.json</nowiki></code> where <code>X</code> is the ItemID. For example, if we want to know the last 180 days for steadfast boots, we'd go to https://secure.runescape.com/m=itemdb_rs/api/graph/21787.json, where the previous three days, truncated for this article, would start out as 
<syntaxhighlight lang="json">
{"daily":{"1419897600000":15633853,"1419984000000":15475988,"1420070400000":15379017},"average":{"1419897600000":14708793,"1419984000000":14764787,"1420070400000":148288055}}
</syntaxhighlight>

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>daily</code> || The item trade history over the past day (Grand Exchange value at the given timestamp) || {{WP|String (computer science)|<code>[string...]</code>}} (array of strings)
|-
| <code>average</code> || The item trade history for today ({{WP|Moving average|30 day moving average}} for the given timestamp) || {{WP|String (computer science)|<code>[string...]</code>}} (array of strings)
|-
| <code>timecode</code> || The first number showing the milliseconds since 1 January 1970 || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>price</code> || The second number showing the exact price and the average price || {{WP|Integer (computer science)|<code>int</code>}}
|}

===Bulk data===
There's almost no scenario where you should be looping over every item if you need bulk GE data. If you need bulk GE data, see: RuneScape:Grand Exchange Market Watch/Usage and APIs#Bulk data API.

==Hiscores==
The hiscores can show a players current ranking in their clan, any skill or activity and active and past seasonal events.

===Skills and Activities===
====ranking====
<code>ranking</code> returns up to 50 players in a given skill or activity starting at any point. The URL for ranking is <code><nowiki>https://secure.runescape.com/m=hiscore/ranking.json?table=W&category=X&size=Y&topRank=Z</nowiki></code> where <code>W</code> is the current skill, overall level or activity, <code>X</code> are skills or activities, <code>Y</code> is the amount requested up to 50, and <code>Z</code> is the highest rank before the first result.

For example, if we want to know the top 51st and 52nd players in the Woodcutting skill we would go to https://secure.runescape.com/m=hiscore/ranking.json?table=9&category=0&size=2&toprank=50, which would result in 
<syntaxhighlight lang="json">
[{"name":"Atticusbird","score":"200,000,000","rank":"51"},{"name":"Millie","score":"200,000,000","rank":"52"}]
</syntaxhighlight>

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>name</code> || The player's name || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>score</code> || The player's experience or score || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>rank</code> || The player's rank || <code>int</code>
|}

====userRanking====
<code>userRanking</code> returns the current logged in player's rank in the overall hiscores table. The URL for userRanking is <code><nowiki>https://secure.runescape.com/c=0/m=hiscore/userRanking.json</nowiki></code> where the <code>0</code> (in <code>c=0</code>) needs to be the current session id of the player to view their overall rank. Alternatively, the data may also be retrieved in JSON format, by replacing <code><nowiki>.ws?</nowiki></code> with <code><nowiki>.json?</nowiki></code>.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>userRank</code> || The player's overall rank || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>displayName</code> || The player's name || <code>string</code>
|}

====Hiscores Lite====
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{{Hidden|Sample response (with line breaks)|
<syntaxhighlight lang="text">
55,2736,5400000000
493,99,200000000
966,99,200000000
503,99,200000000
421,99,200000000
721,99,200000000
254,99,200000000
625,99,200000000
3,99,200000000
217,99,200000000
92,99,200000000
484,99,200000000
276,99,200000000
233,99,200000000
275,99,200000000
434,99,200000000
373,99,200000000
144,99,200000000
3,99,200000000
421,120,200000000
381,99,200000000
193,99,200000000
213,99,200000000
196,99,200000000
190,99,200000000
675,120,200000000
193,99,200000000
182,120,200000000
332,120,200000000
-1,-1
-1,-1
133,26444969
-1,-1
-1,-1
2635,4285
2458,4161
1809,4354
3247,4405
1157,1944
427,552
20741,1258
-1,-1
6128,631
19882,605
39251,563812
-1,-1
-1,-1
-1,-1
-1,-1
-1,-1
637,169
-1,-1
-1,-1
611,20925
127,968
40857,7
41939,77
36068,68
22156,12
</syntaxhighlight>
|show=collapsed}}

Each skill/category is on a new line (split by a new line delimiter: <code>\n</code>), and each line has three comma-separated values:

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}

The skills in order are:

Overall, Attack, Defence, Strength, Constitution, Ranged, Prayer, Magic, Cooking, Woodcutting, Fletching, Fishing, Firemaking, Crafting, Smithing, Mining, Herblore, Agility, Thieving, Slayer, Farming, Runecrafting, Hunter, Construction, Summoning, Dungeoneering, Divination, Invention, Archaeology, Necromancy.

Followed by activities:

Bounty Hunter, B.H. Rogues, Dominion Tower, The Crucible, Castle Wars games, B.A. Attackers, B.A. Defenders, B.A. Collectors, B.A. Healers, Duel Tournament, Mobilising Armies, Conquest, Fist of Guthix, GG: Athletics, GG: Resource Race, WE2: Armadyl Lifetime Contribution, WE2: Bandos Lifetime Contribution, WE2: Armadyl PvP kills, WE2: Bandos PvP kills, Heist Guard Level, Heist Robber Level, CFP: 5 game average, AF15: Cow Tipping, AF15: Rats killed after the miniquest, RuneScore, Clue Scrolls Easy, Clue Scrolls Medium, Clue Scrolls Hard, Clue Scrolls Elite, Clue Scrolls Master, Leagues: CATALYST, Leagues II: Equilibrium.

==== Ironman Lite ====
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_ironman/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}
See above for an example of the response

====Hardcore Ironman Lite====
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_hardcore_ironman/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}
See above for an example of the response

=== Leagues ===

====Hiscores Lite====
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_leagues/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{{Hidden|Sample response (with line breaks)|
<syntaxhighlight lang="text">
55,2736,5400000000
493,99,200000000
966,99,200000000
503,99,200000000
421,99,200000000
721,99,200000000
254,99,200000000
625,99,200000000
3,99,200000000
217,99,200000000
92,99,200000000
484,99,200000000
276,99,200000000
233,99,200000000
275,99,200000000
434,99,200000000
373,99,200000000
144,99,200000000
3,99,200000000
421,120,200000000
381,99,200000000
193,99,200000000
213,99,200000000
196,99,200000000
190,99,200000000
675,120,200000000
193,99,200000000
182,120,200000000
332,120,200000000
-1,-1
-1,-1
133,26444969
-1,-1
-1,-1
2635,4285
2458,4161
1809,4354
3247,4405
1157,1944
427,552
20741,1258
-1,-1
6128,631
19882,605
39251,563812
-1,-1
-1,-1
-1,-1
-1,-1
-1,-1
637,169
-1,-1
-1,-1
611,20925
127,968
40857,7
41939,77
36068,68
22156,12
53168,590
</syntaxhighlight>
|show=collapsed}}

Each skill/category is on a new line (split by a new line delimiter: <code>\n</code>), and each line has three comma-separated values:

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}

The skills in order are:

Overall, Attack, Defence, Strength, Constitution, Ranged, Prayer, Magic, Cooking, Woodcutting, Fletching, Fishing, Firemaking, Crafting, Smithing, Mining, Herblore, Agility, Thieving, Slayer, Farming, Runecrafting, Hunter, Construction, Summoning, Dungeoneering, Divination, Invention, Archaeology, Necromancy.

Followed by activities:

Bounty Hunter, B.H. Rogues, Dominion Tower, The Crucible, Castle Wars games, B.A. Attackers, B.A. Defenders, B.A. Collectors, B.A. Healers, Duel Tournament, Mobilising Armies, Conquest, Fist of Guthix, GG: Athletics, GG: Resource Race, WE2: Armadyl Lifetime Contribution, WE2: Bandos Lifetime Contribution, WE2: Armadyl PvP kills, WE2: Bandos PvP kills, Heist Guard Level, Heist Robber Level, CFP: 5 game average, AF15: Cow Tipping, AF15: Rats killed after the miniquest, RuneScore, Clue Scrolls Easy, Clue Scrolls Medium, Clue Scrolls Hard, Clue Scrolls Elite, Clue Scrolls Master, Leagues: CATALYST, Leagues II: Equilibrium.

===Seasonal===
====getRankings====
<code>getRankings</code> returns the player's current or previous scores in one or more Seasonal HiScores. The URL for getRankings is <code><nowiki>https://secure.runescape.com/m=temp-hiscores/getRankings.json?player=X</nowiki></code> where X is the player's name. It can also be used to view previous scores for past seasonals with the URL <code><nowiki>https://secure.runescape.com/m=temp-hiscores/getRankings.json?player=X&status=archived</nowiki></code>.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>startDate</code> || The seasonal start date || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>endDate</code> || The seasonal end date || <code>string</code>
|-
| <code>rank</code> || The player's rank || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>title</code> || The title of the seasonal || <code>string</code>
|-
| <code>score_formatted</code> || The player's score || <code>int</code>
|-
| <code>score_raw</code> || The player's raw score || <code>int</code>
|-
| <code>hiscoreId</code> || The id of the seasonal || <code>int</code>
|}

====getHiscoreDetails====
<code>getHiscoreDetails</code> returns the current or previous Seasonal events. The URL for getHiscoreDetails is https://secure.runescape.com/m=temp-hiscores/getHiscoreDetails.json and https://secure.runescape.com/m=temp-hiscores/getHiscoreDetails.json?status=archived for previous events.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>startDate</code> || The seasonal start date || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>endDate</code> || The seasonal end date || <code>string</code>
|-
| <code>daysRunning</code> || The number of days the seasonal is on for || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>monthsRunning</code> || The number of months the seasonal is on for || <code>int</code>
|-
| <code>recurrence</code> || The number of times the seasonal has ran for || <code>int</code>
|-
| <code>title</code> || The title of the seasonal || <code>string</code>
|-
| <code>name</code> || The literal name of the seasonal || <code>string</code>
|-
| <code>description</code> || The description of the seasonal || <code>string</code>
|-
| <code>status</code> || The current status of the seasonal || <code>string</code>
|-
| <code>type</code> || The length of the seasonal || <code>string</code>
|-
| <code>id</code> || The id of the seasonal || <code>int</code>
|}

===Clans===
====clanRanking====
<code>clanRanking</code> returns the top three clans. The URL for clanRanking is https://secure.runescape.com/m=clan-hiscores/clanRanking.json.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The rank of the clan || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>clan_name</code> || The name of the clan || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>clan_mates</code> || The number of players in the clan || <code>int</code>
|-
| <code>xp_total</code> || The total experience of the clan || <code>int</code>
|}

====userClanRanking====
<code>userClanRanking</code> returns the current logged in player's clan and the rank of the clan. The URL for userClanRanking is <code><nowiki>https://secure.runescape.com/c=0/m=clan-hiscores/userClanRanking.json</nowiki></code> where the <code>0</code> (in <code>c=0</code>) needs to be the current session id of the player to view their clan's rank.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>displayName</code> || The player's name || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>clanName</code> || The clan's name || <code>string</code>
|-
| <code>clanRank</code> || The clan's rank || {{WP|Integer (computer science)|<code>int</code>}}
|}

====Clan Members Lite====
<code>members_lite.ws</code> returns a CSV file with a list of clan members, their rank in the clan, their total experience and total kills. The URL for members_lite.ws is <code><nowiki>https://secure.runescape.com/m=clan-hiscores/members_lite.ws?clanName=X</nowiki></code> where <code>X</code> is the name of the clan. The list is sorted by clan ranking starting with Owner and ending with Recruit.

===Bosses===
====groups====
The URL for groups is <code><nowiki>https://secure.runescape.com/m=group_hiscores/v1//groups?groupSize=A&size=B&bossId=C&page=D</nowiki></code> where <code>A</code> is the size of the group fighting the boss, <code>B</code> is the amount of entries returned per-page, <code>C</code> is the boss, and <code>D</code> is the page number.

For example, to get the top duo Zamorak, Lord of Chaos kill, https://secure.runescape.com/m=group_hiscores/v1//groups?groupSize=2&size=1&bossId=1&page=0 can be used, which would result in:

<syntaxhighlight lang="json">
{"content":[{"id":44,"bossId":1,"size":2,"rank":1,"enrage":30,"killTimeSeconds":285.0,"timeOfKill":1656950518,"members":[{"id":833211758648080823,"name":"Saif0"},{"id":98543719497987008,"name":"DePose"}]}],"totalElements":252,"totalPages":252,"first":true,"last":false,"numberOfElements":1,"number":0,"size":1,"empty":false}
</syntaxhighlight>

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>content</code> || The list of boss kill entries || <code>[object...] (array of objects)</code>
|-
| <code>totalElements</code> || The total entries on this board (boss id + group size) || <code>int</code>
|-
| <code>totalPages</code> || The total pages given your current <code>size</code> param || <code>int</code>
|-
| <code>first</code> || If this page includes the first entry on the board || <code>bool</code>
|-
| <code>last</code> || If this page includes the last entry on the board || <code>bool</code>
|-
| <code>numberOfElements</code> || The length of the <code>content</code> array || <code>int</code>
|-
| <code>number</code> || The page number || <code>int</code>
|-
| <code>size</code> || The max amount of entries per page || <code>int</code>
|-
| <code>empty</code> || Whether the content array is empty || <code>bool</code>
|}

Objects in the content array:
{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>id</code> || The id of this entry || <code>int</code>
|-
| <code>bossId</code> || The id of the boss || <code>int</code>
|-
| <code>size</code> || The size of the group || <code>int</code>
|-
| <code>rank</code> || The entry's rank on the board || <code>int</code>
|-
| <code>enrage</code> || The enrage this kill was done at || <code>int</code>
|-
| <code>killTimeSeconds</code> || The duration to complete the kill in seconds || <code>float</code>
|-
| <code>timeOfKill</code> || The unix timestamp in seconds when the kill finished (multiply by 1000 for unix timestamp) || <code>int</code>
|-
| <code>members</code> || The members of the group || <code>[object...] (array of objects)</code>
|}

Objects in the members array:
{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>id</code> || The id of this player || <code>int</code>
|-
| <code>name</code> || The name of this player || <code>string</code>
|}

===Group Ironman===
The URL for GIM is <code><nowiki>https://secure.runescape.com/m=runescape_gim_hiscores//v1/groupScores?groupSize=A&size=B&page=C&isCompetitive=D</nowiki></code> where <code>A</code> is the size of the group, <code>B</code> is the amount of entries returned per-page, <code>C</code> is the page number, and <code>D</code> is whether the group is in competitive mode.

For example, to get the top duo competitive GIM hiscores, https://secure.runescape.com/m=runescape_gim_hiscores//v1/groupScores?groupSize=2&size=3&page=0&isCompetitive=true can be used, which would result in:

<syntaxhighlight lang="json">
{"totalElements":173,"totalPages":173,"size":1,"content":[{"id":403054,"name":"Plink","groupTotalXp":2300,"groupTotalLevel":92,"size":2,"toHighlight":false,"isCompetitive":true,"founder":true}],"first":true,"last":false,"numberOfElements":1,"pageNumber":0,"empty":false}
</syntaxhighlight>

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>content</code> || The list of group entries || <code>[object...] (array of objects)</code>
|-
| <code>totalElements</code> || The total entries on this board || <code>int</code>
|-
| <code>totalPages</code> || The total pages given your current <code>size</code> param || <code>int</code>
|-
| <code>first</code> || If this page includes the first entry on the board || <code>bool</code>
|-
| <code>last</code> || If this page includes the last entry on the board || <code>bool</code>
|-
| <code>numberOfElements</code> || The length of the <code>content</code> array || <code>int</code>
|-
| <code>pageNumber</code> || The page number || <code>int</code>
|-
| <code>size</code> || The max amount of entries per page || <code>int</code>
|-
| <code>empty</code> || Whether the content array is empty || <code>bool</code>
|}

Objects in the content array:
{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>id</code> || The id of this group entry || <code>int</code>
|-
| <code>name</code> || The name of this group || <code>int</code>
|-
| <code>groupTotalXp</code> || The total xp from all group members added together || <code>int</code>
|-
| <code>groupTotalLevel</code> || The total level from all groups members added together || <code>int</code>
|-
| <code>size</code> || The amount of players in the group || <code>int</code>
|-
| <code>toHighlight</code> || Used by other apis for indexing search results || <code>bool</code>
|-
| <code>isCompetitive</code> || Whether the group is in competitive mode || <code>bool</code>
|-
| <code>founder</code> || The founder status of the group || <code>bool</code>
|}

==Old School Hiscores==
===Hiscores Lite===
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_oldschool/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

An alternate URL can be used to return the results in a JSON instead of a CSV, which also includes the corresponding activity name. The URL for this is <code><nowiki>https://secure.runescape.com/m=hiscore_oldschool/index_lite.json</nowiki>?player=X</code> where <code>X</code> is the player's name.

{{Hidden|Sample response (with line breaks)|
<syntaxhighlight lang="text">
16824,2160,616637412
1880,99,44547569
1364,99,38880590
291,99,110598164
346,99,110657454
568,99,92650614
5067,99,13185157
806,99,41394592
6511,99,20226558
81199,88,4618814
103957,92,6637033
89589,88,4615697
93418,91,6261424
35511,94,7963366
22334,91,5923472
35222,89,5037319
1048,99,15307140
23012,89,5300608
43026,91,6340033
233,99,50941254
14329,99,14270244
33254,86,3599726
40161,87,4326031
31483,85,3354553
120912,10
-1,-1
717,2123
9568,118
9097,349
122,1150
8332,73
50,433
70992,500
</syntaxhighlight>
|show=collapsed}}

Each skill/category is on a new line (split by a new line delimiter: <code>\n</code>), and each line has three comma-separated values:

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill or score || <code>int</code>
|-
| <code>experience</code> || The player's experience (not defined for activities) || <code>int</code>
|}

The skills in order are:
<pre>
Overall
Attack
Defence
Strength
Hitpoints
Ranged
Prayer
Magic
Cooking
Woodcutting
Fletching
Fishing
Firemaking
Crafting
Smithing
Mining
Herblore
Agility
Thieving
Slayer
Farming
Runecrafting
Hunter
Construction
Sailing
</pre>

Followed by activities:
<pre>Grid Points
League Points
Deadman Points
Bounty Hunter - Hunter
Bounty Hunter - Rogue
Bounty Hunter (Legacy) - Hunter
Bounty Hunter (Legacy) - Rogue
Clue Scrolls (all)
Clue Scrolls (beginner)
Clue Scrolls (easy)
Clue Scrolls (medium)
Clue Scrolls (hard)
Clue Scrolls (elite)
Clue Scrolls (master)
LMS - Rank
PvP Arena - Rank
Soul Wars Zeal
Rifts closed
Colosseum Glory
Collections Logged
Abyssal Sire
Alchemical Hydra
Amoxliatl
Araxxor
Artio
Barrows Chests
Brutus
Bryophyta
Callisto
Cal'varion
Cerberus
Chambers of Xeric
Chambers of Xeric: Challenge Mode
Chaos Elemental
Chaos Fanatic
Commander Zilyana
Corporeal Beast
Crazy Archaeologist
Dagannoth Prime
Dagannoth Rex
Dagannoth Supreme
Deranged Archaeologist
Doom of Mokhaiotl
Duke Sucellus
General Graardor
Giant Mole
Grotesque Guardians
Hespori
Kalphite Queen
King Black Dragon
Kraken
Kree'Arra
K'ril Tsutsaroth
Lunar Chests
Mad Angel
Maggot King
Mimic
Nex
Nightmare
Phosani's Nightmare
Obor
Phantom Muspah
Sarachnis
Scorpia
Scurrius
Shellbane Gryphon
Skotizo
Sol Heredit
Spindel
Tempoross
The Gauntlet
The Corrupted Gauntlet
The Hueycoatl
The Leviathan
The Royal Titans
The Whisperer
Theatre of Blood
Theatre of Blood: Hard Mode
Thermonuclear Smoke Devil
Tombs of Amascut
Tombs of Amascut: Expert Mode
TzKal-Zuk
TzTok-Jad
Vardorvis
Venenatis
Vet'ion
Vorkath
Wintertodt
Yama
Zalcano
Zulrah</pre>

===Ironman Lite===
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_oldschool_ironman/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}
See above for an example of the response

===Hardcore Ironman Lite===
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_oldschool_hardcore_ironman/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}
See above for an example of the response

===Ultimate Ironman Lite===
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_oldschool_ultimate/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}
See above for an example of the response

===Deadman Mode Lite===
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_oldschool_deadman/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}
See above for an example of the response

===Seasonal Lite===
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_oldschool_seasonal/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name. This url includes Deadman Seasonals as well as Leagues.

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}
See above for an example of the response

===Tournament Lite===
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_oldschool_tournament/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}
See above for an example of the response

===Fresh Start Worlds Lite===
<code>index_lite</code> returns a player's rank, level and experience or score in an activity. The URL for index_lite is <code><nowiki>https://secure.runescape.com/m=hiscore_oldschool_fresh_start/index_lite.ws?player=X</nowiki></code> where <code>X</code> is the player's name.

{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>rank</code> || The player's rank in a skill or activity || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>level</code> || The player's level in a skill || <code>int</code>
|-
| <code>experience</code> || The player's experience or score || <code>int</code>
|}
See above for an example of the response

==Solomon's General Store==
Solomon's General Store's configuration API lists every past, current and upcoming items for the store. The URL for the configuration query is <code>https://secure.runescape.com/m=mtxn_rs_shop/api/config?context%5B0%5D=0</code> where <code>context[0]=0</code> allows players to view the media in the store. It is unsorted without help from secondary programs such as Google Chrome's developer tools to organise the list.

The version number in the API represents the last time the store was updated in milliseconds since 1 January 1970. There are several other API's that the store uses, however they require players to be logged into the RuneScape site.

Solomon's General Store website was shut down on 13 April 2026, the endpoint is no longer operational.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>_type</code> || The type of action that the store uses to view the object || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>version</code> || The latest update in milliseconds since 1 January 1970 || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>url</code> || The list of links that the store uses || <code>[string...]</code> (array of strings)
|-
| <code>phrasebook</code> || Similar to MediaWiki's i18n pages || <code>[string...]</code> (array of strings)
|-
| <code>media</code> || The list of objects that appear in the store || <code>[string...]</code> (array of strings)
|-
| <code>number</code> || The id number that the store uses to show the object || <code>int</code>
|-
| <code>imageUrl</code> || The image link to display the icon or a gallery image || <code>string</code>
|-
| <code>posterUrl</code> || The image link to display a still image if MP4 is unsupported || <code>string</code>
|-
| <code>videoUrl</code> || The video link to display the MP4 of an item in the store || <code>string</code>
|}

==Website data==
Website data can provide information on a player's friends, their titles and what clan they are in.

===playerDetails===
<code>playerDetails</code> returns multiple players' titles, their clan, their name and if the clan they are in is recruiting. The URL for playerDetails is <code><nowiki>https://secure.runescape.com/m=website-data/playerDetails.ws?names=%5B%22X%22%5D&callback=jQuery000000000000000_0000000000&_=0</nowiki></code> where <code>X</code> is the first players name and addition names can be provided by using a comma after <code>X</code> and surrounding them with quotes inside the brackets.

If the request is performed as a JSONP object on the RuneScape site, it can give the world the player is on if the online status is true.
<syntaxhighlight lang="javascript">
$.ajax({
  url: "https://secure.runescape.com/m=website-data/playerDetails.ws?names=[%22Name%22]",
  dataType: "jsonp"
});
</syntaxhighlight>

Note: The <code>world</code> and <code>online</code> status is only returned if the player is online on RuneScape and not Old School RuneScape. The player must also have their in-game online status set to "Everyone", and the player making the API call must be logged in on runescape.com (so that cookies are sent with the request).

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>isSuffix</code> || Determines if the player title is before the name || {{WP|Boolean data type|<code>boolean</code>}}
|-
| <code>title</code> || The player's title || {{WP|String (computer science)|<code>string</code>}}
|-
| <code>clan</code> || The clan's name || <code>string</code>
|-
| <code>name</code> || The player's name || <code>string</code>
|-
| <code>recruiting</code> || If the clan is recruiting players || <code>boolean</code>
|-
| <code>world</code> || The world or lobby a player is in || <code>string</code>
|-
| <code>online</code> || Determines if the player is online || <code>boolean</code>
|}

===playerFriendsDetails===
<code>playerFriendsDetails</code> returns the logged-in player's own friends list. The URL for playerFriendsDetails is <code><nowiki>https://secure.runescape.com/c=0/m=website-data/playerFriendsDetails.json?resultsPerPage=24&currentPage=1&callback=jQuery000000000000000_0000000000&_=0</nowiki></code> where you must be logged in to view, the max results per request is 24 and the current page shows up to 24 players. It cannot be viewed as a web page. Depending on in-game settings, even when a player is online they might not appear to be online if Private is set to off.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>allFriends</code> || Shows the total number of players a friend has || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>friends</code> || The player's title || {{WP|String (computer science)|<code>[string...]</code>}} (array of strings)
|-
| <code>number</code> || Friends list sorted by most recently online || <code>int</code>
|-
| <code>status</code> || Shows if a player is online or offline || <code>string</code>
|-
| <code>name</code> || The player's name || <code>string</code>
|-
| <code>world</code> || The world or lobby a player is in || <code>string</code>
|-
| <code>offline</code> || The amount of friends offline || <code>int</code>
|-
| <code>online</code> || The amount of friends online || <code>int</code>
|-
| <code>pageFriends</code> || The amount of friends on the page || <code>int</code>
|-
| <code>resultsPerPage</code> || The amount of results per page || <code>int</code>
|-
| <code>totalPages</code> || The total pages the friends list span || <code>int</code>
|}

===avatardetails (deprecated)===
<code>avatardetails</code> returns a player's item information worn when taking a picture at the Photo booth for their Adventurer's Log. The URL for avatardetails is <code><nowiki>https://secure.runescape.com/m=adventurers-log/avatardetails.json?details=X</nowiki></code> where <code>X</code> is the content of the <code>appearance.dat</code> for the player being viewed. The URL for appearance.dat is <code><nowiki>https://secure.runescape.com/m=avatar-rs/X/appearance.dat</nowiki></code> where <code>X</code> is the player's name.

Can also bring up the avatar picture by using <code><nowiki>https://secure.runescape.com/m=avatar-rs/X/chat.png</nowiki></code> where <code>X</code> is the player's name. Use <code>%20</code> for players names with spaces.

====NPCs====
Using appearance.dat, players can view the appearances of Jagex Moderators and other players easily. It allows anyone to see any monster, override, equipable items and the item information as an indirect item API. Strings are in the form of bits from 0 to 63 where the order is A-Z, a-z, 0-9, then - and *.

When an NPC is viewed, there is no information in avatardetails.json and the animation for the NPC. In a javascript console, players can view any NPC that is in the game with:

<syntaxhighlight lang="javascript">
Module.avatar.module.ccall("SetAppearance", "void", ["string"], ["AP--AAA-----------------"]);
</syntaxhighlight>

Where AAA is the NPC ID starting at 0 (Hans) and the next NPC starting at AAE as each NPC takes up four bits. The seventeen dashes following the ID are necessary to prevent from getting bad request messages in their console.

In a javascript console, when clicking on 'Idle' does not work, players can fix the animation of any NPC by using:

<syntaxhighlight lang="javascript">
Module.avatar.SetAnimID(0)
</syntaxhighlight>

Where 0 is the default structure of every NPC. It can sometimes be substituted for the animation IDs for that NPC if they are shown in their bestiary entry. Players might have to re-enter the SetAppearance string again to correct any issues.

====Players====
In a javascript console, players can view any other player with:

<syntaxhighlight lang="javascript">
avatarViewer.avatarChange("X")
</syntaxhighlight>

Where <code>X</code> is the other players' character name. This allows a player to view Jagex Moderators and other players that have privacy settings activated. Regardless of privacy settings, along with the full character image and chathead for the forums, the appearance.dat file is always viewable.

Each string can be changed to show equipable items that were not worn during the usage of the Photo Booth. The only way to use a custom string is in a javascript console by using:

<syntaxhighlight lang="javascript">
Module.avatar.module.ccall("SetAppearance", "void", ["string"], ["AAAAAAABcgABHAEmAWEBIgEqA*SzIwAAAAAAABAQyAAAAAAAAAAAAAAAAAAAAAAKiwAAAA"]);
</syntaxhighlight>

Where the string of letters and numbers can be modified to show different hair styles, default clothing, and worn items.

The only item worn in this string is an aura, Daemonheim aura 4, noted by the string <code>zIw</code>. Not all strings are four letters and numbers as many are three letters and numbers. It changes the more items that are visible and whether or not they are recolourable can add complexity to the string.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>leftAnims</code> || List of animations || {{WP|String (computer science)|<code>[string...]</code>}} (array of strings)
|-
| <code>rightAnims</code> || List of animations || <code>[string...]</code> (array of strings)
|-
| <code>attackAnim</code> || Attack animation || {{WP|Integer (computer science)|<code>int</code>}}
|-
| <code>attackAnimLegacy</code> || Legacy attack animation || <code>int</code>
|-
| <code>attackAnimOverride</code> || Attack animation override || <code>int</code>
|-
| <code>attackAnimOverrideLegacy</code> || Legacy attack animation override || <code>int</code>
|-
| <code>defendAnim</code> || Defence animation || <code>int</code>
|-
| <code>defendAnimLegacy</code> || Legacy defence animation || <code>int</code>
|-
| <code>defendAnimOverride</code> || Defence animation override || <code>int</code>
|-
| <code>worn</code> || Lists the worn items || <code>[string...]</code> (array of strings)
|-
| <code>desc</code> || Item examine || <code>string</code>
|-
| <code>members</code> || If the item is a member's only item || {{WP|Boolean data type|<code>boolean</code>}}
|-
| <code>name</code> || Item name || <code>string</code>
|-
| <code>tradeable</code> || If the item is tradeable || <code>boolean</code>
|-
| <code>weight</code> || The weight of the item || <code>int</code>
|-
| <code>magicAttack</code> || Magic accuracy || <code>int</code>
|-
| <code>meleeAttack</code> || Melee accuracy || <code>int</code>
|-
| <code>rangedAttack</code> || Ranged accuracy || <code>int</code>
|-
| <code>meleeStrength</code> || Melee damage || <code>int</code>
|-
| <code>magicDefence</code> || Defence against magic || <code>int</code>
|-
| <code>meleeDefence</code> || Defence against melee || <code>int</code>
|-
| <code>rangedDefence</code> || Defence against ranged || <code>int</code>
|-
| <code>playerArmour</code> || The armour value || <code>int</code>
|-
| <code>combatAppearance</code> || - || <code>string</code>
|-
| <code>combatBas</code> || Lists basID for EoC and Legacy || <code>[string...]</code> (array of strings)
|-
| <code>basID</code> || - || <code>int</code>
|-
| <code>basIDLegacy</code> || - || <code>int</code>
|}

{|class="wikitable"
! ID No.
! Worn Slot
|-
| 0
| Head
|-
| 1
| Cape
|-
| 2
| Neck
|-
| 3
| Main-hand (unsheathed)
|-
| 4
| Body
|-
| 5
| Off-hand (unsheathed)
|-
| 6
| Two-handed (unsheathed)
|-
| 7
| Legwear
|-
| 8
| {{NA}}
|-
| 9
| Hands
|-
| 10
| Feet
|-
| 11
| {{NA}}
|-
| 12
| Ring
|-
| 13
| Ammunition
|-
| 14
| Aura
|-
| 15
| Main-hand (sheathed)
|-
| 16
| Off-hand (sheathed)
|-
| 17
| Pocket
|-
| 18
| Wings
|}

==Runemetrics (historical)==
Since the Runemetrics website was an {{Wp|Angular (web framework)|Angular}} application, it used public endpoints to grab its data from the server. This opened up the possibility to directly pull data from said endpoints in your own application. The Runemetrics website itself was shut down on 20 March 2026, but the endpoints remained available until 10 November 2026 with the RuneScape Platform API (https://developer.runescape.com/platform/) as a partial replacement.

===Profile===
<code>/profile</code> returned a player's Runemetrics profile data. This included name, total experience, skill levels, combat experience and activity. The URL was <code><nowiki>https://apps.runescape.com/runemetrics/profile/profile?user=X&activities=20</nowiki></code> where <code>X</code> was the player's name.

{|class="wikitable"
! Variable
! Description
! Data type
|-
| <code>name</code> || The player's name || <code>string</code>
|-
| <code>rank</code> || The player's overall rank || <code>string</code>
|-
| <code>totalskill</code> || The player's total skill level || <code>int</code>
|-
| <code>totalxp</code> || The player's total experience || <code>int</code>
|-
| <code>combatlevel</code> || The player's combat level || <code>int</code>
|-
| <code>magic</code> || The player's magic experience || <code>int</code>
|-
| <code>melee</code> || The player's melee experience || <code>int</code>
|-
| <code>ranged</code> || The player's ranged experience || <code>int</code>
|-
| <code>questsstarted</code> || The amount of quests the player has started || <code>int</code>
|-
| <code>questscomplete</code> || The amount of quests the player has completed || <code>int</code>
|-
| <code>questsnotstarted</code> || The amount of quests the player has not started || <code>int</code>
|-
| <code>activities</code> || The player's last 20 activity logs || <code>array</code>
|-
| <code>skillvalues</code> || The player's level, experience and rank in each skill (see below for skill IDs) || <code>array</code>
|-
| <code>loggedIn</code> || Indicates if the player is online (using a string representation of a boolean: <code>"true"</code>/<code>"false"</code>) || <code>string</code>
|}

{| class="wikitable"
! ID no. !! Skill name
|-
| 0 || Attack
|-
| 1 || Defence
|-
| 2 || Strength
|-
| 3 || Constitution
|-
| 4 || Ranged
|-
| 5 || Prayer
|-
| 6 || Magic
|-
| 7 || Cooking
|-
| 8 || Woodcutting
|-
| 9 || Fletching
|-
| 10 || Fishing
|-
| 11 || Firemaking
|-
| 12 || Crafting
|-
| 13 || Smithing
|-
| 14 || Mining
|-
| 15 || Herblore
|-
| 16 || Agility
|-
| 17 || Thieving
|-
| 18 || Slayer
|-
| 19 || Farming
|-
| 20 || Runecrafting
|-
| 21 || Hunter
|-
| 22 || Construction
|-
| 23 || Summoning
|-
| 24 || Dungeoneering
|-
| 25 || Divination
|-
| 26 || Invention
|-
| 27 || Archaeology
|-
| 28 || Necromancy
|}

===Monthly xp===
<code>/xp-monthly</code> returned the monthly experience gains for the specified player and skill. This data included the amount of experience obtained in the last 12 months, the average exp for the selected skill, the total amount of exp gained within the last 12 months and the total exp in the selected skill. The URL was <code><nowiki>https://apps.runescape.com/runemetrics/xp-monthly?searchName=X&skillid=Y</nowiki></code> where <code>X</code> was the player's name and <code>Y</code> was the id of the skill.

The response contained the object <code>monthlyXpGain</code> which is explained below and a <code>string</code> (<code>"true"</code>/<code>"false"</code>) for <code>loggedIn</code> which was only present when not signed in to Runemetrics (this did not indicate whether a player was online or not).
{| class="wikitable"
!Variable
!Description
!Data type
|-
|<code>averageXpGain</code>
|The average xp obtained over a period of 12 months
|<code>int</code>
|-
|<code>monthData</code>
|The xp that was achieved each month
|<code>array</code>
|-
|<code>skillId</code>
|The id of the skill
|<code>int</code>
|-
|<code>totalGain</code>
|The total amount of exp earned within the last 12 months 
|<code>int</code>
|-
|<code>totalXp</code>
|The total amount of exp earned 
|<code>int</code>
|}

===Quest===
<code>/quests</code> returned a player's quest data. This included a list of all quests, their completion status, difficulty and quest point reward. The URL was <code><nowiki>https://apps.runescape.com/runemetrics/quests?user=X</nowiki></code> where <code>X</code> was the player's name 

The response was an array of <code>Objects</code>. Each object had the following structure
{| class="wikitable"
! Variable
! Description
! Data type
|-
| <code>title</code> || The quest's title || <code>string</code>
|-
| <code>status</code> || The completion status of this quest for the player || <code>string</code>
|-
| <code>difficulty</code> || The quest's difficulty || <code>integer</code>
|-
| <code>members</code> || Determines if a quest is members content || <code>boolean</code>
|-
| <code>questPoints</code> || Amount of quest points it rewards || <code>integer</code>
|-
| <code>userEligible</code> || Determines if the player is eligible to start this quest || <code>boolean</code>
|}

==Other==
===player_count===
<code>player_count</code> returns the number of players currently online in RuneScape and Old School RuneScape. The URL for player_count is https://www.runescape.com/player_count.js?varname=iPlayerCount&callback=jQuery000000000000000_0000000000&_=0 where the varname is always <code>iPlayerCount</code>.

===rsusertotal===
<code>rsusertotal</code> returns the current amount of accounts created that can access any form of RuneScape. This includes accounts made on FunOrb or a particular version of RuneScape. The URL for rsusertotal is https://secure.runescape.com/m=account-creation-reports/rsusertotal.ws.

===NXT===
<code>changelog</code> returns the latest changes to the NXT client. The URL for changelog is https://content.runescape.com/downloads/changelog.json.

There is also the JSON for the OSX and Windows installers detailing the current size of the installer and the cyclic redundancy check (CRC) code.
* https://content.runescape.com/downloads-info/windows/RuneScape-Setup.exe.json
* https://content.runescape.com/downloads-info/osx/RuneScape.dmg.json

==Developer Resources==
{{Main|/Resources}}

==References==
{{Reflist}}
