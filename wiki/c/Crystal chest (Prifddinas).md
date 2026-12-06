# Crystal chest (Prifddinas)

Bron: https://runescape.wiki/w/Crystal_chest_(Prifddinas) (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37271500 · 2026-11-13
Categorieën: Luck

{{Otheruses|the Crystal chest|the Thieving chests|Chest (Cadarn district)}}
{{Infobox Scenery
|name = Crystal chest
|image = 
|release = 22 September 2014
|update = Prifddinas - Lost City of the Elves
|members = Yes
|quest = Plague's End
|examine = A crystal key can open it.
|options = Open, Examine
|location = Prifddinas
|map = {{Object map|objectname=Crystal chest|objectid=92627|mapID=28|2182,3280}}
|leagueRegion = Tirannwn
|configname = elf_2014_chest_stone_closed
|id = 92627
}}
The crystal chest is a treasure chest located in Prifddinas in the Iorwerth Clan district, just to the west of the altar. The chest can only be opened with a crystal key. Opening the crystal chest grants a variety of rewards, which always include an uncut dragonstone. The key is used once and disappears upon usage. The chests are included among the actions that can provide a money tree seed, regardless of the reward received from the chest.

Attempting to open the chest without the crystal key yields the message: {{RSFont|This chest is securely locked shut.}}

==Rewards==
It has a different drop table than the crystal chest in Taverley. It is recommended that the player wears a luck enhancer when opening either crystal chest. Higher tier luck will provide better rewards.

{{Average drop value|droptext=loot}}

===100%===
{{DropsTableHead}}
{{DropsLineReward|name=Uncut dragonstone|quantity=1|rarity=Always}}
{{DropsTableBottom}}

===Main drop===
{{#vardefine:crystalKey|{{GEP|Crystal key|1}}}}
====Possibility 1 - Dragonstone armour piece====
{{#vardefine:PrifOne|{{#expr:({{GEP|Uncut dragonstone|1}}+{{GEP|Dragonstone helm|0.2}}+{{GEP|Dragonstone hauberk|0.2}}+{{GEP|Dragonstone greaves|0.2}}+{{GEP|Dragonstone gauntlets|0.2}}+{{GEP|Dragonstone boots|0.2}}) round 0}}}}
This table has a 1/6801 ({{#expr:1/6801 * 100 round 3}}%) chance to be rolled.{{CiteTwitter|author=Mod Timbo|url=https://twitter.com/JagexTimbo/status/557600452150579200|quote=Soulstones from HM GWD: 1/25 {{!}} Dragonstone Armour: 1/6801 for any piece from Crystal Chest or 1/907 for any piece from Crystal Triskelion...|date=20 January 2015|archiveurl=https://reldo.runescape.wiki/i/98875|archivedate=21 January 2015|name=armour}} When rolled, a piece of dragonstone armour is guaranteed to be obtained, each equally likely.

The expected value of Possibility 1 is {{Coins|{{#var:PrifOne}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifOne}}}} if buying the crystal key on the GE.

{{DropsTableHead}}
{{DropsLineReward|name=Dragonstone helm|quantity=1|rarity=1/34005|raritynotes={{DropNote|name=dragonstone2|1/6,801 chance to obtain any dragonstone armour piece. 1/34,005 to obtain a specific piece.}}}}
{{DropsLineReward|name=Dragonstone hauberk|quantity=1|rarity=1/34005|raritynotes={{DropNote|name=dragonstone2}}}}
{{DropsLineReward|name=Dragonstone greaves|quantity=1|rarity=1/34005|raritynotes={{DropNote|name=dragonstone2}}}}
{{DropsLineReward|name=Dragonstone gauntlets|quantity=1|rarity=1/34005|raritynotes={{DropNote|name=dragonstone2}}}}
{{DropsLineReward|name=Dragonstone boots|quantity=1|rarity=1/34005|raritynotes={{DropNote|name=dragonstone2}}}}
{{DropsTableBottom}}

====Possibility 2 - Tree seeds====
{{#vardefine:PrifTwo|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Yew seed|.27}}+{{GEP|Papaya tree seed|.63}}+{{GEP|Elder seed|.09}}}}}}
This table has a 500/6801 ({{#expr:500/6801 * 100 round 2}}%) chance to be rolled. When rolled, you are guaranteed to get one of the items below, with yew seed at a 3/11 chance, papaya tree seed at 7/11, and elder seed at 1/11.

The expected value of Possibility 2 is {{Coins|{{#var:PrifTwo}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifTwo}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Yew seed|quantity=1|rarity=1/{{#expr:1/(500/6801 * 3/11) round 1}}|raritynotes={{DropNote|name=tree|With Possibility 2, you are guaranteed to get either a yew seed, papaya tree seed, or elder seed.}}}}
{{DropsLineReward|name=Papaya tree seed|quantity=1|rarity=1/{{#expr:1/(500/6801 * 7/11) round 1}}|raritynotes={{DropNote|name=tree}}}}
{{DropsLineReward|name=Elder seed|quantity=1|rarity=1/{{#expr:1/(500/6801 * 1/11) round 0}}|raritynotes={{DropNote|name=tree}}}}
{{DropsTableBottom}}

====Possibility 3 - Tooth half of a key====
{{#vardefine:PrifThree|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Tooth half of a key|1}}}}}}
This table has a 600/6801 ({{#expr:600/6801 * 100 round 2}}%) chance to be rolled. When rolled, you are guaranteed to get a tooth half of a key.

The expected value of Possibility 3 is {{Coins|{{#var:PrifThree}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifThree}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Tooth half of a key|quantity=1|rarity=600/6801}}
{{DropsTableBottom}}

====Possibility 4 - Loop half of a key====
{{#vardefine:PrifFour|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Loop half of a key|1}}}}}}
This table has a 600/6801 ({{#expr:600/6801 * 100 round 2}}%) chance to be rolled. When rolled, you are guaranteed to get a loop half of a key.

The expected value of Possibility 4 is {{Coins|{{#var:PrifFour}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifFour}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Loop half of a key|quantity=1|rarity=600/6801}}
{{DropsTableBottom}}

====Possibility 5 - Herb seeds====
{{#vardefine:PrifFive|{{#expr:{{GEP|Uncut dragonstone}}+{{GEP|Dwarf weed seed}}*.2+{{GEP|Torstol seed|2}}*.8}}}}
This table has a 500/6801 ({{#expr:500/6801 * 100 round 2}}%) chance to be rolled. When rolled, you are guaranteed to get one of the items below, with dwarf weed seed at a 20% chance and torstol at 80%.

The expected value of Possibility 5 is {{Coins|{{#var:PrifFive}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifFive}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Dwarf weed seed|quantity=1|rarity=1/{{#expr:1/(500/6801 * 1/5) round 1}}|raritynotes={{DropNote|name=herbseed|With Possibility 5, you are guaranteed to get either a dwarf weed seed or torstol seeds.}}}}
{{DropsLineReward|name=Torstol seed|quantity=2|rarity=1/{{#expr:1/(500/6801 * 4/5) round 1}}|raritynotes={{DropNote|name=herbseed}}}}
{{DropsTableBottom}}

====Possibility 6 - Stone spirits====
{{#vardefine:PrifSix|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Orichalcite stone spirit|3}}+{{GEP|Drakolith stone spirit|3}}}}}}
This table has a 700/6801 ({{#expr:700/6801 * 100 round 2}}%) chance to be rolled. When rolled, you are guaranteed to get all items in this table.

The expected value of Possibility 6 is {{Coins|{{#var:PrifSix}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifSix}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Orichalcite stone spirit|quantity=3|rarity=700/6801}}
{{DropsLineReward|name=Drakolith stone spirit|quantity=3|rarity=700/6801}}
{{DropsLineReward|name=Corrupted ore|quantity=50|rarity=700/6801|gemw=no}}
{{DropsTableBottom}}

====Possibility 7 - Huge bladed rune salvage====
{{#vardefine:PrifSeven|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Huge bladed rune salvage|2}}}}}}
This item has a 400/6801 ({{#expr:400/6801 * 100 round 2}}%) chance to be rolled.

The expected value of Possibility 7 is {{Coins|{{#var:PrifSeven}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifSeven}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Huge bladed rune salvage|quantity=2|rarity=400/6801}}
{{DropsTableBottom}}

====Possibility 8 - Large and medium plated rune salvage====
{{#vardefine:PrifEight|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Medium plated rune salvage|1}}+{{GEP|Large plated rune salvage|1}}}}}}
This table has a 600/6801 ({{#expr:600/6801 * 100 round 2}}%) chance to be rolled. When rolled, you are guaranteed to get all items in this table.

The expected value of Possibility 8 is {{Coins|{{#var:PrifEight}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifEight}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Medium plated rune salvage|quantity=1|rarity=600/6801}}
{{DropsLineReward|name=Large plated rune salvage|quantity=1|rarity=600/6801}}
{{DropsTableBottom}}

====Possibility 9 - Large plated rune salvage====
{{#vardefine:PrifNine|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Large plated rune salvage|1}}}}}}
This item has a 700/6801 ({{#expr:700/6801 * 100 round 2}}%) chance to be rolled.

The expected value of Possibility 9 is {{Coins|{{#var:PrifNine}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifNine}}}} , if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Large plated rune salvage|quantity=1|rarity=700/6801}}
{{DropsTableBottom}}

====Possibility 10 - Runite stone spirits====
{{#vardefine:PrifTen|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Runite stone spirit|5}}}}}}
This item has a 600/6801 ({{#expr:600/6801 * 100 round 2}}%) chance to be rolled.

The expected value of Possibility 10 is {{Coins|{{#var:PrifTen}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifTen}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Runite stone spirit|quantity=5|rarity=600/6801}}
{{DropsTableBottom}}

====Possibility 11 - Talismans====
{{#vardefine:PrifEleven|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Fire talisman|5}}+{{GEP|Water talisman|2}}}}}}
This table has a 500/6801 ({{#expr:500/6801 * 100 round 2}}%) chance to be rolled. When rolled, you are guaranteed to get all items in this table.

The expected value of Possibility 11 is {{Coins|{{#var:PrifEleven}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifEleven}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Fire talisman|quantity=5|rarity=500/6801}}
{{DropsLineReward|name=Water talisman|quantity=2|rarity=500/6801}}
{{DropsTableBottom}}

====Possibility 12 - Uncut gems====
{{#vardefine:PrifTwelve|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Uncut diamond|3}}+{{GEP|Uncut ruby|3}}}}}}
This table has a 600/6801 ({{#expr:600/6801 * 100 round 2}}%) chance to be rolled. When rolled, you are guaranteed to get all items in this table.

The expected value of Possibility 12 is {{Coins|{{#var:PrifTwelve}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifTwelve}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Uncut ruby|quantity=3|rarity=600/6801}}
{{DropsLineReward|name=Uncut diamond|quantity=3|rarity=600/6801}}
{{DropsTableBottom}}

====Possibility 13 - Lantadymes and crystal tree blossom====
{{#vardefine:PrifThirteen|{{#expr:{{GEP|Uncut dragonstone|1}}+{{GEP|Grimy lantadyme|5}}}}}}
This table has a 500/6801 ({{#expr:500/6801 * 100 round 2}}%) chance to be rolled. When rolled, you are guaranteed to get all items in this table.

The expected value of Possibility 13 is {{Coins|{{#var:PrifThirteen}}}}, which is a profit/loss of {{Coins|-{{#var:crystalKey}}+{{#var:PrifThirteen}}}} if buying the crystal key on the GE.
{{DropsTableHead}}
{{DropsLineReward|name=Grimy lantadyme|quantity=5|rarity=500/6801}}
{{DropsLineReward|name=Crystal tree blossom|quantity=1|rarity=500/6801|gemw=no}}
{{DropsTableBottom}}

===Money tree seed===
This drop will be rolled in addition to the main drop.

{{DropsTableHead}}
{{DropsLineReward|name=Money tree seed|quantity=1|rarity=Very rare}}
{{DropsTableBottom}}

==Probabilities with tier 4 luck==
{{Hatnote|The probabilities in this section are an estimation based on the data of 100,000 loots of the Prifddinas crystal chest while wearing Luck of the Dwarves.}}
{{Hatnote|The loot from the Prifddinas chest is not affected by the Voice of Seren.{{CiteReddit|url=https://www.reddit.com/r/runescape/comments/6k6z23/10k_crystal_chests_vos_vs_no_vos/djka99i/|title=10K crystal chests VoS vs. no VoS|author=Mod Hunter|date=29 June 2017|quote=If nothing else all of your testing has at least gained mod confirmation that there isn't - and has never been - any impact from the VoS on the crystal chest.|archiveurl=https://reldo.runescape.wiki/i/100071|archivedate=6 August 2020}}}}
{|class="wikitable align-right-2"
! Possibility
! Percentage
|-
| Possibility 1: Dragonstone armour
| {{#vardefineecho:PrifLuck1|0.013}}%
|-
| Possibility 2: Tree seeds
| {{#vardefineecho:PrifLuck2|7.517}}%
|-
| Possibility 3: Tooth half of a key
| {{#vardefineecho:PrifLuck3|9.157}}%
|-
| Possibility 4: Loop half of a key
| {{#vardefineecho:PrifLuck4|9.059}}%
|-
| Possibility 5: Herb seeds
| {{#vardefineecho:PrifLuck5|7.578}}%
|-
| Possibility 6: Orichalcite and drakolith stone spirits
| {{#vardefineecho:PrifLuck6|10.719}}%
|-
| Possibility 7: Huge bladed rune salvage
| {{#vardefineecho:PrifLuck7|6.270}}%
|-
| Possibility 8: Large and medium plated rune salvage
| {{#vardefineecho:PrifLuck8|8.949}}%
|-
| Possibility 9: Large plated rune salvage
| {{#vardefineecho:PrifLuck9|10.949}}%
|-
| Possibility 10: Runite stone spirits
| {{#vardefineecho:PrifLuck10|9.196}}%
|-
| Possibility 11: Talismans
| {{#vardefineecho:PrifLuck11|7.574}}%
|-
| Possibility 12: Gems
| {{#vardefineecho:PrifLuck12|9.058}}%
|-
| Possibility 13: Grimy lantadymes
| {{#vardefineecho:PrifLuck13|4.482}}%
|-
| Secondary: Money tree seed
| 0.080%{{Refn|group=n|Requires level 99 Farming. Secondary reward.}}
|}
{{Reflist|group=n}}

Using these probabilities, the expected average profit/loss, per crystal key, when looting the crystal chest is {{Coins|(-{{#var:crystalKey}})+((({{#var:PrifLuck2}}*{{#var:PrifTwo}})+({{#var:PrifLuck3}}*{{#var:PrifThree}})+({{#var:PrifLuck4}}*{{#var:PrifFour}})+({{#var:PrifLuck5}}*{{#var:PrifFive}})+({{#var:PrifLuck6}}*{{#var:PrifSix}})+({{#var:PrifLuck7}}*{{#var:PrifSeven}})+({{#var:PrifLuck8}}*{{#var:PrifEight}})+({{#var:PrifLuck9}}*{{#var:PrifNine}})+({{#var:PrifLuck10}}*{{#var:PrifTen}})+({{#var:PrifLuck11}}*{{#var:PrifEleven}})+({{#var:PrifLuck12}}*{{#var:PrifTwelve}})+({{#var:PrifLuck13}}*{{#var:PrifThirteen}}))/100) round 0}}, assuming the crystal key is bought at GE price and the Luck of the Dwarves ring is worn.

This excludes:
* crystal tree blossom, and corrupted ore, as they do not have an intrinsic value.
* dragonstone armour piece, as this possibility is much too rare to estimate with any acceptable accuracy
* money tree seed, as this is not a direct reward from the chest and does not replace any of the other rewards.

Estimate probabilities for non-guaranteed loot are:
* 8.675% chance of receiving elder seed when rolling possibility 1.
* 63.385% chance of receiving papaya tree seed when rolling possibility 1.
* 27.94% chance of receiving yew seed when rolling possibility 1.
* 20.39% chance of receiving dwarf weed seed when rolling possibility 2.
* 79.61% chance of receiving torstol seed when rolling possibility 2.

==Products==
{{Uses facility list|Crystal chest}}

==Transcript==
{{Hastranscript|scenery}}

==Update history==
{{UH|
* {{UL|type=update|update=Patch_Notes:_Dailyscape_Overhaul|date=16 March 2026}}
** The Motherlode Maw has been disabled and Crystal motherlode shards are no longer obtainable. You're still able to exchange any remaining Shards with Wythien as well as use any enhancers you already have. 

* {{UL|type=ninja|update=This Week In RuneScape - 01/09/20#Patch Notes|date=1 September 2020}}
** Crystal chests and crystal triskelion keys now use the standard reward chest interface, from which items can be banked directly.

* {{UL|type=patch|update=Patch Notes (4 May 2020)|date=4 May 2020}}
** Adamantite and coal stone spirits have been replaced by oricalcite and drakolith stone spirits for the Prifddinas crystal chest.

* {{UL|type=update|update=Prifddinas - Lost City of the Elves|date=22 September 2014}}
** Added to game.
}}

==References==
{{Reflist}}

{{Iorwerth Clan}}
{{Chests}}
