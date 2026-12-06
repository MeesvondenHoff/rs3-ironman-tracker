# Money making guide/Killing Nex, Angel of Death

Bron: https://runescape.wiki/w/Money_making_guide/Killing_Nex,_Angel_of_Death (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37291604 · 2026-11-23
Categorieën: MMG/Combat

{{var|Output4|Intricate blood stained chest}}{{var|Output4num|1/4096}}{{var|Output5|Intricate ice chest}}{{var|Output5num|1/4096}}{{var|Output6|Intricate smoke-shrouded chest}}{{var|Output6num|1/4096}}{{var|Output7|Intricate shadow chest}}{{var|Output7num|1/4096}}{{var|Output8|Ascendri bolts (e)}}{{var|Output8num|65*3/44}}{{var|Output9|Crystal key}}{{var|Output9num|15*3/44}}{{var|Output10|Primal stone spirit}}{{var|Output10num|27.5*3/44}}{{var|Output11|Snapdragon seed}}{{var|Output11num|12*3/44}}{{var|Output12|Incandescent energy}}{{var|Output12num|2875*2/44}}{{var|Output13|Luminous energy}}{{var|Output13num|2875*1/44}}{{var|Output14|Eternal magic wood spirit}}{{var|Output14num|30.5*3/44}}{{var|Output15|Magic logs}}{{var|Output15num|575*3/44}}{{var|Output16|Onyx bolt tips}}{{var|Output16num|75*3/44}}{{var|Output17|Tiny spiky rune salvage}}{{var|Output17num|47.5*3/44}}{{var|Output18|Platinum stone spirit}}{{var|Output18num|22*3/44}}{{var|Output19|Large plated rune salvage}}{{var|Output19num|15*3/44}}{{var|Output20|Medium blunt rune salvage}}{{var|Output20num|27.5*3/44}}{{var|Output21|Sirenic scale}}{{var|Output21num|1.5*3/44}}{{var|Output22|Uncut dragonstone}}{{var|Output22num|42.5*3/44}}{{var|Output23|Uncut onyx}}{{var|Output23num|1*1/44}}{{var|Output24|Crystal triskelion}}{{var|Output24num|1*1/44}}{{var|Output24value|{{Average drop value|mob=Triskelion Treasures|raw=y}}}}
<tabber>
7-player=
{{#vardefine:players|7}}
{{#vardefine:weapchance| {{#expr:
   {{#ifexpr: {{#var:players}}>7 | 1/10000 | 1/85/{{#var:players}} }}  
}}}}
{{var|Output1|Wand of the praesul}}{{var|Output1num|{{#var:weapchance}}}}{{var|Output2|Imperium core}}{{var|Output2num|{{#var:weapchance}}}}{{var|Output3|Praesul codex}}{{var|Output3num|1/(36*{{min|{{#var:players}}|7}}) * (1-2*{{#var:weapchance}})}}{{var|nounique|{{#expr:(1-2*{{#var:weapchance}})*(1-1/(36*{{min|{{#var:players}}|7}}))}}}}
{{Mmgtable
|Activity = Killing Nex, Angel of Death (7-player)
|Version = 7-player
|Image = 
|Skill =* {{mmgreq|or|{{mmgreq|Attack|90}}, {{mmgreq|Ranged|90}}, {{mmgreq|Magic|90}}, or {{mmgreq|Necromancy|90}}|required=recommended}}
* {{mmgreq|Defence|90|required=recommended}}
* {{mmgreq|Summoning|96}} for Binding contract (ripper demon)
* {{mmgreq|Herblore|106|required=recommended}}
* {{mmgreq|Prayer|95}}
* {{mmgreq|Invention|89|required=recommended}}
|Item =
* {{mmgreq|Armoury|txt=T90+ armour, perked|pic=Augmented elite tectonic robe top}}
* {{mmgreq|Armoury|txt=T90+ weapon, perked|pic=Fractured Staff of Armadyl}}
* {{mmgreq|Erethdor's grimoire|required=recommended}}
* {{mmgreq|Enhanced Excalibur|required=recommended}}
* {{mmgreq|Shadow Realm shield|pic=Merciless kiteshield|txt=Tier 90+ shield}}
* {{mmgreq|Planted Feet}} switch with {{mmgreq|Aftershock|txt=aftershock 1|required=recommended}}
* {{mmgreq|Ring of vigour}}
* {{mmgreq|Frozen key}} if the door has not been permanently unlocked
|Quest =
|Other = A team of {{#var:players}} players
|Experience1 = Combat
|Experience1num = 150000/{{#var:players}}  
|Experience2 = Constitution
|Experience2num = 49500/{{#var:players}}
|isperkill = y
|kph = 22
|Input1 = Elder overload salve (6)
|Input1isph = y
|Input1num = 10/6
|Input1value = {potioncost¦elder overload salve}
|Input2 = Super restore flask (6)
|Input2isph = y
|Input2num = 12
|Input3 = Torn grimoire page
|Input3isph = y
|Input3num = 4/3
|Input4 = Summoning flask (6)
|Input4isph = y
|Input4num = 12
|Input5 = Binding contract (ripper demon)
|Input5num = 60/64
|Input5isph = y
|Input6 = Ripper Demon scroll (Death From Above)
|Input6isph = y
|Input6num = 300
|Input7 = Blue blubber jellyfish
|Input7isph = y
|Input7num = 150
|Input8 = Guthix rest flask (6)
|Input8isph = y
|Input8num = 40
|Input9 = Adrenaline renewal potion (4)
|Input9isph = y
|Input9num = 4
|Input9value = {potioncost¦adrenaline renewal_2} 
|Input11 = Coins
|Input11num = 500000
|Input11isph = y
|Input11value = 1
|Input11note = Gear repair

|Output1 = {{#var:Output1}}
|Output1num = {{#var:Output1num}}
|Output2 = {{#var:Output2}}
|Output2num = {{#var:Output2num}}
|Output3 = {{#var:Output3}}
|Output3num = {{#var:Output3num}}
|Output4 = {{#var:Output4}}
|Output4num = {{#var:Output4num}}
|Output5 = {{#var:Output5}}
|Output5num = {{#var:Output5num}}
|Output6 = {{#var:Output6}}
|Output6num = {{#var:Output6num}}
|Output7 = {{#var:Output7}}
|Output7num = {{#var:Output7num}}

|Output8 = {{#var:Output8}}
|Output8num = {{#expr:{{#var:Output8num}} * {{#var:nounique}}}}
|Output9 = {{#var:Output9}}
|Output9num = {{#expr:{{#var:Output9num}} * {{#var:nounique}}}}
|Output10 = {{#var:Output10}}
|Output10num = {{#expr:{{#var:Output10num}} * {{#var:nounique}}}}
|Output11 = {{#var:Output11}}
|Output11num = {{#expr:{{#var:Output11num}} * {{#var:nounique}}}}
|Output12 = {{#var:Output12}}
|Output12num = {{#expr:{{#var:Output12num}} * {{#var:nounique}}}}
|Output13 = {{#var:Output13}}
|Output13num = {{#expr:{{#var:Output13num}} * {{#var:nounique}}}}
|Output14 = {{#var:Output14}}
|Output14num = {{#expr:{{#var:Output14num}} * {{#var:nounique}}}}
|Output15 = {{#var:Output15}}
|Output15num = {{#expr:{{#var:Output15num}} * {{#var:nounique}}}}
|Output16 = {{#var:Output16}}
|Output16num = {{#expr:{{#var:Output16num}} * {{#var:nounique}}}}
|Output17 = {{#var:Output17}}
|Output17num = {{#expr:{{#var:Output17num}} * {{#var:nounique}}}}
|Output18 = {{#var:Output18}}
|Output18num = {{#expr:{{#var:Output18num}} * {{#var:nounique}}}}
|Output19 = {{#var:Output19}}
|Output19num = {{#expr:{{#var:Output19num}} * {{#var:nounique}}}}
|Output20 = {{#var:Output20}}
|Output20num = {{#expr:{{#var:Output20num}} * {{#var:nounique}}}}
|Output21 = {{#var:Output21}}
|Output21num = {{#expr:{{#var:Output21num}} * {{#var:nounique}}}}
|Output22 = {{#var:Output22}}
|Output22num = {{#expr:{{#var:Output22num}} * {{#var:nounique}}}}
|Output23 = {{#var:Output23}}
|Output23num = {{#expr:{{#var:Output23num}} * {{#var:nounique}}}}
|Output24 = {{#var:Output24}}
|Output24num = {{#expr:{{#var:Output24num}} * {{#var:nounique}}}}
|Output24value = {{#var:Output24value}}

|Location = Ancient prison
|Category = Combat/High
|Members = Yes
|Intensity = High
|Details = This profit rate assumes {{#var:kph}} kills an hour on a team of {{#var:players}} players and splitting all rare drops. Actual profit may be higher or lower depending on kill speed, drop rates, and the number of players on the team.

In a seven player encounter, the drop rate of a praesul codex is 1/252, while the wand of the praesul and imperium core are 1/595. Seven player kills are very fast, but profit is generally lower because of the decreased drop rate of codices.

Please refer the strategy guide for information on the fight.
}}

|-|
4-player=
{{#vardefine:players|4}}
{{#vardefine:weapchance| {{#expr:
   {{#ifexpr: {{#var:players}}>7 | 1/10000 | 1/284/{{#var:players}} }}  
}}}}
{{var|Output1|Wand of the praesul}}{{var|Output1num|{{#var:weapchance}}}}{{var|Output2|Imperium core}}{{var|Output2num|{{#var:weapchance}}}}{{var|Output3|Praesul codex}}{{var|Output3num|1/(36*{{min|{{#var:players}}|7}}) * (1-2*{{#var:weapchance}})}}{{var|nounique|{{#expr:(1-2*{{#var:weapchance}})*(1-1/(36*{{min|{{#var:players}}|7}}))}}}}
{{Mmgtable
|Activity = Killing Nex, Angel of Death (4-player)
|Version = 4-player
|Image = 
|Skill =* {{mmgreq|or|{{mmgreq|Attack|90}}, {{mmgreq|Ranged|90}}, {{mmgreq|Magic|90}}, or {{mmgreq|Necromancy|90}}|required=recommended}}
* {{mmgreq|Summoning|96}} for Binding contract (ripper demon)
* {{mmgreq|Herblore|106|required=recommended}}
* {{mmgreq|Prayer|95}}
* {{mmgreq|Invention|89|required=recommended}}
|Item =
* {{mmgreq|Armoury|txt=T90+ armour, perked|pic=Augmented elite tectonic robe top}}
* {{mmgreq|Armoury|txt=T90+ weapon, perked|pic=Fractured Staff of Armadyl}}
* {{mmgreq|Erethdor's grimoire|required=recommended}}
* {{mmgreq|Enhanced Excalibur|required=recommended}}
* {{mmgreq|Shadow Realm shield|pic=Merciless kiteshield|txt=Tier 90+ shield}}
* {{mmgreq|Planted Feet}} switch with {{mmgreq|Aftershock|txt=aftershock 1|required=recommended}}
* {{mmgreq|Ring of vigour}}
* {{mmgreq|Frozen key}} if the door has not been permanently unlocked
|Quest =
|Other = A team of {{#var:players}} players
|Experience1 = Combat
|Experience1num = 150000/{{#var:players}}  
|Experience2 = Constitution
|Experience2num = 49500/{{#var:players}}
|isperkill = y
|kph = 16
|Input1 = Elder overload salve (6)
|Input1isph = y
|Input1num = 10/6
|Input1value = {potioncost¦elder overload salve}
|Input2 = Super restore flask (6)
|Input2isph = y
|Input2num = 12
|Input3 = Torn grimoire page
|Input3isph = y
|Input3num = 4/3
|Input4 = Summoning flask (6)
|Input4isph = y
|Input4num = 12
|Input5 = Binding contract (ripper demon)
|Input5num = 60/64
|Input5isph = y
|Input6 = Ripper Demon scroll (Death From Above)
|Input6isph = y
|Input6num = 300
|Input7 = Blue blubber jellyfish
|Input7isph = y
|Input7num = 150
|Input8 = Guthix rest flask (6)
|Input8isph = y
|Input8num = 40
|Input9 = Adrenaline renewal potion (4)
|Input9isph = y
|Input9num = 4
|Input9value = {potioncost¦adrenaline renewal_2} 
|Input11 = Coins
|Input11num = 500000
|Input11isph = y
|Input11value = 1
|Input11note = Gear repair

|Output1 = {{#var:Output1}}
|Output1num = {{#var:Output1num}}
|Output2 = {{#var:Output2}}
|Output2num = {{#var:Output2num}}
|Output3 = {{#var:Output3}}
|Output3num = {{#var:Output3num}}
|Output4 = {{#var:Output4}}
|Output4num = {{#var:Output4num}}
|Output5 = {{#var:Output5}}
|Output5num = {{#var:Output5num}}
|Output6 = {{#var:Output6}}
|Output6num = {{#var:Output6num}}
|Output7 = {{#var:Output7}}
|Output7num = {{#var:Output7num}}

|Output8 = {{#var:Output8}}
|Output8num = {{#expr:{{#var:Output8num}} * {{#var:nounique}}}}
|Output9 = {{#var:Output9}}
|Output9num = {{#expr:{{#var:Output9num}} * {{#var:nounique}}}}
|Output10 = {{#var:Output10}}
|Output10num = {{#expr:{{#var:Output10num}} * {{#var:nounique}}}}
|Output11 = {{#var:Output11}}
|Output11num = {{#expr:{{#var:Output11num}} * {{#var:nounique}}}}
|Output12 = {{#var:Output12}}
|Output12num = {{#expr:{{#var:Output12num}} * {{#var:nounique}}}}
|Output13 = {{#var:Output13}}
|Output13num = {{#expr:{{#var:Output13num}} * {{#var:nounique}}}}
|Output14 = {{#var:Output14}}
|Output14num = {{#expr:{{#var:Output14num}} * {{#var:nounique}}}}
|Output15 = {{#var:Output15}}
|Output15num = {{#expr:{{#var:Output15num}} * {{#var:nounique}}}}
|Output16 = {{#var:Output16}}
|Output16num = {{#expr:{{#var:Output16num}} * {{#var:nounique}}}}
|Output17 = {{#var:Output17}}
|Output17num = {{#expr:{{#var:Output17num}} * {{#var:nounique}}}}
|Output18 = {{#var:Output18}}
|Output18num = {{#expr:{{#var:Output18num}} * {{#var:nounique}}}}
|Output19 = {{#var:Output19}}
|Output19num = {{#expr:{{#var:Output19num}} * {{#var:nounique}}}}
|Output20 = {{#var:Output20}}
|Output20num = {{#expr:{{#var:Output20num}} * {{#var:nounique}}}}
|Output21 = {{#var:Output21}}
|Output21num = {{#expr:{{#var:Output21num}} * {{#var:nounique}}}}
|Output22 = {{#var:Output22}}
|Output22num = {{#expr:{{#var:Output22num}} * {{#var:nounique}}}}
|Output23 = {{#var:Output23}}
|Output23num = {{#expr:{{#var:Output23num}} * {{#var:nounique}}}}
|Output24 = {{#var:Output24}}
|Output24num = {{#expr:{{#var:Output24num}} * {{#var:nounique}}}}
|Output24value = {{#var:Output24value}}

|Location = Ancient prison
|Category = Combat/High
|Members = Yes
|Intensity = High
|Details = This profit rate assumes {{#var:kph}} kills an hour on a team of {{#var:players}} players and splitting all rare drops. Actual profit may be higher or lower depending on kill speed, drop rates, and the number of players on the team.

In a four player encounter, the drop rate of the praesul codex is 1/144, while the wand of the praesul and imperium core have a drop rate of 1/340. Four-player scales are more profitable than seven player due to the increased rate of codices, but it additionally requires the base tank doubling as a mage tank, or one mage tank taking on two praesuls. 

Please refer the the strategy guide for information on the fight.
}}

|-|
Duo=
{{#vardefine:players|2}}
{{#vardefine:weapchance| {{#expr:
   {{#ifexpr: {{#var:players}}>7 | 1/10000 | 1/85/{{#var:players}} }}  
}}}}
{{var|Output1|Wand of the praesul}}{{var|Output1num|{{#var:weapchance}}}}{{var|Output2|Imperium core}}{{var|Output2num|{{#var:weapchance}}}}{{var|Output3|Praesul codex}}{{var|Output3num|1/(36*{{min|{{#var:players}}|7}}) * (1-2*{{#var:weapchance}})}}{{var|nounique|{{#expr:(1-2*{{#var:weapchance}})*(1-1/(36*{{min|{{#var:players}}|7}}))}}}}
{{Mmgtable
|Activity = Killing Nex, Angel of Death (Duo)
|Version = Duo
|Image = 
|Skill =* {{mmgreq|or|{{mmgreq|Attack|90}}, {{mmgreq|Ranged|90}}, {{mmgreq|Magic|90}}, or {{mmgreq|Necromancy|90}}|required=recommended}}
* {{mmgreq|Summoning|96}} for Binding contract (ripper demon)
* {{mmgreq|Herblore|106|required=recommended}}
* {{mmgreq|Prayer|95}}
* {{mmgreq|Invention|89|required=recommended}}
|Item =
* {{mmgreq|Armoury|txt=T90+ armour, perked|pic=Augmented elite tectonic robe top}}
* {{mmgreq|Armoury|txt=T90+ weapon, perked|pic=Fractured Staff of Armadyl}}
* {{mmgreq|Erethdor's grimoire|required=recommended}}
* {{mmgreq|Enhanced Excalibur|required=recommended}}
* {{mmgreq|Shadow Realm shield|pic=Merciless kiteshield|txt=Tier 90+ shield}}
* {{mmgreq|Planted Feet}} switch with {{mmgreq|Aftershock|txt=aftershock 1|required=recommended}}
* {{mmgreq|Ring of vigour}}
* {{mmgreq|Frozen key}} if the door has not been permanently unlocked
|Quest =
|Other = A team of {{#var:players}} players
|Experience1 = Combat
|Experience1num = 150000/{{#var:players}}  
|Experience2 = Constitution
|Experience2num = 49500/{{#var:players}}
|isperkill = y
|kph = 11
|Input1 = Elder overload salve (6)
|Input1isph = y
|Input1num = 10/6
|Input1value = {potioncost¦elder overload salve}
|Input2 = Super restore flask (6)
|Input2isph = y
|Input2num = 12
|Input3 = Torn grimoire page
|Input3isph = y
|Input3num = 4/3
|Input4 = Summoning flask (6)
|Input4isph = y
|Input4num = 12
|Input5 = Binding contract (ripper demon)
|Input5num = 60/64
|Input5isph = y
|Input6 = Ripper Demon scroll (Death From Above)
|Input6isph = y
|Input6num = 300
|Input7 = Blue blubber jellyfish
|Input7isph = y
|Input7num = 150
|Input8 = Guthix rest flask (6)
|Input8isph = y
|Input8num = 40
|Input9 = Adrenaline renewal potion (4)
|Input9isph = y
|Input9num = 4
|Input9value = {potioncost¦adrenaline renewal_2} 
|Input11 = Coins
|Input11num = 500000
|Input11isph = y
|Input11value = 1
|Input11note = Gear repair

|Output1 = {{#var:Output1}}
|Output1num = {{#var:Output1num}}
|Output2 = {{#var:Output2}}
|Output2num = {{#var:Output2num}}
|Output3 = {{#var:Output3}}
|Output3num = {{#var:Output3num}}
|Output4 = {{#var:Output4}}
|Output4num = {{#var:Output4num}}
|Output5 = {{#var:Output5}}
|Output5num = {{#var:Output5num}}
|Output6 = {{#var:Output6}}
|Output6num = {{#var:Output6num}}
|Output7 = {{#var:Output7}}
|Output7num = {{#var:Output7num}}

|Output8 = {{#var:Output8}}
|Output8num = {{#expr:{{#var:Output8num}} * {{#var:nounique}}}}
|Output9 = {{#var:Output9}}
|Output9num = {{#expr:{{#var:Output9num}} * {{#var:nounique}}}}
|Output10 = {{#var:Output10}}
|Output10num = {{#expr:{{#var:Output10num}} * {{#var:nounique}}}}
|Output11 = {{#var:Output11}}
|Output11num = {{#expr:{{#var:Output11num}} * {{#var:nounique}}}}
|Output12 = {{#var:Output12}}
|Output12num = {{#expr:{{#var:Output12num}} * {{#var:nounique}}}}
|Output13 = {{#var:Output13}}
|Output13num = {{#expr:{{#var:Output13num}} * {{#var:nounique}}}}
|Output14 = {{#var:Output14}}
|Output14num = {{#expr:{{#var:Output14num}} * {{#var:nounique}}}}
|Output15 = {{#var:Output15}}
|Output15num = {{#expr:{{#var:Output15num}} * {{#var:nounique}}}}
|Output16 = {{#var:Output16}}
|Output16num = {{#expr:{{#var:Output16num}} * {{#var:nounique}}}}
|Output17 = {{#var:Output17}}
|Output17num = {{#expr:{{#var:Output17num}} * {{#var:nounique}}}}
|Output18 = {{#var:Output18}}
|Output18num = {{#expr:{{#var:Output18num}} * {{#var:nounique}}}}
|Output19 = {{#var:Output19}}
|Output19num = {{#expr:{{#var:Output19num}} * {{#var:nounique}}}}
|Output20 = {{#var:Output20}}
|Output20num = {{#expr:{{#var:Output20num}} * {{#var:nounique}}}}
|Output21 = {{#var:Output21}}
|Output21num = {{#expr:{{#var:Output21num}} * {{#var:nounique}}}}
|Output22 = {{#var:Output22}}
|Output22num = {{#expr:{{#var:Output22num}} * {{#var:nounique}}}}
|Output23 = {{#var:Output23}}
|Output23num = {{#expr:{{#var:Output23num}} * {{#var:nounique}}}}
|Output24 = {{#var:Output24}}
|Output24num = {{#expr:{{#var:Output24num}} * {{#var:nounique}}}}
|Output24value = {{#var:Output24value}}

|Location = Ancient prison
|Category = Combat/High
|Members = Yes
|Intensity = High
|Details = This profit rate assumes {{#var:kph}} kills an hour on a team of {{#var:players}} players and splitting all rare drops. Actual profit may be higher or lower depending on kill speed, drop rates, and the number of players on the team.

In a duo encounter, the drop rate of the praesul codex is 1/72, while the wand of the praesul and imperium core are 1/170. Duo is fairly hard, as it is a master combat achievement and requires roles to be compacted.

Please refer the the strategy guide for information on the fight.
}}
|-|
Solo=
{{#vardefine:players|1}}
{{#vardefine:weapchance| {{#expr:
   {{#ifexpr: {{#var:players}}>7 | 1/10000 | 1/284/{{#var:players}} }}  
}}}}
{{var|Output1|Wand of the praesul}}{{var|Output1num|{{#var:weapchance}}}}{{var|Output2|Imperium core}}{{var|Output2num|{{#var:weapchance}}}}{{var|Output3|Praesul codex}}{{var|Output3num|1/(36*{{min|{{#var:players}}|7}}) * (1-2*{{#var:weapchance}})}}{{var|nounique|{{#expr:(1-2*{{#var:weapchance}})*(1-1/(36*{{min|{{#var:players}}|7}}))}}}}
{{Mmgtable
|Activity = Killing Nex, Angel of Death (Solo)
|Version = Solo
|Image = 
|Skill =* {{mmgreq|or|{{mmgreq|Attack|90}}, {{mmgreq|Ranged|90}}, {{mmgreq|Magic|90}}, or {{mmgreq|Necromancy|90}}|required=recommended}}
* {{mmgreq|Summoning|96}} for Binding contract (ripper demon)
* {{mmgreq|Herblore|106|required=recommended}}
* {{mmgreq|Prayer|95}}
* {{mmgreq|Invention|89|required=recommended}}
|Item =
* {{mmgreq|Armoury|txt=T90+ armour, perked|pic=Augmented elite tectonic robe top}}
* {{mmgreq|Armoury|txt=T90+ weapon, perked|pic=Fractured Staff of Armadyl}}
* {{mmgreq|Erethdor's grimoire|required=recommended}}
* {{mmgreq|Enhanced Excalibur|required=recommended}}
* {{mmgreq|Shadow Realm shield|pic=Merciless kiteshield|txt=Tier 90+ shield}}
* {{mmgreq|Planted Feet}} switch with {{mmgreq|Aftershock|txt=aftershock 1|required=recommended}}
* {{mmgreq|Ring of vigour}}
* {{mmgreq|Frozen key}} if the door has not been permanently unlocked
|Quest =
|Other = A team of {{#var:players}} player
|Experience1 = Combat
|Experience1num = 150000/{{#var:players}}  
|Experience2 = Constitution
|Experience2num = 49500/{{#var:players}}
|isperkill = y
|kph = 5
|Input1 = Elder overload salve (6)
|Input1isph = y
|Input1num = 10/6
|Input1value = {potioncost¦elder overload salve}
|Input2 = Super restore flask (6)
|Input2isph = y
|Input2num = 12
|Input3 = Torn grimoire page
|Input3isph = y
|Input3num = 4/3
|Input4 = Summoning flask (6)
|Input4isph = y
|Input4num = 12
|Input5 = Binding contract (ripper demon)
|Input5num = 60/64
|Input5isph = y
|Input6 = Ripper Demon scroll (Death From Above)
|Input6isph = y
|Input6num = 300
|Input7 = Blue blubber jellyfish
|Input7isph = y
|Input7num = 150
|Input8 = Guthix rest flask (6)
|Input8isph = y
|Input8num = 40
|Input9 = Adrenaline renewal potion (4)
|Input9isph = y
|Input9num = 4
|Input9value = {potioncost¦adrenaline renewal_2} 
|Input11 = Coins
|Input11num = 500000
|Input11isph = y
|Input11value = 1
|Input11note = Gear repair

|Output1 = {{#var:Output1}}
|Output1num = {{#var:Output1num}}
|Output2 = {{#var:Output2}}
|Output2num = {{#var:Output2num}}
|Output3 = {{#var:Output3}}
|Output3num = {{#var:Output3num}}
|Output4 = {{#var:Output4}}
|Output4num = {{#var:Output4num}}
|Output5 = {{#var:Output5}}
|Output5num = {{#var:Output5num}}
|Output6 = {{#var:Output6}}
|Output6num = {{#var:Output6num}}
|Output7 = {{#var:Output7}}
|Output7num = {{#var:Output7num}}

|Output8 = {{#var:Output8}}
|Output8num = {{#expr:{{#var:Output8num}} * {{#var:nounique}}}}
|Output9 = {{#var:Output9}}
|Output9num = {{#expr:{{#var:Output9num}} * {{#var:nounique}}}}
|Output10 = {{#var:Output10}}
|Output10num = {{#expr:{{#var:Output10num}} * {{#var:nounique}}}}
|Output11 = {{#var:Output11}}
|Output11num = {{#expr:{{#var:Output11num}} * {{#var:nounique}}}}
|Output12 = {{#var:Output12}}
|Output12num = {{#expr:{{#var:Output12num}} * {{#var:nounique}}}}
|Output13 = {{#var:Output13}}
|Output13num = {{#expr:{{#var:Output13num}} * {{#var:nounique}}}}
|Output14 = {{#var:Output14}}
|Output14num = {{#expr:{{#var:Output14num}} * {{#var:nounique}}}}
|Output15 = {{#var:Output15}}
|Output15num = {{#expr:{{#var:Output15num}} * {{#var:nounique}}}}
|Output16 = {{#var:Output16}}
|Output16num = {{#expr:{{#var:Output16num}} * {{#var:nounique}}}}
|Output17 = {{#var:Output17}}
|Output17num = {{#expr:{{#var:Output17num}} * {{#var:nounique}}}}
|Output18 = {{#var:Output18}}
|Output18num = {{#expr:{{#var:Output18num}} * {{#var:nounique}}}}
|Output19 = {{#var:Output19}}
|Output19num = {{#expr:{{#var:Output19num}} * {{#var:nounique}}}}
|Output20 = {{#var:Output20}}
|Output20num = {{#expr:{{#var:Output20num}} * {{#var:nounique}}}}
|Output21 = {{#var:Output21}}
|Output21num = {{#expr:{{#var:Output21num}} * {{#var:nounique}}}}
|Output22 = {{#var:Output22}}
|Output22num = {{#expr:{{#var:Output22num}} * {{#var:nounique}}}}
|Output23 = {{#var:Output23}}
|Output23num = {{#expr:{{#var:Output23num}} * {{#var:nounique}}}}
|Output24 = {{#var:Output24}}
|Output24num = {{#expr:{{#var:Output24num}} * {{#var:nounique}}}}
|Output24value = {{#var:Output24value}}

|Location = Ancient prison
|Category = Combat/High
|Members = Yes
|Intensity = High
|Details = This profit rate assumes {{#var:kph}} kills an hour on a team of {{#var:players}} player. Actual profit may be higher or lower depending on kill speed, drop rates, and the number of players on the team.

Solo AoD is incredibly  challenging, being a grandmaster combat achievement. Unlike other scales, players will take a tremendous amount of damage during the fight to the point that a beast of burden is necessary over other familiars. Solos should only be done for the sake of a challenge; while the drop rate for the praesul codex is 1/36 and the wand of the praesul and imperium core 1/85, the time and supplies needed for a solo kill do not give it much of an advantage over duos. 

Please refer the the strategy guide for information on the fight.
}}
</tabber>
