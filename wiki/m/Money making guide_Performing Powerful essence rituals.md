# Money making guide/Performing Powerful essence rituals

Bron: https://runescape.wiki/w/Money_making_guide/Performing_Powerful_essence_rituals (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36940429 · 2026-02-16

{{Mmgtable
|Define variables = {{#vardefine:ritual_ticks|{{#expr:166}}}}
{{#vardefine:ritual_seconds|{{#expr:0.6*{{#var:ritual_ticks}}}}}}
{{#vardefine:max_essence|{{#expr:1164}}}}
{{#vardefine:max_ectoplasm|{{#expr:58}}}}
{{#vardefine:ritual_lcm|{{#expr:36}}}}
{{#vardefine:total_rituals|{{#expr:floor(3600/{{#var:ritual_seconds}})}}}}
{{#vardefine:xp_per_ritual|{{#expr:8840}}}}
{{#vardefine:pure_essence_per_lcm|{{#expr:28800}}}}
{{#vardefine:regular_ink_per_lcm|{{#expr:22}}}}
{{#vardefine:greater_ink_per_lcm|{{#expr:64}}}}
{{#vardefine:powerful_ink_per_lcm|{{#expr:32}}}}
{{#vardefine:ectoplasm_per_lcm|{{#expr:24}}}}
{{#vardefine:basic_candle_per_lcm|{{#expr:60}}}}
|Activity = Performing powerful essence rituals
|Image = 
|Skill = * {{mmgreq|Necromancy|95}}
|Item = * {{mmgreq|Alteration necklace}}
* {{mmgreq|Necromancy cape|required=recommended}}
|Quest = * {{mmgreq|Necromancy!}}
|Experience1 = Necromancy
|Experience1num = {{#var:xp_per_ritual}}*{{#var:total_rituals}}
|Input1 = Pure essence
|Input1num = {{#var:pure_essence_per_lcm}}*{{#var:total_rituals}}/{{#var:ritual_lcm}}
|Input2 = Regular ghostly ink
|Input2num = {{#var:regular_ink_per_lcm}}*{{#var:total_rituals}}/{{#var:ritual_lcm}}
|Input3 = Greater ghostly ink
|Input3num = {{#var:greater_ink_per_lcm}}*{{#var:total_rituals}}/{{#var:ritual_lcm}}
|Input4 = Powerful ghostly ink
|Input4num = {{#var:powerful_ink_per_lcm}}*{{#var:total_rituals}}/{{#var:ritual_lcm}}
|Input5 = Ectoplasm
|Input5num = {{#var:ectoplasm_per_lcm}}*{{#var:total_rituals}}/{{#var:ritual_lcm}}
|Input6 = Basic ritual candle
|Input6num = {{#var:basic_candle_per_lcm}}*{{#var:total_rituals}}/{{#var:ritual_lcm}}
|Input6value = 3
|Output1 = Impure essence
|Output1num = {{#var:total_rituals}}*{{#var:max_essence}}
|Output2 = Ectoplasm
|Output2num = {{#var:total_rituals}}*{{#var:max_ectoplasm}}
|Location = Ungael ritual site ritual site
|Category = Processing
|Members = Yes
|Intensity = Low
|Details = At level 95 Necromancy, players can perform Powerful essence rituals to create Impure essence, an important ingredient used in Runecrafting Necrotic runes for Necromancy combat.

The ritual lasts for {{#var:ritual_ticks}} ticks, which means that if disturbances are ignored a ritual can be completed every {{#var:ritual_seconds}} seconds. This allows a player to complete a maximum of {{#expr:floor(3600/{{#var:ritual_seconds}})}} rituals per hour. 

The lowest common multiple for the glyphs of the ritual is {{#var:ritual_lcm}}. This is the number of rituals at which all glyphs will be fully used without leaving any on the ritual floor, assuming that ritual components are only repaired when they reach 0 durability. For maximizing the use of each glyph drawn, it is recommended to complete rituals in batches of the glyph lowest common multiple number ({{#var:ritual_lcm}} is this case).

The maximum number of essence per ritual is {{#var:max_essence}}, which requires the following:
* Place 3 {{Plink|Multiply III}} glyphs on the ritual site ({{Skill clickpic|Necromancy|103}} required but can be boosted)
* Wear an Alteration necklace
* Wear a Necromancy cape attuned to {{Plink|Multiply III}} ({{Skill clickpic|Necromancy|103}} required)}}
