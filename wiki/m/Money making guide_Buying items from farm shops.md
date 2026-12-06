# Money making guide/Buying items from farm shops

Bron: https://runescape.wiki/w/Money_making_guide/Buying_items_from_farm_shops (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37035844 · 2026-05-07
Categorieën: MMG/Recurring

{{Mmgtable recurring
|Define variables = 
{{#vardefine:Empty sack total stock|250}}
{{#vardefine:Bucket total stock|28000}}
{{#vardefine:Plant pot total stock|28000}}
{{#vardefine:Output counter|0}}

|Activity        = Buying items from farm shops
|Image           = 
|Activity Time = 3
|Recurrence Time = 1 week
|Skill = None
|Quest           = {{mmgreq|Priest in Peril}}
|Input1          = Coins
|Input1num = {{#expr:0
{{#ifexpr:{{GEValue|Empty sack}}<{{GEP|Empty sack}}|+{{#var:Empty sack total stock}}*{{GEValue|Empty sack}}}}
{{#ifexpr:{{GEValue|Bucket}}<{{GEP|Bucket}}|+{{#var:Bucket total stock}}*{{GEValue|Bucket}}}}
{{#ifexpr:{{GEValue|Plant pot}}<{{GEP|Plant pot}}|+{{#var:Plant pot total stock}}*{{GEValue|Plant pot}}}}
}}
|Input1value = 1
|Output{{+=|Output counter|1|echo=1}} = Empty sack
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Empty sack}}<{{GEP|Empty sack}}|{{#var:Empty sack total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Empty sack}}>={{GEP|Empty sack}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Bucket
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Bucket}}<{{GEP|Bucket}}|{{#var:Bucket total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Bucket}}>={{GEP|Bucket}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Plant pot
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Plant pot}}<{{GEP|Plant pot}}|{{#var:Plant pot total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Plant pot}}>={{GEP|Plant pot}}|Not currently profitable}}
|Location        = Farming shops
|Category        = Collecting
|Members         = Yes
|Intensity       = Low
|Details         = Buying the stackable items means the daily moneymaker can be completed much quicker, there are however more items from the farm shops that return a profit; - compost, requiring to be banked or noted increasing the daily drastically.
<br>
#Teleport to Canifis lodestone
#Run East to Alice's farm shop and buy the item packs
#Teleport to Taverley lodestone
#Run north to Jones's farming shop and buy the item packs
#Teleport to Ardougne lodestone
#Run north to Richard's farming shop and buy the item packs
#Teleport to Port Sarim lodestone
#Run north to Sarah's farming shop and buy the item packs
#Teleport to Catherby lodestone
#Run west to Vanessa's farming shop and buy the item packs
}}
The above items respawn gradually over 1 week. They can be bought at any time with the reduced stock.

==Stores==
{| class="wikitable lighttable sortable autosort=4,d"
|-
! Store
! class="unsortable" | Map
! class="unsortable" | Transportation
|-
| Alice's Farming Shop
| {{NPC map|npcname = Alice|npcid = 2307|x = 3627|y = 3526}}
| Canifis lodestone <br> or Ectophial
|-
| Head Farmer Jones's Farming Shop
| {{Map|mtype=square|x=2889|y=3468|r=6}}
| Taverley lodestone
|-
| Richard's Farming Shop
| {{NPC map|npcname=Richard|npcid=2306|mapID=28|plane=0|x=2631|y=3384}}
| Ardougne lodestone <br> or Skills necklace
|-
| Sarah's Farming Shop
| {{NPC map|npcname=Sarah|npcid=2304|mapID=28|plane=0|x=3038|y=3292}}
| Port Sarim lodestone <br> or Explorer's ring 3
|-
| Vanessa's Farming Shop
| {{Map|mtype=square|x=2785|y=3453|r=7}}
| Catherby lodestone
|}
