# Money making guide/Mage Training Arena

Bron: https://runescape.wiki/w/Money_making_guide/Mage_Training_Arena (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36473874 · 2024-08-01
Categorieën: MMG/Skilling

{{MMGWarning|The trade volume of all infinity robe armour is very low. It may take several days to sell a single item.}}
{{Mmgtable
|Activity = Earning Pizazz points
|Define variables = * {{#vardefine:telekinetic needed|120}}
* {{#vardefine:telekinetic points per minute|3}}
* {{#vardefine:telekinetic law per point|2.2}}
* {{#vardefine:telekinetic law|{{#expr:{{#var:telekinetic law per point}}*{{#var:telekinetic needed}}}}}}
* {{#vardefine:telekinetic xp per point|166}}
* {{#vardefine:telekinetic xp|{{#expr:{{#var:telekinetic xp per point}}*{{#var:telekinetic needed}}}}}}
* {{#vardefine:time in telekinetic|{{#expr:{{#var:telekinetic needed}}/{{#var:telekinetic points per minute}}}}}}
* {{#vardefine:alchemist needed|120}}
* {{#vardefine:alchemist points per minute|4}}
* {{#vardefine:alchemist nature per point|4}}
* {{#vardefine:alchemist nature|{{#expr:{{#var:alchemist nature per point}}*{{#var:alchemist needed}}}}}}
* {{#vardefine:alchemist xp per point|400}}
* {{#vardefine:alchemist xp|{{#expr:{{#var:alchemist xp per point}}*{{#var:alchemist needed}}}}}}
* {{#vardefine:time in alchemist|{{#expr:{{#var:alchemist needed}}/{{#var:alchemist points per minute}}}}}}
* {{#vardefine:enchantment needed|1200}}
* {{#vardefine:enchantment points per minute|216}}
* {{#vardefine:enchantment cosmic per point|0.08}}
* {{#vardefine:enchantment law per point|0.08}}
* {{#vardefine:enchantment cosmic|{{#expr:{{#var:enchantment cosmic per point}}*{{#var:enchantment needed}}}}}}
* {{#vardefine:enchantment law|{{#expr:{{#var:enchantment law per point}}*{{#var:enchantment needed}}}}}}
* {{#vardefine:enchantment xp per point|10}}
* {{#vardefine:enchantment xp|{{#expr:{{#var:enchantment xp per point}}*{{#var:enchantment needed}}}}}}
* {{#vardefine:time in enchantment|{{#expr:{{#var:enchantment needed}}/{{#var:enchantment points per minute}}}}}}
* {{#vardefine:graveyard needed|120}}
* {{#vardefine:graveyard points per minute|5}}
* {{#vardefine:graveyard nature per point|1}}
* {{#vardefine:graveyard nature|{{#expr:{{#var:graveyard nature per point}}*{{#var:graveyard needed}}}}}}
* {{#vardefine:graveyard xp per point|10}}
* {{#vardefine:graveyard xp|{{#expr:{{#var:graveyard xp per point}}*{{#var:graveyard needed}}}}}}
* {{#vardefine:time in graveyard|{{#expr:{{#var:graveyard needed}}/{{#var:graveyard points per minute}}}}}}
* {{#vardefine:total time|{{#expr:{{#var:time in telekinetic}}+{{#var:time in alchemist}}+{{#var:time in enchantment}}+{{#var:time in graveyard}}}}}}
* {{#vardefine:total xp|{{#expr:{{#var:telekinetic xp}}+{{#var:alchemist xp}}+{{#var:enchantment xp}}+{{#var:graveyard xp}}}}}}
* {{#vardefine:total law|{{#expr:{{#var:telekinetic law}}+{{#var:enchantment law}}}}}}
* {{#vardefine:total nature|{{#expr:{{#var:alchemist nature}}+{{#var:graveyard nature}}}}}}
* {{#vardefine:total cosmic|{{#expr:{{#var:enchantment cosmic}}}}}}
* {{#vardefine:hourly ratio|{{#expr:60 / {{#var:total time}}}}}}
|Image = 
|Skill = * {{mmgreq|Magic|33}} for Telekinetic Grab
* {{mmgreq|Magic|87|required=recommended}} for Lvl-6 Enchant
|Item = *
* {{mmgreq|Lava battlestaff|required=recommended}}
* {{mmgreq|Mud battlestaff|required=recommended}}
* {{mmgreq|Air battlestaff|required=recommended}}
* {{mmgreq|Mobile|required=recommended}}
|Experience1 = Magic
|Experience1num = {{#var:total xp}} * {{#var:hourly ratio}}
|Input1 = Law rune
|Input1num = {{#var:total law}} * {{#var:hourly ratio}}
|Input2 = Nature rune
|Input2num = {{#var:total nature}} * {{#var:hourly ratio}}
|Input3 = Cosmic rune
|Input3num = {{#var:total cosmic}} * {{#var:hourly ratio}}
|Output1 = Infinity boots
|Output1num = {{#var:hourly ratio}}
|Output1note = Infinity boots have higher trade volume and value than other items purchasable with pizazz points as they are required for a master clue step
|Location = Mage Training Arena
|Category = Gathering
|Members = Yes
|Intensity = High
|Exclude = Yes
|Details = You will need to complete all 4 Mage arena minigames to earn the 4 types of pizazz points required to buy items from the Mage Training Arena reward shop. See the Mage Training Arena page for details on how to optimise each minigame.
}}
