# Money making guide/Killing the Magister

Bron: https://runescape.wiki/w/Money_making_guide/Killing_the_Magister (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37290669 · 2026-11-23
Categorieën: MMG/Combat

{{Mmgtable
|Define variables = {{#vardefine:elid|{{#expr:{{GEP|Khopesh of Elidinis}}-{{GEP|Off-hand khopesh of the Kharidian}}}}}}
{{#vardefine:tume|{{#expr:{{GEP|Khopesh of Tumeken}}-{{GEP|Khopesh of the Kharidian}}}}}}
{{#vardefine:best_khopesh|{{#ifexpr:{{#var:elid}}>{{#var:tume}}|Khopesh of Elidinis|Khopesh of Tumeken}}}}
{{#vardefine:input_khopesh|{{#ifexpr:{{#var:elid}}>{{#var:tume}}|Off-hand khopesh of the Kharidian|Khopesh of the Kharidian}}}}
|Activity = Killing the Magister
|Image = 
|Skill = * {{mmgreq|Slayer|95}} 
* {{mmgreq|or|{{mmgreq|Attack|90}}, {{mmgreq|Ranged|90}}, {{mmgreq|Magic|90}}, or {{mmgreq|Necromancy|90}}|required=recommended}}
* {{mmgreq|Defence|90|required=recommended}}
* {{mmgreq|Herblore|96|required=recommended}}
* {{mmgreq|Prayer|95|required=recommended}}
* {{mmgreq|Summoning|87|required=recommended}}
|Item = * {{mmgreq|Recommended equipment for PvM|txt=Tier 90+ weaponry|pic=Noxious staff}}
* {{mmgreq|Recommended equipment for PvM|txt=Tier 80+ armour|pic=Anima core body of Seren}}
* {{mmgreq|Luck of the Dwarves|txt=Tier 4 luck}}
* {{mmgreq|Enhanced Excalibur|required=recommended}}
* Multiple {{mmgreq|Vital spark drop enhancer|required=recommended}} to increase profit
|Quest = * {{mmgreq|Icthlarin's Little Helper}}
|Experience1 = Combat
|Experience1num = 17667
|Experience2 = Constitution
|Experience2num = 5834
|isperkill = y
|kph = 80
|Input1 = Key to the Crossing
|Input1num = 1
|Input2 = Overload flask (6)
|Input2isph = y
|Input2num = 2
|Input2value = {cvexpr¦{potioncost¦overload¦2}¦+¦{GEP¦Potion flask} }
|Input3 = Super restore flask (6)
|Input3isph = y
|Input3num = 5
|Input4 = Saradomin brew (4)
|Input4isph = y
|Input4num = 50
|Input5 = Rocktail
|Input5isph = y
|Input5num = 150
|Input6 = Smoke nihil pouch
|Input6isph = y
|Input6num = 0.67
|Input7 = {{#var:input_khopesh}}
|Input7num = 1/30 * 1/17
|Input8 = Vital spark drop enhancer
|Input8num = 15/32
|Input8value = 0
|Input9 = Coins
|Input9num = 1100000
|Input9value = 1
|Input9isph = y
|Input9note = Gear repair
|Input10 = Scrimshaw of the elements
|Input10num = 0.33
|Input10isph = y
|Input11 = Weapon poison+++ flask (6)
|Input11num = 0.83
|Input11isph = y
|Output1 = {{#var:best_khopesh}}
|Output1num = 1/30 * 1/17
|Output2 = Key to the Crossing
|Output2num = 1/126
|Output3 = Gloves of passage
|Output3num = 1/495
|Output4 = Dragon platelegs
|Output4num = 2/128
|Output5 = Dragon plateskirt
|Output5num = 2/128
|Output6 = Ranarr seed
|Output6num = 3*10/128
|Output7 = Toadflax seed
|Output7num = 3*7/128
|Output8 = Large bladed rune salvage
|Output8num = 3*6/128
|Output9 = Huge plated rune salvage
|Output9num = 3*8/128
|Output10 = Coins
|Output10num = 125000*12/128
|Output10value = 1
|Output11 = Corrupted magic logs
|Output11num = 100*10/128
|Output12 = Dragon arrowheads
|Output12num = 250*6/128
|Output13 = Weapon poison++ (3)
|Output13num = 3*6/128
|Output14 = Crystal key
|Output14num = 2*5/128
|Output15 = Crushed nest
|Output15num = 20*10/128
|Output16 = Feather of Ma'at
|Output16num = 100*6/128
|Output17 = Dragonstone
|Output17num = 10*8/128
|Output18 = Platinum stone spirit
|Output18num = 5*7/128
|Output19 = Water talisman
|Output19num = 15*5/128
|Output20 = Battlestaff
|Output20num = 15*8/128
|Output21 = Onyx bolt tips
|Output21num = 25*6/128
|Output22 = Vital spark
|Output22num = 15*4/128 * 2
|Location = Sophanem Slayer dungeon
|Category = Combat/High
|Intensity = High
|Details = The profit rate assumes {{#var:kph}} kills per hour making a {{#var:best_khopesh}} with the scraps of scripture received from phylacteries as it is presently the more valuable of the two. If making the other khopesh, this will reduce the hourly profit by {{Coins|{{#expr:abs(({{#var:tume}} - {{#var:elid}})*0.00196078431*60) round 0}}}}. Your actual profit may be higher or lower depending on your speed. A guide on how to kill the Magister can be found here.

The level 115 Slayer requirement is boostable; wilder pies can be used to kill the Magister if you have less than 115 Slayer.

Vital spark drop enhancers are highly recommended here as they will increase the amount of vital sparks received.
}}
