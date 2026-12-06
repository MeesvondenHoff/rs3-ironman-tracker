# Money making guide/Killing spiritual warriors

Bron: https://runescape.wiki/w/Money_making_guide/Killing_spiritual_warriors (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37308662 · 2026-11-29
Categorieën: MMG/Combat

{{cleanup|Methods section could use clean up/updating and maybe move things into reqs}}
{{Mmgtable
|Activity = Killing spiritual warriors
|Image = 
|Skill = 
* {{mmgreq|Slayer|99|reqnote=for Personal Slayer Dungeon|required=recommended}}
* {{mmgreq|Magic|90|required=recommended}}
* {{mmgreq|Prayer|95|required=recommended}}
* {{mmgreq|Invention|43|required=recommended}}
|Item = 
* {{mmgreq|Salve amulet (e)}}
* {{mmgreq|Recommended equipment for PvM/Magic|pic=Staff of light|txt=Tier 70+ Magic weaponry}}
* {{mmgreq|required=recommended|or|{{mmgreq|Ghost hunter equipment|pic=Ghost hunter goggles (70)}} or {{mmgreq|Recommended equipment for PvM/Magic|pic=Garb of subjugation|txt=Tier 70+ Magic armour}}}}
* {{mmgreq|Enhanced Excalibur}}
* {{mmgreq|Ancient elven ritual shard}}
* {{mmgreq|Spring cleaner}}
|Quest = 
* {{mmgreq|The Jack of Spades}}
* {{mmgreq|River of Blood|required=optional|reqnote=for berserk blood essence}}
|Experience1 = Magic
|Experience1num = 350
|Experience2 = Constitution
|Experience2num = 115.5
|Experience3 = Prayer
|Experience3note = (if using ectoplasmator)
|Experience3num = 15
|Experience4 = Herblore
|Experience4num = {{#expr:(((1/128)*17.6)+((1/256)*20)+((1/256)*25)+((1/256)*22.6)+((3/128)*5)+((1/512)*27.6)+((1/512)*26.2)+((2/128)*12.6)+((2/128)*7.6)+((2/128)*10))}}
|Experience4note = (if using herbicide)
|isperkill = y
|kph = 750
|Input1 = Spring
|Input1num = {{#expr:(1/10.7+1/21.3+1/32+1/32+2/64)}}
|Input2 = Divine charge
|Input2num = {{#expr:(3600*(5.39 )/3000)}}
|Input2isph = y
|Input3 = Magic notepaper
|Input3num = {{#expr:((8/128)+(8/128)+(8/128))}}
|Input3note = for noting super potions
|Input4 = Aggression flask (6)
|Input4num = {{#expr:10/6}}
|Input4isph = y
|Input5 = Potion reservoir
|Input5num = {{#expr:10/6}}
|Input5isph = y
|Input5value = {{#vardefineecho:reservoirCost|{GETotalqty¦name1=Potion flask ¦name2=Unpowered orb¦qty2=5/0.4228 ¦name3=Maple logs¦qty3=5/0.59} }}
|Input6 = Air rune
|Input6num = 1000
|Input6note = (3,000 if dual wielding)
|Input6isph = y
|Input7 = Coins
|Input7num = 4800
|Input7note = for repairing Cinderbanes
|Input7value = 1
|Input7isph = y
|Input8 = Congealed blood
|Input8num = 15
|Input8isph = y
|Input9 = XP Capacitor 5000 (inactive)
|Input9value = {GETotalqty¦name1=Junk refiner¦qty1=10/20¦name2=Large crate (historic components)¦qty2=100/1000¦name3=Small crate (classic components)¦qty3=5/100¦name4=Unpowered orb¦qty4=100/0.4228}
|Input9num = {{#vardefineecho:chargeValuePerKill|{{#expr:(350*0.1*0.5)/100000}}}}
|Output1 = Coins
|Output1num = {{#expr:
(
  ((1/10.7)*{{Alch|Medium bladed adamant salvage|low}})+
  ((1/32)*{{Alch|Large plated rune salvage|low}})+
  ((1/21.3)*{{Alch|Tiny spiky rune salvage|low}})+
  ((2*1/64)*{{Alch|Huge bladed rune salvage|low}})+
  ((1/32)*{{Alch|Medium bladed rune salvage|low}})+
  (9000*(1/21.3))+
  (7000*(1/9.14))
)
 round 0}}
|Output1value = 1
|Output1note = from coin drops and alched salvage
|Output2 = Super strength (3)
|Output2num = {{#expr:(8/128)}}
|Output3 = Super defence (3)
|Output3num = {{#expr:1*(8/128)}}
|Output4 = Super attack (3)
|Output4num = {{#expr:1*(8/128)}}
|Output5 = Ghostly essence
|Output5num = {{#expr:7.5*(1/256)}}
|Output6 = Grimy guam
|Output6num = {{#expr:1*(1/42.7)}}
|Output7 = Grimy marrentill
|Output7num = {{#expr:1*(1/56.9)}}
|Output8 = Grimy tarromin
|Output8num = {{#expr:1*(1/75.9)}}
|Output9 = Grimy harralander
|Output9num = {{#expr:1*(1/97.5)}}
|Output10 = Grimy irit
|Output10num = {{#expr:1*(1/171)}}
|Output11 = Grimy avantoe
|Output11num = {{#expr:1*(1/228)}}
|Output12 = Grimy kwuarm
|Output12num = {{#expr:1*(1/273)}}
|Output13 = Grimy cadantine
|Output13num = {{#expr:1*(1/341)}}
|Output14 = Grimy dwarf weed
|Output14num = {{#expr:1*(1/455)}}
|Output15 = Grimy lantadyme
|Output15num = {{#expr:1*(1/455)}}
|Output16 = XP Capacitor 5000 (charged)
|Output16num = {{#var:chargeValuePerKill}}
|Category = Combat/Mid
|Intensity = Low
|Details = The profit rate assumes {{#var:kph}} kills per hour and use of the gear setup below. Your actual profit may be higher or lower depending on your speed. Over 1000 kills per hour is possible with fully optimised gear and an Inquisitor staff, at the expense of AFK time.

==Setup==
{{R2Rbox/combat|Revolution bars need updating. Deep Impact was removed, and Dismember was reworked.|sect=y}}
The main priority of this setup is boosting damage and accuracy against the warriors to maximise drops. To this end, the Undead Slayer perk, Salve amulet (e), and 3 pieces of ghost hunter equipment provide a total 37% bonus damage against the warriors, drastically increasing kills per hour (with the ghost hunter equipment also providing an extra 10% experience per hour). 

Secondly, this setup is designed to allow for high kills per hours with minimum game interaction. Potion reservoirs are used to allow players to stay AFK for up to five minutes at a time, only checking back in to note potions. Players who don't mind checking in more often can use weapon poison+++ and Torment along with super prayer renewal potions and an ancient elven ritual shard to upkeep prayer.

Lastly, a large rune pouch packed with air, fire, and nature runes is used to save inventory space and allow for alching occasional rare drop table drops.

<tabber>
Maxed Gear=
This setup incorporates many of the suggested items to maximise efficiency for minimum effort. An enhanced gold accumulator is assumed to be on the toolbelt, and the Luck of the Dwarves relic power is assumed to be activated, freeing up the ring slot for a ring of vigour. The combination of Enhanced Excalibur, Sacrifice, and a blood necklace take care of sustain. With this setup, players only need to check in once every five minutes. A legendary pet is recommended to pick up potion drops.
<div style="display: flex; flex-flow: row wrap; justify-content: center; align-items: flex-end; margin: -10px;"><div style="min-width: 225px; margin: 10px;">{{Equipment
|align = 
|helm = Ghost hunter goggles
|pocket = Berserk blood essence
|cape = Ghost hunter backpack
|neck = Blood amulet of fury
|ammo = Large rune pouch
|weap = Augmented Inquisitor staff
|body = Augmented garb of subjugation
|legs = Ghost hunter legs
|gloves = Cinderbane gloves
|boots = Boots of subjugation
|ring = Ring of vigour
}}</div><div style="min-width: 174px; margin: 10px;">{{Inventory
|Potion reservoir\6|Aggression flask (6)|Aggression flask (6)|Aggression flask (6)
|Ghostly essence\1|Aggression flask (6)|Aggression flask (6)|Aggression flask (6)
|Herb bag|Gem bag (upgraded)|Spring cleaner 9001|Ectoplasmator
|Magic notepaper\250|XP Capacitor 5000 (charging)|XP Capacitor 5000 (inactive)|Slayer Codex
||||
||||
|||Dominion marker (stage 4)|Sealed clue scroll (hard)\1}}</div></div>

<div style="display: flex; flex-flow: row wrap; justify-content: center; align-items: flex-end;">
{{Action bar|Tsunami|Sunshine|Greater Chain|Corruption Blast|Dragon Breath|Wild Magic|Sacrifice|Sonic Wave|Tuska's Wrath|Combust|Deep Impact|||Undead Slayer (ability)}}</div>
|-|
Low Requirements=
This setup is designed for balancing maximum AFK time and minimum requirements. Potion reservoirs allow players to only check in once every five minutes (to prevent being kicked to lobby) to note potions. The combination of Ice Asylum, a blood necklace, and Sacrifice means players don't need to worry about health. This inventory support four-hour trips and can be easily scaled up by adding more aggression flasks (at the cost of being able to pick up fewer potions.) A legendary pet should be used to automatically pick up potion drops.
<div style="display: flex; flex-flow: row wrap; justify-content: center; align-items: flex-end; margin: -10px;"><div style="min-width: 225px; margin: 10px;">{{Equipment
|align = 
|helm = Ghost hunter goggles
|pocket = Illuminated Book of Balance
|cape = Ghost hunter backpack
|neck = Blood amulet of fury
|ammo = Large rune pouch
|weap = Augmented staff of light
|body = Augmented garb of subjugation
|legs = Ghost hunter legs
|gloves = Gloves of subjugation
|boots = Boots of subjugation
|ring = Luck of the Dwarves
}}</div><div style="min-width: 174px; margin: 10px;">{{Inventory
|Spring cleaner 9001|XP Capacitor 5000 (charging)|XP Capacitor 5000 (inactive)|XP Capacitor 5000 (inactive)
|Aggression flask (6)|Aggression flask (6)|Aggression flask (6)|Aggression flask (6)
|Aggression flask (6)|Aggression flask (6)|Aggression flask (6)|Aggression flask (6)
|Aggression flask (6)|Aggression flask (6)|Aggression flask (6)|Aggression flask (6)
|Magic notepaper\750|Ghostly essence\1|Potion reservoir\12|Advanced gold accumulator
||||
|||Slayer Codex|Sealed clue scroll (hard)\1}}</div></div>

<div style="display: flex; flex-flow: row wrap; justify-content: center; align-items: flex-end;">
{{Action bar|Ice Asylum|Tsunami|Sunshine|Chain|Corruption Blast|Dragon Breath|Sacrifice|Wild Magic|Sonic Wave|Tuska's Wrath|Combust|Deep Impact||||}}</div>
|-|
</tabber>

==Suggested perks==
<tabber>
Low-Cost Perk Combinations=
Precise 6 and Eruptive 4 are used as cheap perks that can still speed up kills per hour by over 15%. Biting 2 and Undead Slayer are also relatively easy to get on one armour gizmo using seven direct components, one undead component, and one living component. Lastly, Scavenging 3 is used to indirectly increase profits from the large amounts of free components it will give when killing spiritual warriors.
<br>
Weapon:
* {{Perk link|precise|6}} - (9 Historic components)
* {{Perk link|Eruptive|4}} - (7 Timeworn components)

Body armour:
* {{Perk link|scavenging|3}} - (9 Precious components)
* {{Perk link|biting|2|txt=Biting 2}} + {{Perk link|undead slayer}}
{{clear|right}}
|-|
Maxed Perk Combinations=
Aftershock 4 is an excellent AoE damage perk, and it makes a good combo with Planted Feet (Precise 5 and Planted Feet make a very slightly less effective combo, but are much less expensive and make minimal difference when compared to Aftershock 4 + Planted Feet). Ruthless 3 gives a constant 7.5% damage boost due to high kill rates, and comboes very easily with Eruptive 4 for additional damage. Biting 4 is used as the best damage boosting armour perk when taking AoE damage into account, made even better when comboed with Undead Slayer.  Lastly, Scavenging 4 (ideally alone, since Looting clutters up the loot drops) gives boatloads of free components.
<br>
Weapon:
* {{Perk link|aftershock|4}} + {{Perk link|planted feet}} OR {{Perk link|precise|5}} + {{Perk link|planted feet}}
* {{Perk link|Eruptive|4}} + {{Perk link|ruthless|3}}

Body armour:
* {{Perk link|biting|4}} + {{Perk link|undead slayer}}
* {{Perk link|scavenging|4}}
{{clear|right}}
|-|
</tabber>

==More information==
Spiritual warriors commonly drop a variety of salvage items, which the spring cleaner will alchemise directly to coins for the bulk of money made from this method. Magic notepaper should be used to note the potions and herbs that the player desires - you will make quite a bit of extra money per hour doing so without significantly impacting kills per hour if using area loot. Magic notepaper costs {{GEP|Magic notepaper}} coins each. Stone spirits, while not as profitable, can also be collected due to being easily stackable. A gem bag may also be useful to collect uncut gems.

Combat-wise, spiritual warriors are not particularly threatening, meaning even medium level armour is enough to tank their attacks. With a tier 90 staff, Enhanced Excalibur and the Sacrifice ability can provide enough healing to sustain you without the use of Soul Split or food. If these items are not available, a Bunyip familiar or the sharks the warriors drop should provide the extra healing required.

The ideal location to fight spiritual warriors is the small room of the Sunken Pyramid, requiring {{skill clickpic|Slayer|99}} and five total spiritual warrior souls for a player to set up. This keeps the player away from other monsters in the dungeon, which can impede kill rates. Make sure to select the warrior(s) of your choosing before starting this method, for this determines the perks the player is aiming for. 

Each god's warriors drop warpriest of their faction as a rare tertiary drop. With the appropriate Invention level, these may be disassembled into components for use in gizmo shells. Armadylean, Saradominist and Zamorakian warriors are ideal for this method because their warpriest drops can be converted into said god's components - Armadyl components can be turned into Precise 6 combos, Zamorak components can be turned into Impatient, Devoted, and Imp-Souled, while Saradomin components are used with Zamorak components for a Devoted and Impatient combo, all of which are incredibly valuable for high-level bossing (apart from Imp-Souled, which is a very good skilling perk). Bandos components can be used for Genocidal, but this sees very little use outside of Slayer purposes and thus, Bandosian warriors are highly discouraged. Note that the warpriest drops only occur based on what the player does not currently own. It is recommended to keep the curiass and greaves (body and legs) in the bank, since they have a warning prompt when attempting to disassemble them; the other parts do not.

With both a spring cleaner and an advanced gold accumulator, players can easily make significant amounts of money while only checking the game at 5 minute intervals to top off their potion effects, loot items and heal if need be. 

==Useful items/abilities==
The following items and abilities are useful for fully optimizing experience, kills, and profit per hour, in rough order of most useful to least useful:
* {{plink|Advanced gold accumulator}} - passively collects an extra {{MmgCoins|{{#expr:8193*(18/128) round 0}}}} per hour in raw coin drops
* {{plink|Dominion marker (stage 4)}} - when used in conjunction with berserk blood essence, players can boost stats to near-overload levels for almost no cost
** {{plink|Berserk blood essence}} - if using a Dominion marker (stage 4)
* {{Perk link|scavenging|4|txt=Scavenging 3+}} - gives large amounts of free components, increasing profits by roughly {{MmgCoins|{{#vardefineecho:scavValuePerKill|{{#expr:
(
  
  (({{GEP|Augmentor}}-{{GEP|Incandescent energy|225}})/15)*8+
  
  (({{GEP|Equipment siphon}}-{{GEP|Maple logs|20/0.59}})/5)*8+
  
  (({{GEP|Mechanised chinchompa|50}}-{{GEP|Red chinchompa|50}})/5)*4
)*
((0.044*0.99)/22)}}}}}} per hour (with Scavenging 4 on level 20 equipment, assuming augmentors, equipment siphons, and mechanised chinchompas are made)
*  Legendary pet - automatically collect most drops and save time looting
** Can also bank the Slayer Codex once the dungeon is entered to save an inventory space
* {{plink|Luck of the Dwarves}} or  Luck of the Dwarves (relic power) - for access to rare drop table and chance of Hazelmere's signet ring
** {{plink|Ring of vigour}} - if using the Luck of the Dwarves relic power, for some extrafree adrenaline and damage
* {{plink|Inquisitor staff}} - best-in-slot staff for spiritual warriors due to it's passive effect combined with the charge drain rate of a tier 80 weapon
** This staff (and only this staff) allows for use of air wave instead of air surge with no damage penalty due to how magic weapon damage is calculated, saving air runes
* {{ability link|Fury of the Small}} - allows for more frequent thresholds and ultimates for slightly higher kills per hour
* {{plink|Greater Chain|size=30}} - very nice ability for some extra damage. Should be used if already owned, but currently a little too expensive to be worthwhile for most people if buying only for warriors
* {{plink|Slayer Codex}} - 50 souls in the Slayer Codex grants access to a free Sunken Pyramid teleport
* {{plink|XP Capacitor 5000 (inactive)}} - XP Capacitors can each be charged in roughly 3 hours at spiritual warriors, increasing profits by {{MmgCoins|{{#expr:({{GEP|XP Capacitor 5000 (charged)}}*{{#var:chargeValuePerKill}})-({{GETotalqty|name1=Junk refiner|qty1=10/20|name2=Large crate (historic components)|qty2=100/1000|name3=Small crate (classic components)|qty3=5/100|name4=Unpowered orb|qty4=100/0.4228}}*(727.1*0.1*0.5)/100000)}}}} per hour
* {{plink|Ectoplasmator}} - free prayer experience
* {{plink|Herbicide}} - if used with the collector upgrade and the herb bag, players can gain an additional profit of {{MmgCoins|{{#expr:(((1/128)*{{GEP|Grimy irit}})+((1/256)*{{GEP|Grimy avantoe}})+((1/256)*{{GEP|Grimy cadantine}})+((1/256)*{{GEP|Grimy kwuarm}})+((3/128)*{{GEP|Grimy guam}})+((1/512)*{{GEP|Grimy dwarf weed}})+((1/512)*{{GEP|Grimy lantadyme}})+((2/128)*{{GEP|Grimy harralander}})+((2/128)*{{GEP|Grimy marrentill}})+((2/128)*{{GEP|Grimy tarromin}}))}}|c}} per hour
** {{plink|Herb bag}} - if using herbicide collector upgrade
* {{plink|Gem bag (upgraded)}} - spiritual warriors often drop uncut gems from the rare drop table, up to and including dragonstones
* {{plink|Dominion medallion}} and upgrades - 3 free daily teleports to the Dominion Tower, to quickly reclaim a lost Dominion Marker
*  As the Rooster Crows Tier 2 - gives a 10% drop chance increase to ghostly essence while fighting ghosts, including spiritual warriors, increasing profits by an extra {{MmgCoins|{{GEP|Ghostly essence|11.5*((1/256) * 0.10)}}}} per hour
* {{ability link|Undead Slayer (ability)|txt=Undead Slayer}} - if already owned, can be manually used when checking in every 5 minutes to speed kills up slightly; otherwise, not worth the investment if used only for spiritual warriors
* {{ability link|Golden Touch}} - if already owned, can be manually used every other minute to alchemise drops. Can save a lot of springs over time as well as generate some profit from unstackable drops.
}}
