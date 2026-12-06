# Money making guide/Mega shop run

Bron: https://runescape.wiki/w/Money_making_guide/Mega_shop_run (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37077302 · 2026-06-23

{{Obsolete|Due to the DailyScape Overhaul, restock amount per 24 hours needs to be verified for daily runs}}
<tabber>
Daily=
{{Mmgtable recurring
|Activity        = Mega shop run
|Version         = Daily
|Image           = 
|Activity Time = 30
|Recurrence Time = 24 hours
|Skill           =
*{{mmgreq|Magic|66}} required to access the Wizards' Guild
*{{mmgreq|Fishing|68}} required to access the Fishing Guild
|Quest           =
* {{mmgreq|Enter the Abyss (miniquest)}} is required to access larger rune stock and Blood runes at Battle Runes
* {{mmgreq|Lunar Diplomacy}} quest is required to access Lunar Isle
* {{mmgreq|Monkey Madness}} quest is required to access Ape Atoll
* {{mmgreq|Animal Magnetism}} quest is required to access Ava's Odds and Ends
* {{mmgreq|The Fremennik Trials}} quest is required to access Fremennik Fishmonger and Sigmund the Merchant (shop), as well as Jatizso, Etceteria and Miscellania
* {{mmgreq|Tree Gnome Village}} quest is required to access Spirit trees, as well as {{mmgreq|Farming|83}} to plant your own tree
* {{mmgreq|Shilo Village}} quest is required to access Shilo Village (location)
* {{mmgreq|Plague's End}} quest is required to access Prifddinas
* {{mmgreq|Horror from the Deep}} quest is required to access the Lighthouse and Jossik
* {{mmgreq|As a First Resort}} quest is required to access Oo'glog shops
* {{mmgreq|Priest in Peril}} quest is required to access Canifis
* {{mmgreq|Fishing Contest}} quest is required to access the shortcut to White Wolf Mountain
* {{mmgreq|New Foundations}} quest is required to access Construction Supplies (Fort Forinthry) and Granny Rowan's Supplies
|Other           =
* {{mmgreq|Ali the Trader|pic=Default achievement icon}} achievement is required to access Ali's Discount Wares
* Accessing Rune Shop (Anachronia) on Anachronia requires the Town Hall to be upgraded to tier 3
* Accessing Granny Rowan's Supplies requires the Botanist's Workbench to be upgraded to tier 2
|Define variables = 
{{#vardefine:Air rune total stock|{{Round|52500/7|0}}}}
{{#vardefine:Water rune total stock|{{Round|52500/7|0}}}}
{{#vardefine:Earth rune total stock|{{Round|52500/7|0}}}}
{{#vardefine:Fire rune total stock|{{Round|52500/7|0}}}}
{{#vardefine:Mind rune total stock|{{Round|39900/7|0}}}}
{{#vardefine:Body rune total stock|{{Round|39900/7|0}}}}
{{#vardefine:Chaos rune total stock|{{Round|13440/7|0}}}}
{{#vardefine:Cosmic rune total stock|{{Round|2800/7|0}}}}
{{#vardefine:Astral rune total stock|{{Round|700/7|0}}}}
{{#vardefine:Nature rune total stock|{{Round|8400/7|0}}}}
{{#vardefine:Death rune total stock|{{Round|8400/7|0}}}}
{{#vardefine:Law rune total stock|{{Round|4900/7|0}}}}
{{#vardefine:Blood rune total stock|{{Round|4200/7|0}}}}
{{#vardefine:Soul rune total stock|{{Round|2100/7|0}}}}
{{#vardefine:Feather total stock|{{Round|478500/7|0}}}}
{{#vardefine:Yak-hide total stock|{{Round|3500/7|0}}}}
{{#vardefine:Flies total stock|200}}
{{#vardefine:Nuts total stock|10}}
{{#vardefine:Beetle bits total stock|10}}
{{#vardefine:Vial of water total stock|{{Round|39200/7|0}}}}
{{#vardefine:Bomb vial total stock|{{Round|200+(700/7)|0}}}}
{{#vardefine:Raw rabbit total stock|{{Round|((385-35)/7)+35|0}}}}
{{#vardefine:Raw beef total stock|{{Round|((1085-35)/7)+35|0}}}}
{{#vardefine:Raw bird meat total stock|{{Round|((1085-35)/7)+35|0}}}}
{{#vardefine:Raw rat meat total stock|10}}
{{#vardefine:Raw bear meat total stock|10}}
{{#vardefine:Raw chicken total stock|10}}
{{#vardefine:Cooked rabbit total stock|10}}
{{#vardefine:Cooked meat total stock|10}}
{{#vardefine:Cooked chicken total stock|10}}
{{#vardefine:Empty sack total stock|250}}
{{#vardefine:Bucket total stock|{{Round|28000/7|0}}}}
{{#vardefine:Plant pot total stock|{{Round|28000/7|0}}}}
{{#vardefine:Steel 2h crossbow total stock|20}}
{{#vardefine:Iron crossbow total stock|20}}
{{#vardefine:Bronze crossbow total stock|20}}
{{#vardefine:Steel crossbow total stock|20}}
{{#vardefine:Mithril 2h crossbow total stock|10}}
{{#vardefine:Adamant 2h crossbow total stock|4}}
{{#vardefine:Iron 2h crossbow total stock|20}}
{{#vardefine:Mithril crossbow total stock|10}}
{{#vardefine:Bronze 2h crossbow total stock|20}}
{{#vardefine:Adamant crossbow total stock|4}}
{{#vardefine:Off-hand steel crossbow total stock|20}}
{{#vardefine:Off-hand adamant crossbow total stock|4}}
{{#vardefine:Off-hand mithril crossbow total stock|10}}
{{#vardefine:Off-hand bronze crossbow total stock|20}}
{{#vardefine:Off-hand iron crossbow total stock|20}}
{{#vardefine:Limestone brick total stock|750}}
{{#vardefine:Pineapple total stock|{{Round|140/7|0}}}}
{{#vardefine:Seaweed total stock|{{Round|280/7|0}}}}

{{#vardefine:Free Air rune total stock|60}}
{{#vardefine:Free Mind rune total stock|60}}

{{#vardefine:Magic notepaper total|{{#expr:
{{#var:Nuts total stock}}+
{{#var:Beetle bits total stock}}+
{{#var:Steel 2h crossbow total stock}}+
{{#var:Iron crossbow total stock}}+
{{#var:Bronze crossbow total stock}}+
{{#var:Steel crossbow total stock}}+
{{#var:Mithril 2h crossbow total stock}}+
{{#var:Adamant 2h crossbow total stock}}+
{{#var:Iron 2h crossbow total stock}}+
{{#var:Mithril crossbow total stock}}+
{{#var:Bronze 2h crossbow total stock}}+
{{#var:Adamant crossbow total stock}}+
{{#var:Off-hand steel crossbow total stock}}+
{{#var:Off-hand adamant crossbow total stock}}+
{{#var:Off-hand mithril crossbow total stock}}+
{{#var:Off-hand bronze crossbow total stock}}+
{{#var:Off-hand iron crossbow total stock}}

{{#vardefine:Output counter|0}}
}}}}

|Input1 = Coins
|Input1num = {{#expr:0
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|Air rune}}|+{{#var:Air rune total stock}}*{{GEValue|Air rune}}}}
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|Water rune}}|+{{#var:Water rune total stock}}*{{GEValue|Water rune}}}}
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|Earth rune}}|+{{#var:Earth rune total stock}}*{{GEValue|Earth rune}}}}
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|Fire rune}}|+{{#var:Fire rune total stock}}*{{GEValue|Fire rune}}}}
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|Mind rune}}|+{{#var:Mind rune total stock}}*{{GEValue|Mind rune}}}}
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|Body rune}}|+{{#var:Body rune total stock}}*{{GEValue|Body rune}}}}
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|Chaos rune}}|+{{#var:Chaos rune total stock}}*{{GEValue|Chaos rune}}}}
{{#ifexpr:{{GEValue|Cosmic rune}}<{{GEP|Cosmic rune}}|+{{#var:Cosmic rune total stock}}*{{GEValue|Cosmic rune}}}}
{{#ifexpr:{{GEValue|Astral rune}}<{{GEP|Astral rune}}|+{{#var:Astral rune total stock}}*{{GEValue|Astral rune}}}}
{{#ifexpr:{{GEValue|Nature rune}}<{{GEP|Nature rune}}|+{{#var:Nature rune total stock}}*{{GEValue|Nature rune}}}}
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|Death rune}}|+{{#var:Death rune total stock}}*{{GEValue|Death rune}}}}
{{#ifexpr:{{GEValue|Law rune}}<{{GEP|Law rune}}|+{{#var:Law rune total stock}}*{{GEValue|Law rune}}}}
{{#ifexpr:{{GEValue|Blood rune}}<{{GEP|Blood rune}}|+{{#var:Blood rune total stock}}*{{GEValue|Blood rune}}}}
{{#ifexpr:{{GEValue|Soul rune}}<{{GEP|Soul rune}}|+{{#var:Soul rune total stock}}*{{GEValue|Soul rune}}}}
{{#ifexpr:{{GEValue|Feather}}<{{GEP|Feather}}|+{{#var:Feather total stock}}*{{GEValue|Feather}}}}
{{#ifexpr:{{GEValue|Yak-hide}}<{{GEP|Yak-hide}}|+{{#var:Yak-hide total stock}}*{{GEValue|Yak-hide}}}}
{{#ifexpr:{{GEValue|Flies}}<{{GEP|Flies}}|+{{#var:Flies total stock}}*{{GEValue|Flies}}}}
{{#ifexpr:{{GEValue|Nuts}}<{{GEP|Nuts}}|+{{#var:Nuts total stock}}*{{GEValue|Nuts}}}}
{{#ifexpr:{{GEValue|Beetle bits}}<{{GEP|Beetle bits}}|+{{#var:Beetle bits total stock}}*{{GEValue|Beetle bits}}}}
{{#ifexpr:{{GEValue|Vial of water}}<{{GEP|Vial of water}}|+{{#var:Vial of water total stock}}*{{GEValue|Vial of water}}}}
{{#ifexpr:{{GEValue|Bomb vial}}<{{GEP|Bomb vial}}|+{{#var:Bomb vial total stock}}*{{GEValue|Bomb vial}}}}
{{#ifexpr:{{GEValue|Raw rabbit}}<{{GEP|Raw rabbit}}|+{{#var:Raw rabbit total stock}}*{{GEValue|Raw rabbit}}}}
{{#ifexpr:{{GEValue|Raw beef}}<{{GEP|Raw beef}}|+{{#var:Raw beef total stock}}*{{GEValue|Raw beef}}}}
{{#ifexpr:{{GEValue|Raw bird meat}}<{{GEP|Raw bird meat}}|+{{#var:Raw bird meat total stock}}*{{GEValue|Raw bird meat}}}}
{{#ifexpr:{{GEValue|Raw rat meat}}<{{GEP|Raw rat meat}}|+{{#var:Raw rat meat total stock}}*{{GEValue|Raw rat meat}}}}
{{#ifexpr:{{GEValue|Raw bear meat}}<{{GEP|Raw bear meat}}|+{{#var:Raw bear meat total stock}}*{{GEValue|Raw bear meat}}}}
{{#ifexpr:{{GEValue|Raw chicken}}<{{GEP|Raw chicken}}|+{{#var:Raw chicken total stock}}*{{GEValue|Raw chicken}}}}
{{#ifexpr:{{GEValue|Cooked rabbit}}<{{GEP|Cooked rabbit}}|+{{#var:Cooked rabbit total stock}}*{{GEValue|Cooked rabbit}}}}
{{#ifexpr:{{GEValue|Cooked meat}}<{{GEP|Cooked meat}}|+{{#var:Cooked meat total stock}}*{{GEValue|Cooked meat}}}}
{{#ifexpr:{{GEValue|Cooked chicken}}<{{GEP|Cooked chicken}}|+{{#var:Cooked chicken total stock}}*{{GEValue|Cooked chicken}}}}
{{#ifexpr:{{GEValue|Empty sack}}<{{GEP|Empty sack}}|+{{#var:Empty sack total stock}}*{{GEValue|Empty sack}}}}
{{#ifexpr:{{GEValue|Bucket}}<{{GEP|Bucket}}|+{{#var:Bucket total stock}}*{{GEValue|Bucket}}}}
{{#ifexpr:{{GEValue|Plant pot}}<{{GEP|Plant pot}}|+{{#var:Plant pot total stock}}*{{GEValue|Plant pot}}}}
{{#ifexpr:{{GEValue|Steel 2h crossbow}}<{{GEP|Steel 2h crossbow}}|+{{#var:Steel 2h crossbow total stock}}*{{GEValue|Steel 2h crossbow}}}}
{{#ifexpr:{{GEValue|Iron crossbow}}<{{GEP|Iron crossbow}}|+{{#var:Iron crossbow total stock}}*{{GEValue|Iron crossbow}}}}
{{#ifexpr:{{GEValue|Bronze crossbow}}<{{GEP|Bronze crossbow}}|+{{#var:Bronze crossbow total stock}}*{{GEValue|Bronze crossbow}}}}
{{#ifexpr:{{GEValue|Steel crossbow}}<{{GEP|Steel crossbow}}|+{{#var:Steel crossbow total stock}}*{{GEValue|Steel crossbow}}}}
{{#ifexpr:{{GEValue|Mithril 2h crossbow}}<{{GEP|Mithril 2h crossbow}}|+{{#var:Mithril 2h crossbow total stock}}*{{GEValue|Mithril 2h crossbow}}}}
{{#ifexpr:{{GEValue|Adamant 2h crossbow}}<{{GEP|Adamant 2h crossbow}}|+{{#var:Adamant 2h crossbow total stock}}*{{GEValue|Adamant 2h crossbow}}}}
{{#ifexpr:{{GEValue|Iron 2h crossbow}}<{{GEP|Iron 2h crossbow}}|+{{#var:Iron 2h crossbow total stock}}*{{GEValue|Iron 2h crossbow}}}}
{{#ifexpr:{{GEValue|Mithril crossbow}}<{{GEP|Mithril crossbow}}|+{{#var:Mithril crossbow total stock}}*{{GEValue|Mithril crossbow}}}}
{{#ifexpr:{{GEValue|Bronze 2h crossbow}}<{{GEP|Bronze 2h crossbow}}|+{{#var:Bronze 2h crossbow total stock}}*{{GEValue|Bronze 2h crossbow}}}}
{{#ifexpr:{{GEValue|Adamant crossbow}}<{{GEP|Adamant crossbow}}|+{{#var:Adamant crossbow total stock}}*{{GEValue|Adamant crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand steel crossbow}}<{{GEP|Off-hand steel crossbow}}|+{{#var:Off-hand steel crossbow total stock}}*{{GEValue|Off-hand steel crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand adamant crossbow}}<{{GEP|Off-hand adamant crossbow}}|+{{#var:Off-hand adamant crossbow total stock}}*{{GEValue|Off-hand adamant crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand mithril crossbow}}<{{GEP|Off-hand mithril crossbow}}|+{{#var:Off-hand mithril crossbow total stock}}*{{GEValue|Off-hand mithril crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand bronze crossbow}}<{{GEP|Off-hand bronze crossbow}}|+{{#var:Off-hand bronze crossbow total stock}}*{{GEValue|Off-hand bronze crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand iron crossbow}}<{{GEP|Off-hand iron crossbow}}|+{{#var:Off-hand iron crossbow total stock}}*{{GEValue|Off-hand iron crossbow}}}}
{{#ifexpr:{{GEValue|Limestone brick}}<{{GEP|Limestone brick}}|+{{#var:Limestone brick total stock}}*{{GEValue|Limestone brick}}}}
{{#ifexpr:{{GEValue|Pineapple}}<{{GEP|Pineapple}}|+{{#var:Pineapple total stock}}*{{GEValue|Pineapple}}}}
{{#ifexpr:{{GEValue|Seaweed}}<{{GEP|Seaweed}}|+{{#var:Seaweed total stock}}*{{GEValue|Seaweed}}}}}}
|Input1value = 1
|Input2 = Magic notepaper
|Input2num = {{#var:Magic notepaper total}}
|Input3 = Pack yak pouch
|Input3num = 1
|Input4 = Fire rune
|Input4num = 2
|Input5 = Water rune
|Input5num = 2
|Input6 = Law rune
|Input6num = 2
|Input7 = Banana
|Input7num = 1

|Output{{+=|Output counter|1|echo=1}} = Air rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Air rune}}<{{GEP|Air rune}}|{{#var:Air rune total stock}}+{{#var:Free Air rune total stock}}|{{#var:Free Air rune total stock}}}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Air rune}}>={{GEP|Air rune}}|Not currently profitable. Only get the free runes}}
|Output{{+=|Output counter|1|echo=1}} = Water rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Water rune}}<{{GEP|Water rune}}|{{#var:Water rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Water rune}}>={{GEP|Water rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Earth rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Earth rune}}<{{GEP|Earth rune}}|{{#var:Earth rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Earth rune}}>={{GEP|Earth rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Fire rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Fire rune}}<{{GEP|Fire rune}}|{{#var:Fire rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Fire rune}}>={{GEP|Fire rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Mind rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Mind rune}}<{{GEP|Mind rune}}|{{#var:Mind rune total stock}}+{{#var:Free Mind rune total stock}}|{{#var:Free Mind rune total stock}}}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Mind rune}}>={{GEP|Mind rune}}|Not currently profitable. Only get the free runes}}
|Output{{+=|Output counter|1|echo=1}} = Body rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Body rune}}<{{GEP|Body rune}}|{{#var:Body rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Body rune}}>={{GEP|Body rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Chaos rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|Chaos rune}}|{{#var:Chaos rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Chaos rune}}>={{GEP|Chaos rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Cosmic rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Cosmic rune}}<{{GEP|Cosmic rune}}|{{#var:Cosmic rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Cosmic rune}}>={{GEP|Cosmic rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Astral rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Astral rune}}<{{GEP|Astral rune}}|{{#var:Astral rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Astral rune}}>={{GEP|Astral rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Nature rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Nature rune}}<{{GEP|Nature rune}}|{{#var:Nature rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Nature rune}}>={{GEP|Nature rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Death rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Death rune}}<{{GEP|Death rune}}|{{#var:Death rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Death rune}}>={{GEP|Death rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Law rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Law rune}}<{{GEP|Law rune}}|{{#var:Law rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Law rune}}>={{GEP|Law rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Blood rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Blood rune}}<{{GEP|Blood rune}}|{{#var:Blood rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Blood rune}}>={{GEP|Blood rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Soul rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Soul rune}}<{{GEP|Soul rune}}|{{#var:Soul rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Soul rune}}>={{GEP|Soul rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Feather
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Feather}}<{{GEP|Feather}}|{{#var:Feather total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Feather}}>={{GEP|Feather}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Yak-hide
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Yak-hide}}<{{GEP|Yak-hide}}|{{#var:Yak-hide total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Yak-hide}}>={{GEP|Yak-hide}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Flies
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Flies}}<{{GEP|Flies}}|{{#var:Flies total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Flies}}>={{GEP|Flies}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Nuts
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Nuts}}<{{GEP|Nuts}}|{{#var:Nuts total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Nuts}}>={{GEP|Nuts}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Beetle bits
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Beetle bits}}<{{GEP|Beetle bits}}|{{#var:Beetle bits total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Beetle bits}}>={{GEP|Beetle bits}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Vial of water
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Vial of water}}<{{GEP|Vial of water}}|{{#var:Vial of water total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Vial of water}}>={{GEP|Vial of water}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Bomb vial
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Bomb vial}}<{{GEP|Bomb vial}}|{{#var:Bomb vial total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Bomb vial}}>={{GEP|Bomb vial}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw rabbit
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw rabbit}}<{{GEP|Raw rabbit}}|{{#var:Raw rabbit total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw rabbit}}>={{GEP|Raw rabbit}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw beef
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw beef}}<{{GEP|Raw beef}}|{{#var:Raw beef total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw beef}}>={{GEP|Raw beef}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw bird meat
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw bird meat}}<{{GEP|Raw bird meat}}|{{#var:Raw bird meat total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw bird meat}}>={{GEP|Raw bird meat}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw rat meat
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw rat meat}}<{{GEP|Raw rat meat}}|{{#var:Raw rat meat total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw rat meat}}>={{GEP|Raw rat meat}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw bear meat
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw bear meat}}<{{GEP|Raw bear meat}}|{{#var:Raw bear meat total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw bear meat}}>={{GEP|Raw bear meat}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw chicken
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw chicken}}<{{GEP|Raw chicken}}|{{#var:Raw chicken total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw chicken}}>={{GEP|Raw chicken}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Cooked rabbit
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Cooked rabbit}}<{{GEP|Cooked rabbit}}|{{#var:Cooked rabbit total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Cooked rabbit}}>={{GEP|Cooked rabbit}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Cooked meat
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Cooked meat}}<{{GEP|Cooked meat}}|{{#var:Cooked meat total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Cooked meat}}>={{GEP|Cooked meat}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Cooked chicken
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Cooked chicken}}<{{GEP|Cooked chicken}}|{{#var:Cooked chicken total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Cooked chicken}}>={{GEP|Cooked chicken}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Empty sack
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Empty sack}}<{{GEP|Empty sack}}|{{#var:Empty sack total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Empty sack}}>={{GEP|Empty sack}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Bucket
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Bucket}}<{{GEP|Bucket}}|{{#var:Bucket total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Bucket}}>={{GEP|Bucket}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Plant pot
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Plant pot}}<{{GEP|Plant pot}}|{{#var:Plant pot total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Plant pot}}>={{GEP|Plant pot}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Steel 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Steel 2h crossbow}}<{{GEP|Steel 2h crossbow}}|{{#var:Steel 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Steel 2h crossbow}}>={{GEP|Steel 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Iron crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Iron crossbow}}<{{GEP|Iron crossbow}}|{{#var:Iron crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Iron crossbow}}>={{GEP|Iron crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Bronze crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Bronze crossbow}}<{{GEP|Bronze crossbow}}|{{#var:Bronze crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Bronze crossbow}}>={{GEP|Bronze crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Steel crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Steel crossbow}}<{{GEP|Steel crossbow}}|{{#var:Steel crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Steel crossbow}}>={{GEP|Steel crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Mithril 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Mithril 2h crossbow}}<{{GEP|Mithril 2h crossbow}}|{{#var:Mithril 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Mithril 2h crossbow}}>={{GEP|Mithril 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Adamant 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Adamant 2h crossbow}}<{{GEP|Adamant 2h crossbow}}|{{#var:Adamant 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Adamant 2h crossbow}}>={{GEP|Adamant 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Iron 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Iron 2h crossbow}}<{{GEP|Iron 2h crossbow}}|{{#var:Iron 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Iron 2h crossbow}}>={{GEP|Iron 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Mithril crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Mithril crossbow}}<{{GEP|Mithril crossbow}}|{{#var:Mithril crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Mithril crossbow}}>={{GEP|Mithril crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Bronze 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Bronze 2h crossbow}}<{{GEP|Bronze 2h crossbow}}|{{#var:Bronze 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Bronze 2h crossbow}}>={{GEP|Bronze 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Adamant crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Adamant crossbow}}<{{GEP|Adamant crossbow}}|{{#var:Adamant crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Adamant crossbow}}>={{GEP|Adamant crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand steel crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand steel crossbow}}<{{GEP|Off-hand steel crossbow}}|{{#var:Off-hand steel crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand steel crossbow}}>={{GEP|Off-hand steel crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand adamant crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand adamant crossbow}}<{{GEP|Off-hand adamant crossbow}}|{{#var:Off-hand adamant crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand adamant crossbow}}>={{GEP|Off-hand adamant crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand mithril crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand mithril crossbow}}<{{GEP|Off-hand mithril crossbow}}|{{#var:Off-hand mithril crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand mithril crossbow}}>={{GEP|Off-hand mithril crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand bronze crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand bronze crossbow}}<{{GEP|Off-hand bronze crossbow}}|{{#var:Off-hand bronze crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand bronze crossbow}}>={{GEP|Off-hand bronze crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand iron crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand iron crossbow}}<{{GEP|Off-hand iron crossbow}}|{{#var:Off-hand iron crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand iron crossbow}}>={{GEP|Off-hand iron crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Limestone brick
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Limestone brick}}<{{GEP|Limestone brick}}|{{#var:Limestone brick total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Limestone brick}}>={{GEP|Limestone brick}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Pineapple
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Pineapple}}<{{GEP|Pineapple}}|{{#var:Pineapple total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Pineapple}}>={{GEP|Pineapple}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Seaweed
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Seaweed}}<{{GEP|Seaweed}}|{{#var:Seaweed total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Seaweed}}>={{GEP|Seaweed}}|Not currently profitable}}

|Members         = Yes
|Intensity       = Moderate

|Details         =

This comprehensive Mega shop run moneymaking guide concentrates on one of the most reliable methods for earning money in the game of Runescape, which is through shops. The guide specifically outlines 12 individual shop moneymakers and offers an efficient way of completing all of them in a single run. Moreover, it provides a list of items and alternatives that enable players to benefit from the guide, along with tips and tricks for optimizing profits through effective routing and inventory management. This guides aim is to assist players of all levels the ability to generate income through shop runs.
}}

|-|

Weekly=
{{Mmgtable recurring
|Activity        = Mega shop run
|Version         = Weekly
|Image           = 
|Activity Time = 30
|Recurrence Time = 1 week
|Skill           =
*{{mmgreq|Magic|66}} required to access the Wizards' Guild
*{{mmgreq|Fishing|68}} required to access the Fishing Guild
|Quest           =
* {{mmgreq|Enter the Abyss (miniquest)}} is required to access larger rune stock and Blood runes at Battle Runes
* {{mmgreq|Lunar Diplomacy}} quest is required to access Lunar Isle
* {{mmgreq|Monkey Madness}} quest is required to access Ape Atoll
* {{mmgreq|Animal Magnetism}} quest is required to access Ava's Odds and Ends
* {{mmgreq|The Fremennik Trials}} quest is required to access Fremennik Fishmonger and Sigmund the Merchant (shop), as well as Jatizso, Etceteria and Miscellania
* {{mmgreq|Tree Gnome Village}} quest is required to access Spirit trees, as well as {{mmgreq|Farming|83}} to plant your own tree
* {{mmgreq|Shilo Village}} quest is required to access Shilo Village (location)
* {{mmgreq|Plague's End}} quest is required to access Prifddinas
* {{mmgreq|Horror from the Deep}} quest is required to access the Lighthouse and Jossik
* {{mmgreq|As a First Resort}} quest is required to access Oo'glog shops
* {{mmgreq|Priest in Peril}} quest is required to access Canifis
* {{mmgreq|Fishing Contest}} quest is required to access the shortcut to White Wolf Mountain
* {{mmgreq|New Foundations}} quest is required to access Construction Supplies (Fort Forinthry) and Granny Rowan's Supplies
|Other           =
* {{mmgreq|Ali the Trader|pic=Default achievement icon}} achievement is required to access Ali's Discount Wares
* Accessing Rune Shop (Anachronia) on Anachronia requires the Town Hall to be upgraded to tier 3
* Accessing Granny Rowan's Supplies requires the Botanist's Workbench to be upgraded to tier 2
|Define variables =
{{#vardefine:Air rune total stock|52500}}
{{#vardefine:Water rune total stock|52500}}
{{#vardefine:Earth rune total stock|52500}}
{{#vardefine:Fire rune total stock|52500}}
{{#vardefine:Mind rune total stock|39900}}
{{#vardefine:Body rune total stock|39900}}
{{#vardefine:Chaos rune total stock|13440}}
{{#vardefine:Cosmic rune total stock|2800}}
{{#vardefine:Astral rune total stock|700}}
{{#vardefine:Nature rune total stock|8400}}
{{#vardefine:Death rune total stock|8400}}
{{#vardefine:Law rune total stock|4900}}
{{#vardefine:Blood rune total stock|4200}}
{{#vardefine:Soul rune total stock|2100}}
{{#vardefine:Feather total stock|478500}}
{{#vardefine:Yak-hide total stock|3500}}
{{#vardefine:Flies total stock|200}}
{{#vardefine:Nuts total stock|10}}
{{#vardefine:Beetle bits total stock|10}}
{{#vardefine:Vial of water total stock|39200}}
{{#vardefine:Bomb vial total stock|900}}
{{#vardefine:Raw rabbit total stock|385}}
{{#vardefine:Raw beef total stock|1085}}
{{#vardefine:Raw bird meat total stock|1085}}
{{#vardefine:Raw rat meat total stock|10}}
{{#vardefine:Raw bear meat total stock|10}}
{{#vardefine:Raw chicken total stock|10}}
{{#vardefine:Cooked rabbit total stock|10}}
{{#vardefine:Cooked meat total stock|10}}
{{#vardefine:Cooked chicken total stock|10}}
{{#vardefine:Empty sack total stock|250}}
{{#vardefine:Bucket total stock|28000}}
{{#vardefine:Plant pot total stock|28000}}
{{#vardefine:Steel 2h crossbow total stock|20}}
{{#vardefine:Iron crossbow total stock|20}}
{{#vardefine:Bronze crossbow total stock|20}}
{{#vardefine:Steel crossbow total stock|20}}
{{#vardefine:Mithril 2h crossbow total stock|10}}
{{#vardefine:Adamant 2h crossbow total stock|4}}
{{#vardefine:Iron 2h crossbow total stock|20}}
{{#vardefine:Mithril crossbow total stock|10}}
{{#vardefine:Bronze 2h crossbow total stock|20}}
{{#vardefine:Adamant crossbow total stock|4}}
{{#vardefine:Off-hand steel crossbow total stock|20}}
{{#vardefine:Off-hand adamant crossbow total stock|4}}
{{#vardefine:Off-hand mithril crossbow total stock|10}}
{{#vardefine:Off-hand bronze crossbow total stock|20}}
{{#vardefine:Off-hand iron crossbow total stock|20}}
{{#vardefine:Limestone brick total stock|750}}
{{#vardefine:Pineapple total stock|140}}
{{#vardefine:Seaweed total stock|280}}

{{#vardefine:Free Air rune total stock|60}}
{{#vardefine:Free Mind rune total stock|60}}

{{#vardefine:Magic notepaper total|{{#expr:
{{#var:Nuts total stock}}+
{{#var:Beetle bits total stock}}+
{{#var:Steel 2h crossbow total stock}}+
{{#var:Iron crossbow total stock}}+
{{#var:Bronze crossbow total stock}}+
{{#var:Steel crossbow total stock}}+
{{#var:Mithril 2h crossbow total stock}}+
{{#var:Adamant 2h crossbow total stock}}+
{{#var:Iron 2h crossbow total stock}}+
{{#var:Mithril crossbow total stock}}+
{{#var:Bronze 2h crossbow total stock}}+
{{#var:Adamant crossbow total stock}}+
{{#var:Off-hand steel crossbow total stock}}+
{{#var:Off-hand adamant crossbow total stock}}+
{{#var:Off-hand mithril crossbow total stock}}+
{{#var:Off-hand bronze crossbow total stock}}+
{{#var:Off-hand iron crossbow total stock}}

{{#vardefine:Output counter|0}}
}}}}

|Input1 = Coins
|Input1num = {{#expr:0
{{#ifexpr:{{GEValue|Air rune}}<{{GEP|Air rune}}|+{{#var:Air rune total stock}}*{{GEValue|Air rune}}}}
{{#ifexpr:{{GEValue|Water rune}}<{{GEP|Water rune}}|+{{#var:Water rune total stock}}*{{GEValue|Water rune}}}}
{{#ifexpr:{{GEValue|Earth rune}}<{{GEP|Earth rune}}|+{{#var:Earth rune total stock}}*{{GEValue|Earth rune}}}}
{{#ifexpr:{{GEValue|Fire rune}}<{{GEP|Fire rune}}|+{{#var:Fire rune total stock}}*{{GEValue|Fire rune}}}}
{{#ifexpr:{{GEValue|Mind rune}}<{{GEP|Mind rune}}|+{{#var:Mind rune total stock}}*{{GEValue|Mind rune}}}}
{{#ifexpr:{{GEValue|Body rune}}<{{GEP|Body rune}}|+{{#var:Body rune total stock}}*{{GEValue|Body rune}}}}
{{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|Chaos rune}}|+{{#var:Chaos rune total stock}}*{{GEValue|Chaos rune}}}}
{{#ifexpr:{{GEValue|Cosmic rune}}<{{GEP|Cosmic rune}}|+{{#var:Cosmic rune total stock}}*{{GEValue|Cosmic rune}}}}
{{#ifexpr:{{GEValue|Astral rune}}<{{GEP|Astral rune}}|+{{#var:Astral rune total stock}}*{{GEValue|Astral rune}}}}
{{#ifexpr:{{GEValue|Nature rune}}<{{GEP|Nature rune}}|+{{#var:Nature rune total stock}}*{{GEValue|Nature rune}}}}
{{#ifexpr:{{GEValue|Death rune}}<{{GEP|Death rune}}|+{{#var:Death rune total stock}}*{{GEValue|Death rune}}}}
{{#ifexpr:{{GEValue|Law rune}}<{{GEP|Law rune}}|+{{#var:Law rune total stock}}*{{GEValue|Law rune}}}}
{{#ifexpr:{{GEValue|Blood rune}}<{{GEP|Blood rune}}|+{{#var:Blood rune total stock}}*{{GEValue|Blood rune}}}}
{{#ifexpr:{{GEValue|Soul rune}}<{{GEP|Soul rune}}|+{{#var:Soul rune total stock}}*{{GEValue|Soul rune}}}}
{{#ifexpr:{{GEValue|Feather}}<{{GEP|Feather}}|+{{#var:Feather total stock}}*{{GEValue|Feather}}}}
{{#ifexpr:{{GEValue|Yak-hide}}<{{GEP|Yak-hide}}|+{{#var:Yak-hide total stock}}*{{GEValue|Yak-hide}}}}
{{#ifexpr:{{GEValue|Flies}}<{{GEP|Flies}}|+{{#var:Flies total stock}}*{{GEValue|Flies}}}}
{{#ifexpr:{{GEValue|Nuts}}<{{GEP|Nuts}}|+{{#var:Nuts total stock}}*{{GEValue|Nuts}}}}
{{#ifexpr:{{GEValue|Beetle bits}}<{{GEP|Beetle bits}}|+{{#var:Beetle bits total stock}}*{{GEValue|Beetle bits}}}}
{{#ifexpr:{{GEValue|Vial of water}}<{{GEP|Vial of water}}|+{{#var:Vial of water total stock}}*{{GEValue|Vial of water}}}}
{{#ifexpr:{{GEValue|Bomb vial}}<{{GEP|Bomb vial}}|+{{#var:Bomb vial total stock}}*{{GEValue|Bomb vial}}}}
{{#ifexpr:{{GEValue|Raw rabbit}}<{{GEP|Raw rabbit}}|+{{#var:Raw rabbit total stock}}*{{GEValue|Raw rabbit}}}}
{{#ifexpr:{{GEValue|Raw beef}}<{{GEP|Raw beef}}|+{{#var:Raw beef total stock}}*{{GEValue|Raw beef}}}}
{{#ifexpr:{{GEValue|Raw bird meat}}<{{GEP|Raw bird meat}}|+{{#var:Raw bird meat total stock}}*{{GEValue|Raw bird meat}}}}
{{#ifexpr:{{GEValue|Raw rat meat}}<{{GEP|Raw rat meat}}|+{{#var:Raw rat meat total stock}}*{{GEValue|Raw rat meat}}}}
{{#ifexpr:{{GEValue|Raw bear meat}}<{{GEP|Raw bear meat}}|+{{#var:Raw bear meat total stock}}*{{GEValue|Raw bear meat}}}}
{{#ifexpr:{{GEValue|Raw chicken}}<{{GEP|Raw chicken}}|+{{#var:Raw chicken total stock}}*{{GEValue|Raw chicken}}}}
{{#ifexpr:{{GEValue|Cooked rabbit}}<{{GEP|Cooked rabbit}}|+{{#var:Cooked rabbit total stock}}*{{GEValue|Cooked rabbit}}}}
{{#ifexpr:{{GEValue|Cooked meat}}<{{GEP|Cooked meat}}|+{{#var:Cooked meat total stock}}*{{GEValue|Cooked meat}}}}
{{#ifexpr:{{GEValue|Cooked chicken}}<{{GEP|Cooked chicken}}|+{{#var:Cooked chicken total stock}}*{{GEValue|Cooked chicken}}}}
{{#ifexpr:{{GEValue|Empty sack}}<{{GEP|Empty sack}}|+{{#var:Empty sack total stock}}*{{GEValue|Empty sack}}}}
{{#ifexpr:{{GEValue|Bucket}}<{{GEP|Bucket}}|+{{#var:Bucket total stock}}*{{GEValue|Bucket}}}}
{{#ifexpr:{{GEValue|Plant pot}}<{{GEP|Plant pot}}|+{{#var:Plant pot total stock}}*{{GEValue|Plant pot}}}}
{{#ifexpr:{{GEValue|Steel 2h crossbow}}<{{GEP|Steel 2h crossbow}}|+{{#var:Steel 2h crossbow total stock}}*{{GEValue|Steel 2h crossbow}}}}
{{#ifexpr:{{GEValue|Iron crossbow}}<{{GEP|Iron crossbow}}|+{{#var:Iron crossbow total stock}}*{{GEValue|Iron crossbow}}}}
{{#ifexpr:{{GEValue|Bronze crossbow}}<{{GEP|Bronze crossbow}}|+{{#var:Bronze crossbow total stock}}*{{GEValue|Bronze crossbow}}}}
{{#ifexpr:{{GEValue|Steel crossbow}}<{{GEP|Steel crossbow}}|+{{#var:Steel crossbow total stock}}*{{GEValue|Steel crossbow}}}}
{{#ifexpr:{{GEValue|Mithril 2h crossbow}}<{{GEP|Mithril 2h crossbow}}|+{{#var:Mithril 2h crossbow total stock}}*{{GEValue|Mithril 2h crossbow}}}}
{{#ifexpr:{{GEValue|Adamant 2h crossbow}}<{{GEP|Adamant 2h crossbow}}|+{{#var:Adamant 2h crossbow total stock}}*{{GEValue|Adamant 2h crossbow}}}}
{{#ifexpr:{{GEValue|Iron 2h crossbow}}<{{GEP|Iron 2h crossbow}}|+{{#var:Iron 2h crossbow total stock}}*{{GEValue|Iron 2h crossbow}}}}
{{#ifexpr:{{GEValue|Mithril crossbow}}<{{GEP|Mithril crossbow}}|+{{#var:Mithril crossbow total stock}}*{{GEValue|Mithril crossbow}}}}
{{#ifexpr:{{GEValue|Bronze 2h crossbow}}<{{GEP|Bronze 2h crossbow}}|+{{#var:Bronze 2h crossbow total stock}}*{{GEValue|Bronze 2h crossbow}}}}
{{#ifexpr:{{GEValue|Adamant crossbow}}<{{GEP|Adamant crossbow}}|+{{#var:Adamant crossbow total stock}}*{{GEValue|Adamant crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand steel crossbow}}<{{GEP|Off-hand steel crossbow}}|+{{#var:Off-hand steel crossbow total stock}}*{{GEValue|Off-hand steel crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand adamant crossbow}}<{{GEP|Off-hand adamant crossbow}}|+{{#var:Off-hand adamant crossbow total stock}}*{{GEValue|Off-hand adamant crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand mithril crossbow}}<{{GEP|Off-hand mithril crossbow}}|+{{#var:Off-hand mithril crossbow total stock}}*{{GEValue|Off-hand mithril crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand bronze crossbow}}<{{GEP|Off-hand bronze crossbow}}|+{{#var:Off-hand bronze crossbow total stock}}*{{GEValue|Off-hand bronze crossbow}}}}
{{#ifexpr:{{GEValue|Off-hand iron crossbow}}<{{GEP|Off-hand iron crossbow}}|+{{#var:Off-hand iron crossbow total stock}}*{{GEValue|Off-hand iron crossbow}}}}
{{#ifexpr:{{GEValue|Limestone brick}}<{{GEP|Limestone brick}}|+{{#var:Limestone brick total stock}}*{{GEValue|Limestone brick}}}}
{{#ifexpr:{{GEValue|Pineapple}}<{{GEP|Pineapple}}|+{{#var:Pineapple total stock}}*{{GEValue|Pineapple}}}}
{{#ifexpr:{{GEValue|Seaweed}}<{{GEP|Seaweed}}|+{{#var:Seaweed total stock}}*{{GEValue|Seaweed}}}}}}
|Input1value = 1
|Input2 = Magic notepaper
|Input2num = {{#var:Magic notepaper total}}
|Input3 = Pack yak pouch
|Input3num = 1
|Input4 = Fire rune
|Input4num = 2
|Input5 = Water rune
|Input5num = 2
|Input6 = Law rune
|Input6num = 2
|Input7 = Banana
|Input7num = 1

|Output{{+=|Output counter|1|echo=1}} = Air rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Air rune}}<{{GEP|Air rune}}|{{#var:Air rune total stock}}+{{#var:Free Air rune total stock}}|{{#var:Free Air rune total stock}}}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Air rune}}>={{GEP|Air rune}}|Not currently profitable. Only get the free runes}}
|Output{{+=|Output counter|1|echo=1}} = Water rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Water rune}}<{{GEP|Water rune}}|{{#var:Water rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Water rune}}>={{GEP|Water rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Earth rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Earth rune}}<{{GEP|Earth rune}}|{{#var:Earth rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Earth rune}}>={{GEP|Earth rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Fire rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Fire rune}}<{{GEP|Fire rune}}|{{#var:Fire rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Fire rune}}>={{GEP|Fire rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Mind rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Mind rune}}<{{GEP|Mind rune}}|{{#var:Mind rune total stock}}+{{#var:Free Mind rune total stock}}|{{#var:Free Mind rune total stock}}}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Mind rune}}>={{GEP|Mind rune}}|Not currently profitable. Only get the free runes}}
|Output{{+=|Output counter|1|echo=1}} = Body rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Body rune}}<{{GEP|Body rune}}|{{#var:Body rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Body rune}}>={{GEP|Body rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Chaos rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Chaos rune}}<{{GEP|Chaos rune}}|{{#var:Chaos rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Chaos rune}}>={{GEP|Chaos rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Cosmic rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Cosmic rune}}<{{GEP|Cosmic rune}}|{{#var:Cosmic rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Cosmic rune}}>={{GEP|Cosmic rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Astral rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Astral rune}}<{{GEP|Astral rune}}|{{#var:Astral rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Astral rune}}>={{GEP|Astral rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Nature rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Nature rune}}<{{GEP|Nature rune}}|{{#var:Nature rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Nature rune}}>={{GEP|Nature rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Death rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Death rune}}<{{GEP|Death rune}}|{{#var:Death rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Death rune}}>={{GEP|Death rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Law rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Law rune}}<{{GEP|Law rune}}|{{#var:Law rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Law rune}}>={{GEP|Law rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Blood rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Blood rune}}<{{GEP|Blood rune}}|{{#var:Blood rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Blood rune}}>={{GEP|Blood rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Soul rune
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Soul rune}}<{{GEP|Soul rune}}|{{#var:Soul rune total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Soul rune}}>={{GEP|Soul rune}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Feather
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Feather}}<{{GEP|Feather}}|{{#var:Feather total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Feather}}>={{GEP|Feather}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Yak-hide
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Yak-hide}}<{{GEP|Yak-hide}}|{{#var:Yak-hide total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Yak-hide}}>={{GEP|Yak-hide}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Flies
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Flies}}<{{GEP|Flies}}|{{#var:Flies total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Flies}}>={{GEP|Flies}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Nuts
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Nuts}}<{{GEP|Nuts}}|{{#var:Nuts total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Nuts}}>={{GEP|Nuts}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Beetle bits
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Beetle bits}}<{{GEP|Beetle bits}}|{{#var:Beetle bits total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Beetle bits}}>={{GEP|Beetle bits}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Vial of water
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Vial of water}}<{{GEP|Vial of water}}|{{#var:Vial of water total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Vial of water}}>={{GEP|Vial of water}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Bomb vial
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Bomb vial}}<{{GEP|Bomb vial}}|{{#var:Bomb vial total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Bomb vial}}>={{GEP|Bomb vial}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw rabbit
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw rabbit}}<{{GEP|Raw rabbit}}|{{#var:Raw rabbit total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw rabbit}}>={{GEP|Raw rabbit}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw beef
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw beef}}<{{GEP|Raw beef}}|{{#var:Raw beef total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw beef}}>={{GEP|Raw beef}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw bird meat
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw bird meat}}<{{GEP|Raw bird meat}}|{{#var:Raw bird meat total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw bird meat}}>={{GEP|Raw bird meat}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw rat meat
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw rat meat}}<{{GEP|Raw rat meat}}|{{#var:Raw rat meat total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw rat meat}}>={{GEP|Raw rat meat}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw bear meat
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw bear meat}}<{{GEP|Raw bear meat}}|{{#var:Raw bear meat total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw bear meat}}>={{GEP|Raw bear meat}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Raw chicken
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Raw chicken}}<{{GEP|Raw chicken}}|{{#var:Raw chicken total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Raw chicken}}>={{GEP|Raw chicken}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Cooked rabbit
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Cooked rabbit}}<{{GEP|Cooked rabbit}}|{{#var:Cooked rabbit total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Cooked rabbit}}>={{GEP|Cooked rabbit}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Cooked meat
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Cooked meat}}<{{GEP|Cooked meat}}|{{#var:Cooked meat total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Cooked meat}}>={{GEP|Cooked meat}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Cooked chicken
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Cooked chicken}}<{{GEP|Cooked chicken}}|{{#var:Cooked chicken total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Cooked chicken}}>={{GEP|Cooked chicken}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Empty sack
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Empty sack}}<{{GEP|Empty sack}}|{{#var:Empty sack total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Empty sack}}>={{GEP|Empty sack}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Bucket
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Bucket}}<{{GEP|Bucket}}|{{#var:Bucket total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Bucket}}>={{GEP|Bucket}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Plant pot
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Plant pot}}<{{GEP|Plant pot}}|{{#var:Plant pot total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Plant pot}}>={{GEP|Plant pot}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Steel 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Steel 2h crossbow}}<{{GEP|Steel 2h crossbow}}|{{#var:Steel 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Steel 2h crossbow}}>={{GEP|Steel 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Iron crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Iron crossbow}}<{{GEP|Iron crossbow}}|{{#var:Iron crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Iron crossbow}}>={{GEP|Iron crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Bronze crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Bronze crossbow}}<{{GEP|Bronze crossbow}}|{{#var:Bronze crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Bronze crossbow}}>={{GEP|Bronze crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Steel crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Steel crossbow}}<{{GEP|Steel crossbow}}|{{#var:Steel crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Steel crossbow}}>={{GEP|Steel crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Mithril 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Mithril 2h crossbow}}<{{GEP|Mithril 2h crossbow}}|{{#var:Mithril 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Mithril 2h crossbow}}>={{GEP|Mithril 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Adamant 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Adamant 2h crossbow}}<{{GEP|Adamant 2h crossbow}}|{{#var:Adamant 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Adamant 2h crossbow}}>={{GEP|Adamant 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Iron 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Iron 2h crossbow}}<{{GEP|Iron 2h crossbow}}|{{#var:Iron 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Iron 2h crossbow}}>={{GEP|Iron 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Mithril crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Mithril crossbow}}<{{GEP|Mithril crossbow}}|{{#var:Mithril crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Mithril crossbow}}>={{GEP|Mithril crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Bronze 2h crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Bronze 2h crossbow}}<{{GEP|Bronze 2h crossbow}}|{{#var:Bronze 2h crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Bronze 2h crossbow}}>={{GEP|Bronze 2h crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Adamant crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Adamant crossbow}}<{{GEP|Adamant crossbow}}|{{#var:Adamant crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Adamant crossbow}}>={{GEP|Adamant crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand steel crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand steel crossbow}}<{{GEP|Off-hand steel crossbow}}|{{#var:Off-hand steel crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand steel crossbow}}>={{GEP|Off-hand steel crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand adamant crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand adamant crossbow}}<{{GEP|Off-hand adamant crossbow}}|{{#var:Off-hand adamant crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand adamant crossbow}}>={{GEP|Off-hand adamant crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand mithril crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand mithril crossbow}}<{{GEP|Off-hand mithril crossbow}}|{{#var:Off-hand mithril crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand mithril crossbow}}>={{GEP|Off-hand mithril crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand bronze crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand bronze crossbow}}<{{GEP|Off-hand bronze crossbow}}|{{#var:Off-hand bronze crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand bronze crossbow}}>={{GEP|Off-hand bronze crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Off-hand iron crossbow
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Off-hand iron crossbow}}<{{GEP|Off-hand iron crossbow}}|{{#var:Off-hand iron crossbow total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Off-hand iron crossbow}}>={{GEP|Off-hand iron crossbow}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Limestone brick
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Limestone brick}}<{{GEP|Limestone brick}}|{{#var:Limestone brick total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Limestone brick}}>={{GEP|Limestone brick}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Pineapple
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Pineapple}}<{{GEP|Pineapple}}|{{#var:Pineapple total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Pineapple}}>={{GEP|Pineapple}}|Not currently profitable}}
|Output{{+=|Output counter|1|echo=1}} = Seaweed
|Output{{#var:Output counter}}num = {{#ifexpr:{{GEValue|Seaweed}}<{{GEP|Seaweed}}|{{#var:Seaweed total stock}}|0}}
|Output{{#var:Output counter}}note = {{#ifexpr:{{GEValue|Seaweed}}>={{GEP|Seaweed}}|Not currently profitable}}

|Category        = Collecting
|Members         = Yes
|Intensity       = Moderate

|Details         =

This comprehensive Mega shop run moneymaking guide concentrates on one of the most reliable methods for earning money in the game of Runescape, which is through shops. The guide specifically outlines 12 individual shop moneymakers and offers an efficient way of completing all of them in a single run. Moreover, it provides a list of items and alternatives that enable players to benefit from the guide, along with tips and tricks for optimizing profits through effective routing and inventory management. This guides aim is to assist players of all levels the ability to generate income through shop runs.
}}
</tabber>

<tabber>
Optimal setup=
{{Inventory|align=right
|Monkey greegree|Magic notepaper|Amulet of glory|Ectophial
|Fire rune|Water rune|Law rune|Banana
|Pack yak pouch|Explorer's ring 3|
||||
||||
||||
}}
{{Equipment|align=right
| caption    = A message to display at the bottom
| pocket = Attuned crystal teleport seed
| helm   = Mask of the Dagannoth
| neck   = Skills necklace
| cape   = Slayer cape (t)
| weap   =  Wilderness sword 1
| body   =  Agile top
| legs   =  Agile legs
| shield = Augmented enhanced Excalibur
| gloves = Karamja gloves 3
| boots  = Fremennik sea boots 4
| ring   = Luck of the Dwarves
}}
Equipment

This setup is based around using best in slot items, with lots of requirements behind them. Setup 2 has replacement items if you lack particular levels or task completions
* {{mmgreq|Mask of the Dagannoth|required=recommended}} - To teleport to the Lighthouse
* {{mmgreq|Attuned crystal teleport seed|required=recommended}} - To teleport to Meilyr Clan
* {{mmgreq|Skills necklace|required=recommended}} - To teleport to the Fishing guild
* {{mmgreq|Agile top|required=recommended}} and {{mmgreq|Agile legs|required=recommended}} - To reduce weight whilst running between shops
* {{mmgreq|Slayer cape|required=recommended}} - To teleport to Mandrith
* {{mmgreq|Wilderness sword 1|required=recommended}} - To teleport to Edgeville
* {{mmgreq|Augmented enhanced Excalibur}} with {{mmgreq|Mobile|required=recommended}} - To speed up run times with Bladed Dive and Surge in combination with wilderness sword 1
* {{mmgreq|Karamja gloves 3|required=recommended}} - To teleport to Shilo village
* {{mmgreq|Fremennik sea boots 4|required=recommended}} - To teleport to Rellekka
* {{mmgreq|Luck of the Dwarves|required=recommended}} - To teleport to Miscellania and Keldagrim
Inventory
* {{mmgreq|Monkey greegree|required=recommended}} - To teleport to Ape Atoll using the fire runes, water runes, law rune and banana
* {{mmgreq|Magic notepaper|required=recommended}} - To note items from shops during the run
* {{mmgreq|Amulet of glory|required=recommended}} - To teleport to Al Kharid
* {{mmgreq|Ectophial|required=recommended}} - To teleport to Ectofuntus
* {{mmgreq|Pack yak pouch|required=recommended}} - To increase inventory size
* {{mmgreq|Explorer's ring 3|required=recommended}} - To teleport to Falador cabbage patch
|-|
Setup 2=
{{Inventory|align=right
|Monkey greegree|Magic notepaper|Amulet of glory|Ectophial
|Fire rune|Water rune|Law rune|Banana
|War tortoise pouch|crystal teleport seed|Lighthouse Teleport
||||
||||
||||
}}
{{Equipment|align=right
| caption    = A message to display at the bottom
| neck   = Skills necklace
| weap   =  Wilderness sword 1
| shield = Augmented enhanced Excalibur
| ring   = Ring of Wealth
}}
Replacement Equipment

If you're missing any of the items, the replacement method is detailed below. Each replacement will increase the time it takes to complete the run
*Most items can simply be replaced by using the closest lodestone and running further
*Fremennik sea boots 4 can be replaced with Fremennik Province lodestone and running north
*Attuned crystal teleport seed can be replaced with Prifddinas lodestone and running west then south or Crystal teleport seed
*Wilderness sword 1 is useful for bladed dive and teleporting to Edgeville; lodestone or another weapon can be a replacement
*Agile top and Agile legs can be ignored however the weight increase may require you to drink a Super energy
*Karamja gloves 3 can be replaced by using the Shilo Village cart system, which is run by Hajedy in Brimhaven
*Mask of the Dagannoth can be replaced with Lighthouse Teleport or teleporting with Games necklace to Barbarian Outpost and hopping over the stones
*Getting to Etceteria is via the Spirit tree next to Player-owned farm. This can be replaced by teleporting to Miscellania via the Luck of the Dwarves and then running east to Etceteria
*Luck of the Dwarves can be replaced with using the ring of wealth to teleport to Miscellania and then running east. Keldagrim can be travelled to by using the Keldagrim trapdoor
*Slayer cape (t) can be replaced with using the Edgeville lever after buying runes from the Battle Runes, then running west

Replacement inventory items
* Ape Atoll Teleport can be replaced by using Fairy ring {{fairycode|CLR}} or travelling via Daero at the {{floorNumber|2}} of the Grand Tree
*Ectophial can be replaced with Canifis lodestone and running East
*Pack yak pouch can be replaced with a smaller Beast of Burden such as War tortoise or Spirit terrorbird
*Magic notepaper can be replaced with Beast of Burden and more banking inbetween teleports, ideally War's Retreat
*Amulet of glory can be replaced with Al Kharid lodestone and running south
*Explorer's ring 3 can be replaced with Taverley lodestone and running north
</tabber>

===== Notes =====
*It's highly recommended to use Law runes for fast teleports to lodestones
*There are other shop runs that haven't been included in this guide, due to inventory space and profit they have been excluded from this guide. This potentially could change at a later date with new moneymakers coming out with each update
*The more traditional moneymakers such as vis, raids, pof and flasks haven't been included as this is purely shops to save on having to bank and change items
*The output list above shows the large number of items which you may not have in your bank, so it's worth checking that you have space for potentially 51 new items
*The Wilderness sword 1, Explorer's ring 3, Karamja gloves 3, and the Fremennik sea boots 4 are the minimum task difficulty required without using replacements, if you own a higher tier use that instead
*If you're missing any of the requirements, skip the step
*This guide involves going into the Wilderness, so make sure you aren't skulled beforehand
*Due to price changes on the Grand Exchange, some items may result in a net loss. Check the shop's stock on their pages to verify

===== Order of steps=====
The letters and numbers in bold are the teleport shortcut keys
{{Checklist|
* Teleport to Lunar Isle lodestone (ALT + L) and run north to Baba Yaga's Magic Shop, buy all runes except Mind, Chaos, Death, Law, and Blood runes
* Teleport to Yanille lodestone (Y) and run east to the Pet Shop (Yanille) and buy all of the nuts, flies and beetle bits - noting all
*Run east to the Wizards' Guild, go upstairs to the Magic Guild Store - Runes and Staves and buy all runes except Mind, Chaos, Death, Law and Blood runes
*Teleport to Al Kharid lodestone (A) and run north to Ali's Discount Wares and buy all runes except Law, Chaos, Death and Blood runes
*Teleport to Edgeville using Wilderness sword 1, run north-east across the border to the Mage of Zamorak and buy all runes except Mind, Chaos, Death and Blood runes from Battle Runes
*Teleport with Slayer cape to Mandrith (1)
*Run east to Lundail's Arena-side Rune Shop by cutting the webs and climbing down the ladder, buy all runes except Mind, Chaos, Law and Death runes
*Teleport to Port Sarim lodestone (P) and run north to Betty's Magic Emporium and buy all runes except Mind, Chaos and Death runes
*Run south to Gerrant's Fishy Business and buy all of the feathers
*Run south and travel to the Void Knights' Outpost by talking to the Squire, run north to the Void Knight Magic Store and buy all runes except Mind, Chaos and Death runes 
*Teleport with Ape Atoll teleport to Ape Atoll, equip the greegree, climb down the stairs and run west to Tutab's Magical Market, buy all runes except Law runes
*Teleport to Burthorpe lodestone (B)
*Run east to Carwen Essencebinder Magical Runes Shop and buy all runes except Mind, Chaos and Death runes
*Teleport to Varrock lodestone (V) and run east to Aubury's Rune Shop and buy all runes except Mind, Chaos and Death Runes
*Teleport to Anachronia lodestone (ALT + D) and run north to Rune Shop (Anachronia) and buy all runes except Mind, Chaos and Death runes
*Teleport to Lumbridge lodestone (L) and run north to Lumbridge Fishing Supplies and buy all of the feathers
*Teleport with the Amulet of glory to Al Kharid (4) and buy all of the feathers from Shantay
*Teleport to Draynor lodestone (D) and run north to Ava inside the Draynor Manor and buy all of the feathers from Ava's Odds and Ends
*Teleport with the Skills necklace to the Fishing Guild and enter the windmill to the east, buy all of the item packs from Richard's Farming Shop
*Run back to the Fishing guild and buy all of the feathers from Fishing Guild Shop
*Teleport to Rellekka using the Fremennik sea boots 4 and buy all of the feathers from Fremennik Fishmonger
*Run west to the other side of the market and buy all water vial packs from Sigmund the Merchant
*Run to the north east dock and sail to Jatizso and buy all of the yak-hide from Vanligga Gastfrihet
*Teleport to Player-owned farm and use the Spirit tree to travel to Etceteria (7), run north to Etceteria Fish and buy all of the feathers
*Teleport to Miscellania with the Luck of the Dwarves, go down the stairs and buy all of the feathers from Island Fishmonger
*Teleport to Menaphos lodestone (M) and run south to Meena's Fishing Shop and buy all of the feathers
*Teleport with Karamja gloves 3 to Shilo village, climb up the ladder and run south to Obli's General Store to buy all of the vial of water packs
*Run east to Fernahei's Fishing Hut and buy all of the feathers
*Teleport to cabbage patch with Explorer's ring (or teleport to Port Sarim lodestone (P) and run north) and buy all of the item packs from Sarah's Farming Shop
*Teleport to Taverley and buy item packs from Head Farmer Jones's Farming Shop
*Run south then east across the bridge to Jatix's Herblore Shop and buy all of the vial of water packs and bomb vials
*Teleport with the attuned crystal teleport seed to Meilyr (9) and run north to Lady Meilyr and buy all of the vial of water packs and bomb vials
*Teleport with the Mask of the Dagannoth to the Lighthouse, climb up the stairs and buy all of the vial of water packs from The Lighthouse Store
*Teleport to Oo'glog lodestone (O) and run south and then east to Gift Shop and buy all of the feathers
*Run east and bank everything except the ectophial and magic notepaper
*Buy all of the meat from Fresh Meat
*Teleport with the ectophial to the Ectofuntus and run west to Alice's Farming Shop and buy all of the item packs
*Teleport to Catherby lodestone (C) and run west to Vanessa's Farming Shop and buy all of the item packs
*Run south and buy all of the seaweed and pineapples from Arhein's Store
*Teleport to Taverley lodestone (T) and run north to the cave entrance, enter and go to the Crossbow Shop (White Wolf Mountain) and buy all of the crossbows - noting all
*Teleport with the Luck of the Dwarves to Keldagrim and run north then east then south and go to the Crossbow Shop (Keldagrim) inside the Consortium and buy all of the crossbows - noting all
*Teleport back to Keldagrim with the Luck of the Dwarves and bank all items in your inventory
*Buy all of the Limestone bricks from the Stonemason, banking when your inventory is full
*Teleport to Fort Forinthry lodestone (ALT + W) and run into the fort and west to Bill, then buy all of the Limestone bricks from Construction Supplies, banking when your inventory is full
*Run North to Granny Rowan's Supplies and buy all vial of water packs and bomb vials
}}

{| class="wikitable" style="margin: 0 auto;"
|+ The individual guides to each of the moneymakers included in this collection are:
|-
| Buying runes || Buying items from pet shop || Buying meat from Chargurr
|-
| Buying vials of water || Buying feathers || Buying yak-hide
|-
| Buying items from farm shops|| Buying supplies from the Stonemason|| Buying seaweed and pineapples
|}
