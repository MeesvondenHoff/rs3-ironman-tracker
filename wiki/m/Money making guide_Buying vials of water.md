# Money making guide/Buying vials of water

Bron: https://runescape.wiki/w/Money_making_guide/Buying_vials_of_water (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37034878 · 2026-05-06
Categorieën: MMG/Recurring

{{Mmgtable recurring
|Activity = Buying vial of water and Bomb vial
|Image = 
|Activity Time = 4
|Recurrence Time = 1 week
|Skill = None
|Item = {{mmgreq|Karamja gloves 3|required=recommended}} for teleportation
|Quest = 
* {{mmgreq|Plague's End}}
* {{mmgreq|Horror from the Deep}}
* {{mmgreq|Shilo Village}}
* {{mmgreq|Ancient Awakening}}
|Other = Granny Rowan's Supplies shop requires tier 2 of the Botanist's Workbench
|Other Benefits = None
|Define variables =
{{#vardefine:Vial of water total stock|38150}}
{{#vardefine:Bomb vial total stock|900}}

|Input1 = Coins
|Input1num = {{#expr:0
{{#ifexpr:{{GEValue|Vial of water}}<{{GEP|Vial of water}}|+{{#var:Vial of water total stock}}*{{GEValue|Vial of water}}}}
{{#ifexpr:{{GEValue|Bomb vial}}<{{GEP|Bomb vial}}|+{{#var:Bomb vial total stock}}*{{GEValue|Bomb vial}}}}}}
|Input1value = 1
|Output1 = Vial of water
|Output1num = {{#ifexpr:{{GEValue|Vial of water}}<{{GEP|Vial of water}}|{{#var:Vial of water total stock}}|0}}
|Output1note = {{#ifexpr:{{GEValue|Vial of water}}>={{GEP|Vial of water}}|Not currently profitable}}
|Output2 = Bomb vial
|Output2num = {{#ifexpr:{{GEValue|Bomb vial}}<{{GEP|Bomb vial}}|{{#var:Bomb vial total stock}}|0}}
|Output2note = {{#ifexpr:{{GEValue|Bomb vial}}>={{GEP|Bomb vial}}|Not currently profitable}}
|Location = Lady Meilyr, Jatix, Jossik, Obli, Granny Rowan
|Category = Collecting
|Details = Vials of water are used in Herblore, and are always in demand on the Grand Exchange. They are much cheaper in the shops than on the Grand Exchange, so a profit can be made easily by buying vial of water from the shops and selling on the Grand Exchange.
With the addition of bomb vials that can be bought from Jatix in Taverley, Lady Meilyr in Prifddinas and Granny Rowan in Fort Forinthry one can significantly increase profit at little to no time cost.

1. Teleport to the Taverley lodestone and head south-east to Jatix. <br>
2. Teleport to the Prifddinas lodestone (must have completed Plague's End) and head north to Lady Meilyr. <br>
3. Use the Lighthouse Teleport (must have completed Horror from the Deep) and head upstairs to  Jossik.<br>
4. Use the Juju teleport spiritbag (must have completed Shilo Village) and head west into Shilo Village to Obli (general store). For a faster route, if you have Karamja gloves 3, use its teleport and walk south from the gem mine.<br>
5. Teleport to the Fort Forinthry lodestone and head north to the Botanist's Workbench, trade with Granny Rowan<br>
Profit can be slightly increased by buying white berries, limpwurt roots, and unicorn horn dust as well. It takes nearly a week (6 days and 16 hours) to get stock back up to 40 vial of water packs.}}

==Stores==
{| class="wikitable lighttable sortable autosort=4,d"
|-
! Store
! class="unsortable" | Map
! class="unsortable" | Transportation
|-
| Taverley - Jatix
| {{NPC map|npcname=Jatix|npcid=14854|x=2919|y=3431}}
| Home Teleport to Taverley lodestone
|-
| Prifddinas - Lady Meilyr
| {{NPC map|npcname=Lady Meilyr|npcid=20286|x=2236|y=3432}}
| Home Teleport to Prifddinas lodestone head north
|-
| Lighthouse - Jossik
| {{NPC map|npcname=Jossik|npcid=1334|x=2509|y=3639|plane=1}}
| Lighthouse Teleport head upstairs
|-
| Shilo Village
| {{NPC map|npcname=Obli|npcid=516|x=2824|y=2959}}
| Karamja gloves 3 or Juju teleport spiritbag or Slayer cape (Duradel) 
|-
| Granny Rowan's Supplies
| {{Map|mtype=square|x=3300|y=3568|r=7}}
| Home Teleport to Fort Forinthry lodestone<br> Fort Forinthry Teleport for direct teleport to centre of Fort Forinthry
|}
