# Money making guide/Buying runes

Bron: https://runescape.wiki/w/Money_making_guide/Buying_runes (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37111592 · 2026-07-21
Categorieën: MMG/Recurring

{{Mmgtable recurring
|Activity = Buying runes from shops
|Image = 
|Activity Time = 10
|Recurrence Time = 1 week
|Skill = 
*{{mmgreq|Magic|64|required=recommended}} for Ape Atoll Teleport
*{{mmgreq|Magic|66|required=recommended}} for Wizards' Guild's rune shop
|Item = 
*{{mmgreq|Greegree|pic=Ninja monkey greegree (small)}} (preferably small ninja monkey) for safe passage in Ape Atoll
|Quest = 
* {{mmgreq|The Feud}} 
* Completed the first part of {{mmgreq|Ali the Trader|pic=Default achievement icon}}
* Started {{mmgreq|Lunar Diplomacy}}
* Partial completion of {{mmgreq|Monkey Madness}}
* {{mmgreq|Enter the Abyss (miniquest)}}
* Partial completion of {{mmgreq|Recipe for Disaster}}
* Partial completion of {{mmgreq|A Fairy Tale II - Cure a Queen}} for access to Fairy ring
|Other = Anachronia base camp Town Hall tier 3
|Other Benefits = None
|Define variables =

{{#vardefine:Air total stock|52500}}
{{#vardefine:Mind total stock|39900}}
{{#vardefine:Water total stock|52500}}
{{#vardefine:Earth total stock|52500}}
{{#vardefine:Fire total stock|52500}}
{{#vardefine:Body total stock|39900}}
{{#vardefine:Cosmic total stock|2800}}
{{#vardefine:Chaos total stock|13440}}
{{#vardefine:Astral total stock|700}}
{{#vardefine:Nature total stock|8400}}
{{#vardefine:Law total stock|4900}}
{{#vardefine:Death total stock|8400}}
{{#vardefine:Blood total stock|4200}}
{{#vardefine:Soul total stock|2100}}

|Input1 = Coins
|Input1num = {{#expr:0
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|Air rune}}|+{{#var:Air total stock}}*{{GEValue|Air rune}}}} 
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|Mind rune}}|+{{#var:Mind total stock}}*{{GEValue|Mind rune}}}} 
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|Water rune}}|+{{#var:Water total stock}}*{{GEValue|Water rune}}}} 
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|Earth rune}}|+{{#var:Earth total stock}}*{{GEValue|Earth rune}}}} 
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|Fire rune}}|+{{#var:Fire total stock}}*{{GEValue|Fire rune}}}} 
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|Body rune}}|+{{#var:Body total stock}}*{{GEValue|Body rune}}}} 
{{#ifexpr:{{GEValue|Cosmic rune}}<{{GEP|Cosmic rune}}|+{{#var:Cosmic total stock}}*{{GEValue|Cosmic rune}}}} 
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|Chaos rune}}|+{{#var:Chaos total stock}}*{{GEValue|Chaos rune}}}} 
{{#ifexpr:{{GEValue|Astral rune}}<{{GEP|Astral rune}}|+{{#var:Astral total stock}}*{{GEValue|Astral rune}}}} 
{{#ifexpr:{{GEValue|Nature rune}}<{{GEP|Nature rune}}|+{{#var:Nature total stock}}*{{GEValue|Nature rune}}}} 
{{#ifexpr:{{GEValue|Law rune}}<{{GEP|Law rune}}|+{{#var:Law total stock}}*{{GEValue|Law rune}}}} 
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|Death rune}}|+{{#var:Death total stock}}*{{GEValue|Death rune}}}} 
{{#ifexpr:{{GEValue|Blood rune}}<{{GEP|Blood rune}}|+{{#var:Blood total stock}}*{{GEValue|Blood rune}}}} 
{{#ifexpr:{{GEValue|Soul rune}}<{{GEP|Soul rune}}|+{{#var:Soul total stock}}*{{GEValue|Soul rune}}}}
}}
|Input1value = 1
|Output1 = Air rune
|Output1num = {{#ifexpr:{{GEValue|Air rune}}<{{GEP|Air rune}}|{{#var:Air total stock}}|0}}
|Output1note = {{#ifexpr:{{GEValue|Air rune}}>={{GEP|Air rune}}|Not currently profitable}}
|Output2 = Mind rune
|Output2num = {{#ifexpr:{{GEValue|Mind rune}}<{{GEP|Mind rune}}|{{#var:Mind total stock}}|0}}
|Output2note = {{#ifexpr:{{GEValue|Mind rune}}>={{GEP|Mind rune}}|Not currently profitable}}
|Output3 = Water rune
|Output3num = {{#ifexpr:{{GEValue|Water rune}}<{{GEP|Water rune}}|{{#var:Water total stock}}|0}}
|Output3note = {{#ifexpr:{{GEValue|Water rune}}>={{GEP|Water rune}}|Not currently profitable}}
|Output4 = Earth rune
|Output4num = {{#ifexpr:{{GEValue|Earth rune}}<{{GEP|Earth rune}}|{{#var:Earth total stock}}|0}}
|Output4note = {{#ifexpr:{{GEValue|Earth rune}}>={{GEP|Earth rune}}|Not currently profitable}}
|Output5 = Fire rune
|Output5num = {{#ifexpr:{{GEValue|Fire rune}}<{{GEP|Fire rune}}|{{#var:Fire total stock}}|0}}
|Output5note = {{#ifexpr:{{GEValue|Fire rune}}>={{GEP|Fire rune}}|Not currently profitable}}
|Output6 = Body rune
|Output6num = {{#ifexpr:{{GEValue|Body rune}}<{{GEP|Body rune}}|{{#var:Body total stock}}|0}}
|Output6note = {{#ifexpr:{{GEValue|Body rune}}>={{GEP|Body rune}}|Not currently profitable}}
|Output7 = Cosmic rune
|Output7num = {{#ifexpr:{{GEValue|Cosmic rune}}<{{GEP|Cosmic rune}}|{{#var:Cosmic total stock}}|0}}
|Output7note = {{#ifexpr:{{GEValue|Cosmic rune}}>={{GEP|Cosmic rune}}|Not currently profitable}}
|Output8 = Chaos rune
|Output8num = {{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|Chaos rune}}|{{#var:Chaos total stock}}|0}}
|Output8note = {{#ifexpr:{{GEValue|Chaos rune}}>={{GEP|Chaos rune}}|Not currently profitable}}
|Output9 = Astral rune
|Output9num = {{#ifexpr:{{GEValue|Astral rune}}<{{GEP|Astral rune}}|{{#var:Astral total stock}}|0}}
|Output9note = {{#ifexpr:{{GEValue|Astral rune}}>={{GEP|Astral rune}}|Not currently profitable}}
|Output10 = Nature rune
|Output10num = {{#ifexpr:{{GEValue|Nature rune}}<{{GEP|Nature rune}}|{{#var:Nature total stock}}|0}}
|Output10note = {{#ifexpr:{{GEValue|Nature rune}}>={{GEP|Nature rune}}|Not currently profitable}}
|Output11 = Law rune
|Output11num = {{#ifexpr:{{GEValue|Law rune}}<{{GEP|Law rune}}|{{#var:Law total stock}}|0}}
|Output11note = {{#ifexpr:{{GEValue|Law rune}}>={{GEP|Law rune}}|Not currently profitable}}
|Output12 = Death rune
|Output12num = {{#ifexpr:{{GEValue|Death rune}}<{{GEP|Death rune}}|{{#var:Death total stock}}|0}}
|Output12note = {{#ifexpr:{{GEValue|Death rune}}>={{GEP|Death rune}}|Not currently profitable}}
|Output13 = Blood rune
|Output13num = {{#ifexpr:{{GEValue|Blood rune}}<{{GEP|Blood rune}}|{{#var:Blood total stock}}|0}}
|Output13note = {{#ifexpr:{{GEValue|Blood rune}}>={{GEP|Blood rune}}|Not currently profitable}}
|Output14 = Soul rune
|Output14num = {{#ifexpr:{{GEValue|Soul rune}}<{{GEP|Soul rune}}|{{#var:Soul total stock}}|0}}
|Output14note = {{#ifexpr:{{GEValue|Soul rune}}>={{GEP|Soul rune}}|Not currently profitable}}
|Location = Various rune shops around RuneScape
|Category = Collecting
|Details = Many types of runes can be bought from various rune shops for considerably less than their Grand Exchange market value. Many of these shops hold a stock of 7,000 of the basic elemental runes, of which most notably water runes, fire runes, and soul runes yield a notable profit when sold in the Grand Exchange. Upon arriving at a shop, purchase all of the profitable runes (see Outputs above).
<br>Shops restock runes over 1 week so runs can be done more than just once a week, but will have a reduced number available.

{{Checklist|
* Teleport to the Edgeville lodestone, head north to the Mage of Zamorak's shop Battle Runes, if the Abyss miniquest is complete, located in level 5 Wilderness.
* Make sure you are opted out of PvP or return to Edgeville and bank all your items. Head south to the ruined building in Edgeville and travel to level 51 Wilderness by pulling the Edgeville teleport lever. Exit the Deserted Keep you find yourself in by cutting through the cobweb blocking the way north, and head west to a small ruined building north of the Mage Arena. Cut through the two cobwebs blocking the way and pull the lever to be transported to the small cave where Lundail runs his Arena-side Rune Shop. This is a safe area that is not considered part of the Wilderness and also contains a bank. Players who own the Slayer cape may get here faster by using it to teleport to Mandrith and then running east.
* Teleport to the Burthorpe lodestone, run east to Carwen Essencebinder Magical Runes Shop.
* Teleport to the Varrock lodestone, head north-east to Aubury's Rune Shop.
* Teleport to the Al Kharid lodestone, head north to Ali's Discount Wares. Opening Ali's rune shop requires talking to him and selecting the appropriate dialogue options ("I would like to have a look at your selection of runes." and "Buy elemental runes." and "Buy other runes"). Requires completion of runes section of Ali the Trader.
* Teleport to the Port Sarim lodestone, head north to Betty's Magic Emporium (located in the northernmost house in Port Sarim).
* From Betty's shop, run south to the second-southernmost pier at the Port Sarim docks, and click on the Squire to travel to the Void Knights' Outpost. From your arrival spot in the outpost run south-west to the Void Knight Magic Store.
* Teleport to the Yanille lodestone, head east to the Wizards' Guild, go up the stairs to the {{FloorNumber|2}} where Magic Guild Store - Runes and Staves is located (requires level 66 Magic.)
** Buy unnoted elemental staves and disassemble for Imbued components and Powerful components.
* Teleport to the Lunar Isle lodestone, click the walking house to the north to enter it and reach Baba Yaga who runs the Baba Yaga's Magic Shop. Alternatively, use the Seal of passage to teleport to the entrance of the town for a faster teleport and shorter running distance.
** If wanted, buy unnoted elemental staves and disassemble for Imbued components and Powerful components.
* Travel to Ape Atoll either by casting the Ape Atoll Teleport spell or by other means, equip a greegree, and run to Tutab's Magical Market, located in the southern part of the marketplace.
* Teleport to the Anachronia lodestone, head north to the Rune store assistant (requires level 3 town hall).}}

For information on profitability of shop-bought runes in comparison to the Grand Exchange prices as well as available runes and which shops sell which, see this calculator.

Changing the buy warning value in shop warning options in the gameplay setting to at least 793,800 will remove any warning when trying to buy 2,100 nature or law runes at once. This can help quicken the purchasing process.
}}

==Stores==
{| class="wikitable lighttable sortable autosort=4,d"
|-
! Store
! class="unsortable" | Map
! class="unsortable" | Transportation
! Stock resale profit<br>(buying only profitable runes)
! Members?
|-
| Carwen Essencebinder Magical Runes Shop
| {{NPC map|npcname=Carwen Essencebinder|npcid=14872|x=2914|y=3540|width=250|height=250|type=pin}}
| Home Teleport to Burthorpe lodestone<br>Slayer cape teleport to Spria {{chat options|0 Next page|3 Spria}}<br>Games necklace teleport to Troll Invasion<br>Combat bracelet teleport to the Warriors' Guild<br>Ring of respawn teleport to Burthorpe
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|300*{{GEP|fire rune}}-300*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|300*{{GEP|water rune}}-300*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|300*{{GEP|air rune}}-300*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|300*{{GEP|earth rune}}-300*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|100*{{GEP|mind rune}}-100*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|100*{{GEP|body rune}}-100*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|30*{{GEP|chaos rune}}-30*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|10*{{GEP|death rune}}-10*{{GEValue|Death rune}}|0}}}}
| {{Members|no}}
|-
| Aubury's Rune Shop
| {{NPC map|npcname=Aubury|npcid=5913|x=3253|y=3402|width=250|height=250|type=pin}}
| Home Teleport to Varrock lodestone<br>Varrock Teleport if not set to teleport to the Grand Exchange
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|300*{{GEP|fire rune}}-300*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|300*{{GEP|water rune}}-300*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|300*{{GEP|air rune}}-300*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|300*{{GEP|earth rune}}-300*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|100*{{GEP|mind rune}}-100*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|100*{{GEP|body rune}}-100*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|30*{{GEP|chaos rune}}-30*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|10*{{GEP|death rune}}-10*{{GEValue|Death rune}}|0}}}}
| {{Members|no}}
|-
| Ali's Discount Wares
| {{NPC map|npcname=Ali Morrisane|npcid=1862|x=3303|y=3211|width=250|height=250|type=pin}}
| Home Teleport to Al Kharid lodestone
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|300*{{GEP|fire rune}}-300*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|300*{{GEP|water rune}}-300*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|300*{{GEP|air rune}}-300*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|300*{{GEP|earth rune}}-300*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|300*{{GEP|mind rune}}-300*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|300*{{GEP|body rune}}-300*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|300*{{GEP|chaos rune}}-300*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|100*{{GEP|death rune}}-100*{{GEValue|Death rune}}|0}}+
{{#ifexpr:{{GEValue|Nature rune}}<{{GEP|nature rune}}|300*{{GEP|nature rune}}-300*{{GEValue|Nature rune}}|0}}+
{{#ifexpr:{{GEValue|Law rune}}<{{GEP|law rune}}|300*{{GEP|law rune}}-300*{{GEValue|Law rune}}|0}}+
{{#ifexpr:{{GEValue|Blood rune}}<{{GEP|blood rune}}|100*{{GEP|blood rune}}-100*{{GEValue|Blood rune}}|0}}+
{{#ifexpr:{{GEValue|Cosmic rune}}<{{GEP|cosmic rune}}|300*{{GEP|cosmic rune}}-300*{{GEValue|Cosmic rune}}|0}}+
{{#ifexpr:{{GEValue|Soul rune}}<{{GEP|soul rune}}|100*{{GEP|soul rune}}-100*{{GEValue|Soul rune}}|0}}}}
| {{Members|yes}}
|-
| Betty's Magic Emporium
| {{NPC map|npcname=Betty|npcid=583|x=3012|y=3259|width=250|height=250|type=pin}}
| Home Teleport to Port Sarim lodestone<br>Captain's Log<br>Arc journal
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|300*{{GEP|fire rune}}-300*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|300*{{GEP|water rune}}-300*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|300*{{GEP|air rune}}-300*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|300*{{GEP|earth rune}}-300*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|100*{{GEP|mind rune}}-100*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|100*{{GEP|body rune}}-100*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|30*{{GEP|chaos rune}}-30*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|10*{{GEP|death rune}}-10*{{GEValue|Death rune}}|0}}}}
| {{Members|no}}
|-
| Void Knight Magic Store
| {{NPC map|npcname=Squire|npcid=3798|mapID=28|plane=0|x=2630|y=2656|width=250|height=250|type=pin}}
| Ship from Port Sarim<br>void knight seal
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|1000*{{GEP|fire rune}}-1000*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|1000*{{GEP|water rune}}-1000*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|1000*{{GEP|air rune}}-1000*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|1000*{{GEP|earth rune}}-1000*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|1000*{{GEP|mind rune}}-1000*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|1000*{{GEP|body rune}}-1000*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|300*{{GEP|chaos rune}}-300*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|100*{{GEP|death rune}}-100*{{GEValue|Death rune}}|0}}}}
| {{Members|yes}}
|-
| Magic Guild Store - Runes and Staves
| {{Map|mtype=square|2595,3087|width=250|height=250|plane=1}}
| Home Teleport to Yanille lodestone<br>Watchtower Teleport after completed hard Ardougne achievements and changed the destination
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|1000*{{GEP|fire rune}}-1000*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|1000*{{GEP|water rune}}-1000*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|1000*{{GEP|air rune}}-1000*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|1000*{{GEP|earth rune}}-1000*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|1000*{{GEP|mind rune}}-1000*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|1000*{{GEP|body rune}}-1000*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|300*{{GEP|chaos rune}}-300*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|1000*{{GEP|death rune}}-1000*{{GEValue|Death rune}}|0}}+
{{#ifexpr:{{GEValue|Nature rune}}<{{GEP|nature rune}}|300*{{GEP|nature rune}}-300*{{GEValue|Nature rune}}|0}}+
{{#ifexpr:{{GEValue|Law rune}}<{{GEP|law rune}}|100*{{GEP|law rune}}-100*{{GEValue|Law rune}}|0}}+
{{#ifexpr:{{GEValue|Blood rune}}<{{GEP|blood rune}}|100*{{GEP|blood rune}}-100*{{GEValue|Blood rune}}|0}}+
{{#ifexpr:{{GEValue|Soul rune}}<{{GEP|soul rune}}|100*{{GEP|soul rune}}-100*{{GEValue|Soul rune}}|0}}}}
| {{Members|yes}}
|-
| Baba Yaga's Magic Shop
| {{Map|mtype=square|x=2083|y=3931|width=250|height=250}}
| Home Teleport to Lunar Isle lodestone<br>Seal of passage
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|1000*{{GEP|fire rune}}-1000*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|1000*{{GEP|water rune}}-1000*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|1000*{{GEP|air rune}}-1000*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|1000*{{GEP|earth rune}}-1000*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|1000*{{GEP|mind rune}}-1000*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|1000*{{GEP|body rune}}-1000*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|300*{{GEP|chaos rune}}-300*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|300*{{GEP|death rune}}-300*{{GEValue|Death rune}}|0}}+
{{#ifexpr:{{GEValue|Nature rune}}<{{GEP|nature rune}}|300*{{GEP|nature rune}}-300*{{GEValue|Nature rune}}|0}}+
{{#ifexpr:{{GEValue|Law rune}}<{{GEP|law rune}}|100*{{GEP|law rune}}-100*{{GEValue|Law rune}}|0}}+
{{#ifexpr:{{GEValue|Blood rune}}<{{GEP|blood rune}}|100*{{GEP|blood rune}}-100*{{GEValue|Blood rune}}|0}}+
{{#ifexpr:{{GEValue|Astral rune}}<{{GEP|astral rune}}|100*{{GEP|astral rune}}-100*{{GEValue|Astral rune}}|0}}+
{{#ifexpr:{{GEValue|Soul rune}}<{{GEP|soul rune}}|100*{{GEP|soul rune}}-100*{{GEValue|Soul rune}}|0}}}}
| {{Members|yes}}
|-
| Tutab's Magical Market
| {{NPC map|npcname=Tutab|npcid=1435|mapID=28|plane=0|x=2757|y=2770|width=250|height=250|type=pin}}
| Ape Atoll Teleport<br>Fairy ring {{fairycode|clr}} to Ape Atoll
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|1000*{{GEP|fire rune}}-1000*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|1000*{{GEP|water rune}}-1000*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|1000*{{GEP|air rune}}-1000*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|1000*{{GEP|earth rune}}-1000*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Law rune}}<{{GEP|law rune}}|100*{{GEP|law rune}}-100*{{GEValue|Law rune}}|0}}}}
| {{Members|yes}}
|-
{{#vardefine:postquestvalue|{{#expr:
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|1000*{{GEP|fire rune}}-1000*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|1000*{{GEP|water rune}}-1000*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|1000*{{GEP|air rune}}-1000*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|1000*{{GEP|earth rune}}-1000*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|1000*{{GEP|mind rune}}-1000*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|300*{{GEP|chaos rune}}-300*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|100*{{GEP|death rune}}-100*{{GEValue|Death rune}}|0}}+
{{#ifexpr:{{GEValue|Blood rune}}<{{GEP|blood rune}}|100*{{GEP|blood rune}}-100*{{GEValue|Blood rune}}|0}}}}}}
| Battle Runes
| {{NPC map|npcname=Mage of Zamorak|npcid=2257|mapID=28|plane=0|x=3106|y=3558|width=250|height=250|type=pin}}
| Home Teleport to Edgeville lodestone<br>Wilderness sword 1 or better
| data-sort-value="{{#var:postquestvalue}}" | After Enter the Abyss miniquest:

{{Coins|{{#var:postquestvalue}}}}

Before Enter the Abyss miniquest:

{{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|100*{{GEP|fire rune}}-100*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|100*{{GEP|water rune}}-100*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|100*{{GEP|air rune}}-100*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|100*{{GEP|earth rune}}-100*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|100*{{GEP|mind rune}}-100*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|100*{{GEP|body rune}}-100*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|30*{{GEP|chaos rune}}-30*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|30*{{GEP|death rune}}-30*{{GEValue|Death rune}}|0}}}}
| {{Members|yes}}
|-
| Lundail's Arena-side Rune Shop
| {{NPC map|npcname=Lundail|npcid=903|mapID=6|plane=0|x=3110|y=10359|width=250|height=250|type=pin}}
| Edgeville teleport lever<br>Ardougne teleport lever<br>Slayer cape teleport to Mandrith {{chat options|1 Mandrith}}
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|1000*{{GEP|fire rune}}-1000*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|1000*{{GEP|water rune}}-1000*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|1000*{{GEP|air rune}}-1000*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|1000*{{GEP|earth rune}}-1000*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|1000*{{GEP|mind rune}}-1000*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|1000*{{GEP|body rune}}-1000*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|300*{{GEP|chaos rune}}-300*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|300*{{GEP|death rune}}-300*{{GEValue|Death rune}}|0}}+
{{#ifexpr:{{GEValue|Nature rune}}<{{GEP|nature rune}}|300*{{GEP|nature rune}}-300*{{GEValue|Nature rune}}|0}}+
{{#ifexpr:{{GEValue|Law rune}}<{{GEP|law rune}}|100*{{GEP|law rune}}-100*{{GEValue|Law rune}}|0}}+
{{#ifexpr:{{GEValue|Cosmic rune}}<{{GEP|cosmic rune}}|100*{{GEP|cosmic rune}}-100*{{GEValue|Cosmic rune}}|0}}}}
| {{Members|no}}
|-
| Rune Shop (Anachronia)
| {{NPC map|npcname=Rune store assistant|npcid=26413|mapID=28|plane=0|x=3894|y=4285|width=250|height=250|type=pin}}
| Home Teleport to Anachronia lodestone
| {{Coins|
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|fire rune}}|300*{{GEP|fire rune}}-300*{{GEValue|Fire rune}}|0}}+
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|water rune}}|300*{{GEP|water rune}}-300*{{GEValue|Water rune}}|0}}+
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|air rune}}|300*{{GEP|air rune}}-300*{{GEValue|Air rune}}|0}}+
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|earth rune}}|300*{{GEP|earth rune}}-300*{{GEValue|Earth rune}}|0}}+
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|mind rune}}|100*{{GEP|mind rune}}-100*{{GEValue|Mind rune}}|0}}+
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|body rune}}|100*{{GEP|body rune}}-100*{{GEValue|Body rune}}|0}}+
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|chaos rune}}|30*{{GEP|chaos rune}}-30*{{GEValue|Chaos rune}}|0}}+
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|death rune}}|10*{{GEP|death rune}}-10*{{GEValue|Death rune}}|0}}}}
| {{Members|yes}}
|}

==Runes==
{| class="wikitable sortable align-right-3 align-right-2 autosort=2,d"
! colspan="1" |Item
! colspan="1" |Profit/Loss per item
! colspan="1" |Total profit/loss
|-
|{{mmgreq|Air rune}}
|{{coinsSort|{{GEP|Air rune}}-17}}
|{{coinsSort|({{GEP|Air rune}}-17)*7500}}
|-
|{{mmgreq|Mind rune}}
|{{coinsSort|{{GEP|Mind rune}}-17}}
|{{coinsSort|({{GEP|Mind rune}}-17)*5700}}
|-
|{{mmgreq|Water rune}}
|{{coinsSort|{{GEP|Water rune}}-17}}
|{{coinsSort|({{GEP|Water rune}}-17)*7500}}
|-
|{{mmgreq|Earth rune}}
|{{coinsSort|{{GEP|Earth rune}}-17}}
|{{coinsSort|({{GEP|Earth rune}}-17)*7500}}
|-
|{{mmgreq|Fire rune}}
|{{coinsSort|{{GEP|Fire rune}}-17}}
|{{coinsSort|({{GEP|Fire rune}}-17)*7500}}
|-
|{{mmgreq|Body rune}}
|{{coinsSort|{{GEP|Body rune}}-16}}
|{{coinsSort|({{GEP|Body rune}}-16)*4700}}
|-
|{{mmgreq|Cosmic rune}}
|{{coinsSort|{{GEP|Cosmic rune}}-232}}
|{{coinsSort|({{GEP|Cosmic rune}}-232)*400}}
|-
|{{mmgreq|Chaos rune}}
|{{coinsSort|{{GEP|Chaos rune}}-140}}
|{{coinsSort|({{GEP|Chaos rune}}-140)*1920}}
|-
|{{mmgreq|Astral rune}}
|{{coinsSort|{{GEP|Astral rune}}-220}}
|{{coinsSort|({{GEP|Astral rune}}-220)*100}}
|-
|{{mmgreq|Nature rune}}
|{{coinsSort|{{GEP|Nature rune}}-372}}
|{{coinsSort|({{GEP|Nature rune}}-372)*1200}}
|-
|{{mmgreq|Law rune}}
|{{coinsSort|{{GEP|Law rune}}-378}}
|{{coinsSort|({{GEP|Law rune}}-378)*700}}
|-
|{{mmgreq|Death rune}}
|{{coinsSort|{{GEP|Death rune}}-310}}
|{{coinsSort|({{GEP|Death rune}}-310)*1900}}
|-
|{{mmgreq|Blood rune}}
|{{coinsSort|{{GEP|Blood rune}}-550}}
|{{coinsSort|({{GEP|Blood rune}}-550)*400}}
|-
|{{mmgreq|Soul rune}}
|{{coinsSort|{{GEP|Soul rune}}-410}}
|{{coinsSort|({{GEP|Soul rune}}-410)*300}}
|}
