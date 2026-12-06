# Salt-water spring

Bron: https://runescape.wiki/w/Salt-water_spring (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37056221 · 2026-05-29

{{Infobox Scenery
|version1 = 1
|version2 = 2
|version3 = 3
|version4 = 4
|version5 = 5
|version6 = 6
|name = Salt-water spring
|image1 = 
|image2 = 
|image3 = 
|image4 = 
|image5 = 
|image6 = 
|release = 29 January 2008
|update = As a First Resort...
|members = Yes
|quest = No
|location = Oo'glog
|options = Examine
|examine = Bubbling water and salt of the earth.
|map1 = {{Object map|objectname=Salt-water spring|objectid:29030,x:2556,y:2865|objectid:29030,x:2557,y:2863|group=1}}
|map2 = {{Object map|objectname=Salt-water spring|objectid:29033,x:2555,y:2860|objectid:29033,x:2557,y:2867|objectid:29033,x:2559,y:2867|objectid:29033,x:2560,y:2861|objectid:29035,x:2554,y:2861|objectid:29035,x:2556,y:2867|objectid:29035,x:2558,y:2867|objectid:29035,x:2559,y:2860|group=2}}
|map3 = {{Object map|objectname=Salt-water spring|objectid:29034,x:2554,y:2865|objectid:29036,x:2560,y:2866|group=3}}
|map4 = {{Object map|objectname=Salt-water spring|objectid:29037,x:2554,y:2860|objectid:29037,x:2554,y:2866|objectid:29037,x:2555,y:2867|objectid:29037,x:2560,y:2860|objectid:29037,x:2560,y:2867|group=4}}
|map5 = {{Object map|objectname=Salt-water spring|objectid:29038,x:2555,y:2866|group=5}}
|map6 = {{Object map|objectname=Salt-water spring|objectid:29041,x:2555,y:2861|group=6}}
|id1 = 29030
|id2 = 29033, 29035
|id3 = 29034, 29036
|id4 = 29037
|id5 = 29038
|id6 = 29041
}}

Salt-water spring is a scenery located in the Ogre city of Oo'glog. It is a spa as a reward from the quest As a First Resort. To enter or leave a pool, climb-over the rocks on the edge. Players can also use an ogre flask to bottle a pool's effect for later use by choosing "Fill flask" or "Fill-X flasks" options on the rocks on the edge.

==Effects==
Salt-water spring grants unlimited run energy by restoring run energy to 100% every 3 seconds for a limited duration.

This lasts a random duration between 9 to 24 minutes in increments of 3 minutes (9, 12, 15, 18, 21, 24). This is re-rolled by simply entering the spring again.

Effects of the spring remain active after death. It also allows players to run on the Ice Path, where they normally cannot.

This is useful for lengthy running activities such as Treasure Trails, Farming routes, Runecrafting, All Fired Up, Blast Furnace, Penguin Hide and Seek or Shooting Star hunting, and several quests. It's very helpful for the Familiarisation D&D by making it nearly impossible to be caught by opposing familiars.

The Endurance relic power has an identical effect, except with an infinite duration while harnessed.

===Duration===
{{DropLogProject|success=yes|jagex=yes}}
The duration of the effect is determined by this formula:

<math>dur_{minutes} = 9 + 3 \times \text{random}(1,5) \times \text{statrandom}(agility,0,255)</math>

where:
* <math>\text{random(1,5)}</math> is a random integer from 1 to 5 (inclusive)
* <math>\text{statrandom}(agility,0,255)</math> is a stat_random success chance roll, scaled with your Agility level, returning 1 if successful and 0 if not

This means that the minimum duration is 9 minutes, and 3, 6, 9, 12, or 15 minutes may be added depending on your Agility level.

If the tier 3 spa on Anachronia has been built, the duration is increased by 1.5x, resulting in durations of 13.5, 18, 22.5, 27, 31.5, or 36 minutes. The Anachronia pool provides the same duration as the Oo'glog pool.

The ogre flask (salt water) provides the same base duration, but does not benefit from the tier 3 Anachronia spa - however, it can be extended by lantadyme incense sticks for +30 seconds per potency.

====Agility success chance====
{{Skilling success chart|xlabel=Agility level|ylabel=Chance of additional boost
|label1=Chance of extra duration|low1=0|high1=255|req1=1|image1=Agility-icon.png
}}

==Transcript==
{{Hastranscript|scenery}}

==Update history==
{{UH|
* {{UL|type=patch|update=Player Interface Sharing - This Week In RuneScape|date=3 February 2025}}
** Players can no longer enter an Oo'glog pool while beginning a duel with another player.

* {{UL|type=patch|update=This Week In RuneScape - 20/07/20|date=20 July 2020}}
** You will no longer be able to drink stamina potions while the saltwater effect is active.

* {{UL|type=patch|update=Patch Notes (20 August 2018)|date=20 August 2018}}
** Players can once again enter the Oo'glog pools with a familiar summoned. Now you can go about and have a nice spa day, while bringing along a pet.

* {{UL|type=patch|update=Patch Notes (23 October 2017)|date=23 October 2017}}
** Players can no longer get stuck inside of the Oo'glog pools.

* {{UL|type=nxt|update=Patch Notes (23 May 2016)|date=23 May 2016}}
** The Oo'glog pools when using the NXT client have been fixed.

* {{UL|type=hotfix|update=Patch Notes (26 November 2013)|date=26 November 2013}} 
** Players can once again interact with the game world correctly when using Ooglog pools, God Statues, and the Dungeoneering floor complete interface.

* {{UL|type=patch|update=Patch Notes (13 August 2013)|date=13 August 2013}}
** Graphical fixes have been made to the Oo'glog pools.

* {{UL|type=patch|update=Patch Notes (9 October 2012)|date=9 October 2012}}
** Taking a dip in an Ooglog pool no longer causes the right-click Cast option to disappear for familiars.

* {{UL|type=patch|update= Patch Notes (20 December 2010)|date=20 December 2010}}
** Textures on the border of the Oo'glog salt-water spring have been updated.

* {{UL|type=patch|update=Patch Notes (6 October 2010)|date=6 October 2010}}
** Corrected the looks of the Ectofuntus's and Oo'glog's pools.

* {{UL|type=patch|update=Patch Notes (13 May 2010)|date=13 May 2010}}
** The pools at Oo'glog no longer reduce any stat boosts you already had, such as Prayer.

* {{UL|type=patch|update=Patch Notes (1 February 2010)|date=1 February 2010}}
** Rewrote some of the Oo'glog spa pool code to better handle some situations.

* {{UL|type=patch|update=Patch Notes (9 November 2009)|date=9 November 2009}}
** Fixed god capes rendering oddly when in the Oo'glog spa pools.
** Steam from the pools in Oo'glog shouldn't make players slightly transparent any more.

* {{UL|type=patch|update=Patch Notes (7 October 2009)|date=7 October 2009}}
** Prevented standing on the pools in Oo'glog.

* {{UL|type=patch|update=Patch Notes (9 June 2009)|date=9 June 2009}}
** Prevent players leaving the spa pools and ending up in blocked locations in Oo'glog.

* {{UL|type=update|update=As a First Resort...|date=29 January 2008}}
** Added to game.
}}

{{As a First Resort}}
{{Oo'glog}}
