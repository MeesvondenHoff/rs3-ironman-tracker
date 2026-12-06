# Money making guide/Making super prayer potions

Bron: https://runescape.wiki/w/Money_making_guide/Making_super_prayer_potions (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37293001 · 2026-11-24
Categorieën: MMG/Skilling

{{MMGWarning|Very low trading volumes}}
{{Mmgtable
|Activity        = Making super prayer potions
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Super prayer (3)|4/3}}>{{GEP|Super prayer (4)}}|3|4}}}}
|Image           = 
|Skill           = 
* {{mmgreq|Herblore|94}}
* {{mmgreq|Magic|89|required=recommended}}
* {{mmgreq|Dungeoneering|49|required=recommended}} 
|Item = 
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Quest           = 
* {{mmgreq|Lunar Diplomacy}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}}*270}}
|Experience2 = Magic
|Experience2num = {{#expr:{{#var:rate}}*89*1/28*(1 - 0.15) round 2}}
|Input1          = Prayer potion (3)
|Input1num       = {{#vardefineecho:rate|2200}}
|Input2          = Wyvern bones
|Input2num       = {{#expr:{{#var:rate}} * (1 - 0.15)}}
|Input3 = Law rune
|Input3num = {{#expr:{{#var:rate}} * (1 - 0.15) * 1/28}}
|Input4 = Astral rune
|Input4num = {{#expr:{{#var:rate}} * (1 - 0.15) * 1/14}}
|Input5 = Botanist's amulet
|Input5value = {{GEP|Botanist's amulet (new)}}
|Input5num = {{#expr:{{#var:rate}}/100}}
|Output1         = Super prayer ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location        = 
|Category        = Processing
|Members         = Yes
|Intensity       = Moderate
|Exclude = Yes
|Details         =  The rates assume {{#var:rate}} potions are mixed per hour with the scroll of cleansing, modified botanist mask, 3 pieces of the factory outfit and botanist's amulets. Always make sure to check prices before you invest heavily into the method.

==Grinding wyvern bones==
Before being able to start making potions you will need to create Ground wyvern bones. 

The most effective way of doing this is using Telekinetic Grind:
# Create a Preset of 28 Wyvern bones in your inventory, and a Small rune pouch or better in your pocket slot with law runes and astral runes on Preset 1 or 2
# Then Keybind Telekinetic Grind onto the same Key as your preset
# Go to an Empty world with lowest ping, and move your bag interface so its next to the bank (so its minimal mouse movement)
# Then Press Preset, press again, click a Wyvern bones, immediately click the bank
# Repeat the previous step until all desired Ground wyvern bones are created

The guide has assumed that it will take you 5 seconds to do an inventory, in reality 2-3 second inventories are very manageable.

==Mixing ingredients==
It is possible to mix potions at a rate of 3,000 per hour with bank presets and menu entry swaps. This guide has assumed 2,500 per hour, reduced to 2,200 because of the time spent grinding wyvern bones.

Super prayer (3) sells for {{coins|{{GEP|Super prayer (3)}}}} and super prayer (4) sells for {{coins|{{GEP|Super prayer (4)}}}}, so it is currently best to sell as super prayer ({{#var:dose}}).

==Profit rate==
Each item that is missing will result in less profit. 
Rates are as follows:
* Scroll of Cleansing - {{coins|{{GEP|Wyvern bones|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Wyvern bones|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Super prayer ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of Factory outfit - {{coins|{{GEP|Super prayer ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Super prayer ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}}
}}
