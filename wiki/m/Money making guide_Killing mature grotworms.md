# Money making guide/Killing mature grotworms

Bron: https://runescape.wiki/w/Money_making_guide/Killing_mature_grotworms (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36503903 · 2024-08-26
Categorieën: MMG/Combat

{{Mmgtable
|Activity = Killing mature grotworms
|Image = 
|Skill =
* {{mmgreq|required=recommended|Ranged|80}}
* {{mmgreq|Magic|55}} 
* {{mmgreq|required=recommended|Agility|50}} 
|Item =
* {{mmgreq|Recommended equipment for PvM/Ranged|txt=Tier 70+ Ranged weapon|pic=Crystal bow}}
* {{mmgreq|Recommended equipment for PvM/Ranged|txt=Tier 70+ Ranged armour|pic=Armadyl chestplate}}
|Quest =
* {{mmgreq|required=recommended|Song from the Depths}} 
|Define variables = 
{{#vardefine:hla num perkill|(6 + 10 + 7 + 3 + 3 + 3)/128}}
{{#vardefine:salvage coins|
	6/128 * {{Alch|Medium plated adamant salvage}} +
    10/128 * {{Alch|Small plated adamant salvage}} +
    7/128 * {{Alch|Tiny plated rune salvage}} +
    3/128 * {{Alch|Tiny spiky rune salvage}} +
	3/128 * {{Alch|Medium bladed rune salvage}} +
    3/128 * {{Alch|Tiny blunt rune salvage}}
}}
|Experience1 = Combat
|Experience1num = 661
|Experience2 = Constitution
|Experience2num = 218.1
|Experience3 = Magic
|Experience3num = {{#var:hla num perkill}} * 65
|isperkill = y
|kph = 180
|Input1 = Nature rune
|Input1num = {{#var:hla num perkill}} * 1
|Input2 = Fire rune
|Input2num = {{#var:hla num perkill}} * 5
|Output1 = Runite stone spirit
|Output1num = 9/128
|Output2 = Saradomin brew (2)
|Output2num = 5/128
|Output3 = Royal dragonhide
|Output3num = 4/128
|Output4 = Flax
|Output4num = (50+100)/2 * 5/128
|Output5 = Coins
|Output5num = 10/128 * 5000
|Output5value = 1
|Output6 = Coins
|Output6num = {{#var:salvage coins}}
|Output6value = 1
|Output6note = Gained from casting High Level Alchemy on salvage drops
|Output7 = Fellstalk seed
|Output7num = 3/128 * 2
|Category = Combat/Mid
|Intensity = High
|Details = 
The profit rate assumes {{#var:kph}} kills per hour. Your actual profit may be higher or lower depending on your speed.

Mature grotworms are found in the bottom level of the Grotworm Lair, which can be accessed by either a long trek through the cave, or a shortcut requiring 50 Agility. Alternatively, players can teleport directly to the grotworms using Remora's necklace teleport after completing Song from the Depths. The grotworms are level 98 and have 12500 life points, so they are much harder to kill than they used to be. They are weak to bolts so it may be worth it to use Ranged against them, but a Magic weapon above level 70 (such as a Staff of light or Polypore staff) is also fairly effective. Consider using Soul Split or a bunyip, but the grotworms also drop two un-noted sharks commonly.

Mature grotworms drop adamant and rune very often. It's best to use High Level Alchemy on these drops to avoid banking too often. Alternatively, players can bring a spring cleaner. They also drop royal dragonhide and varying herbs and seeds uncommonly. If you pick up all these items, you'll generally have to bank about once per hour.
}}
