# Sawmill

Bron: https://runescape.wiki/w/Sawmill (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37270121 · 2026-11-13

{{Other uses|the scenery used to process planks|other uses|Sawmill (disambiguation)}}
{{Infobox Scenery
|version1 = Fort Forinthry
|version2 = Murder on the Border
|version3 = Rimmington
|name = Sawmill
|image1 = 
|image2 = 
|image3 = 
|release1 = 13 February 2023
|release2 = 20 March 2023
|release3 = 13 July 2026
|update1 = New Foundations & DXP! - This Week In RuneScape
|update2 = Murder On The Border & Graphical Updates - This Week In RuneScape
|update3 = Player Owned Housing Rework Out Now!
|members1 = Yes
|members2 = Yes
|members3 = No
|quest1 = No
|quest2 = Murder on the Border
|quest3 = There's No Place Like Home...
|location1 = Fort Forinthry
|location2 = Fort Forinthry
|location3 = Rimmington
|examine1 = For processing logs into planks.
|examine2 = You doubt it saw anything.
|examine3 = For turning logs into planks.
|map1 = {{Object map|objectname=Sawmill|objectid:125240,x:3281,y:3550|group=125052}}
|map2 = {{Object map|objectname=Sawmill|objectid:125240,x:3281,y:3550|group=125052}}
|map3 = {{Object map|objectname=Sawmill|objectid:139148,x:2942,y:3219|group=139148}}
|actions1 = Process planks, Examine
|actions2 = Examine
|actions3 = Cut plank, Examine
|configname1 = player_fort_workshop_sawmill
|id1 = 125052
|configname2 = quest_fort_workshop_sawmill
|id2 = 125265
|configname3 = construction_housing_sawmill
|id3 = 139148
}}
The sawmills are a type of workbench that can be found inside of the Workshop in Fort Forinthry and in Rimmington. They allow the player to process logs into planks.

The sawmill in Fort Forinthry allow the player to process planks into refined planks. Also, the sawmill is connected to the woodworking bench on the left. This allows for further processing of refined planks into timber frames. These are materials used for the construction around Fort Forinthry.

Unlike most other methods, converting logs to planks via this sawmill is free, and awards a small amount of experience in Construction for doing so. However, instead of processing the entire backpack instantly, logs are processed one at a time.

Planks stored inside the plank box can be used to construct refined planks.

The usual variant in Fort Forinthry does not requires the quest New Foundations to interact. The variant seen in Murder on the Border can't be interacted with other than examining it. The variant in Rimmington requires the quest There's No Place Like Home... to use.

==Profit and experience rates==
{{See also|Calculator:Construction/Plank making}}
Planks are created at a rate of 2 ticks (1.2 seconds). Taking banking times into account, an output of roughly {{#vardefineecho: hourlyPlanks| 2800}} planks made per hour can be expected. Refined planks are created at a rate of 4 ticks (2.4 seconds). Taking banking times into account, an output of roughly {{#vardefineecho: hourlyRefinedFromPlanks| 1400}} refined planks made per hour can be expected when made from planks. 

If processing from 28 logs to refined planks it takes 84 ticks (50.4 seconds) creating 28 planks and turning them into 7 refined planks. With banking time this should be around 1920 planks made and turned into {{#vardefineecho: hourlyRefinedFromLogs| 480}} refined planks per hour. This would make magic logs being turned into refined planks around 69,600 base xp/hr.

{| class="wikitable sortable align-center-1 align-left-2 align-center-3 align-left-4"  style="text-align:right"
! rowspan="2" colspan="2" | Input
! rowspan="2" colspan="2" | Output
! rowspan="2" | Input cost
! rowspan="2" | Output value
! colspan="2" | Profit
! colspan="4" | {{sc|Construction}} Construction
|-
! Per plank
! Hourly
! Lvl
! XP
! GP/XP
! Hourly XP
|-
| {{plinkt|Logs}}
| {{plinkt|Plank}}
| {{Coins|{{GEP|Logs}}}}
| {{Coins|{{GEP|Plank}}}}
| {{Coins|{{GEP|Plank}} - {{GEP|Logs}}}}
| {{Coins|({{GEP|Plank}} - {{GEP|Logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 1
| 3
| {{Coins|({{GEP|Plank}} - {{GEP|Logs}}) / 3 round 2}}
| {{fe|3 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Plank}}
| {{plinkt|Refined planks}}
| {{Coins|{{GEP|Plank|4}}}}
| {{Coins|{{GEP|Refined planks}}}}
| {{Coins|{{GEP|Refined planks}} - {{GEP|Plank|4}}}}
| {{Coins|({{GEP|Refined planks}} - {{GEP|Plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 12
| {{Coins|({{GEP|Refined planks}} - {{GEP|Plank|4}}) / 12 round 2}}
| {{fe|12 * {{#var: hourlyRefinedFromPlanks}}}}
|-
| {{plinkt|Logs}}
| {{plinkt|Refined planks}}
| {{Coins|{{GEP|Logs|4}}}}
| {{Coins|{{GEP|Refined planks}}}}
| {{Coins|{{GEP|Refined planks}} - {{GEP|Logs|4}}}}
| {{Coins|({{GEP|Refined planks}} - {{GEP|Logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 15
| {{Coins|({{GEP|Refined planks}} - {{GEP|Logs|4}}) / 15 round 2}}
| {{fe|15 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Oak logs}}
| {{plinkt|Oak plank}}
| {{Coins|{{GEP|Oak logs}}}}
| {{Coins|{{GEP|Oak plank}}}}
| {{Coins|{{GEP|Oak plank}} - {{GEP|Oak logs}}}}
| {{Coins|({{GEP|Oak plank}} - {{GEP|Oak logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 10
| 4.5
| {{Coins|({{GEP|Oak plank}} - {{GEP|Oak logs}}) / 4.5 round 2}}
| {{fe|4.5 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Oak plank}}
| {{plinkt|Refined Oak planks}}
| {{Coins|{{GEP|Oak plank|4}}}}
| {{Coins|{{GEP|Refined Oak planks}}}}
| {{Coins|{{GEP|Refined Oak planks}} - {{GEP|Oak plank|4}}}}
| {{Coins|({{GEP|Refined Oak planks}} - {{GEP|Oak plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 18
| {{Coins|({{GEP|Refined Oak planks}} - {{GEP|Oak plank|4}}) / 18 round 2}}
| {{fe|18 * {{#var: hourlyRefinedFromPlanks}}}}
|-
| {{plinkt|Oak logs}}
| {{plinkt|Refined Oak planks}}
| {{Coins|{{GEP|Oak logs|4}}}}
| {{Coins|{{GEP|Refined Oak planks}}}}
| {{Coins|{{GEP|Refined Oak planks}} - {{GEP|Oak logs|4}}}}
| {{Coins|({{GEP|Refined Oak planks}} - {{GEP|Oak logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 22.5
| {{Coins|({{GEP|Refined Oak planks}} - {{GEP|Oak logs|4}}) / 22.5 round 2}}
| {{fe|22.5 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Willow logs}}
| {{plinkt|Willow plank}}
| {{Coins|{{GEP|Willow logs}}}}
| {{Coins|{{GEP|Willow plank}}}}
| {{Coins|{{GEP|Willow plank}} - {{GEP|Willow logs}}}}
| {{Coins|({{GEP|Willow plank}} - {{GEP|Willow logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 20
| 6.5
| {{Coins|({{GEP|Willow plank}} - {{GEP|Willow logs}}) / 6.5 round 2}}
| {{fe|6.5 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Willow plank}}
| {{plinkt|Refined Willow planks}}
| {{Coins|{{GEP|Willow plank|4}}}}
| {{Coins|{{GEP|Refined Willow planks}}}}
| {{Coins|{{GEP|Refined Willow planks}} - {{GEP|Willow plank|4}}}}
| {{Coins|({{GEP|Refined Willow planks}} - {{GEP|Willow plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 26
| {{Coins|({{GEP|Refined Willow planks}} - {{GEP|Willow plank|4}}) / 26 round 2}}
| {{fe|26 * {{#var: hourlyRefinedFromPlanks}}}}
|-
| {{plinkt|Willow logs}}
| {{plinkt|Refined Willow planks}}
| {{Coins|{{GEP|Willow logs|4}}}}
| {{Coins|{{GEP|Refined Willow planks}}}}
| {{Coins|{{GEP|Refined Willow planks}} - {{GEP|Willow logs|4}}}}
| {{Coins|({{GEP|Refined Willow planks}} - {{GEP|Willow logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 32.5
| {{Coins|({{GEP|Refined Willow planks}} - {{GEP|Willow logs|4}}) / 32.5 round 2}}
| {{fe|32.5 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Teak logs}}
| {{plinkt|Teak plank}}
| {{Coins|{{GEP|Teak logs}}}}
| {{Coins|{{GEP|Teak plank}}}}
| {{Coins|{{GEP|Teak plank}} - {{GEP|Teak logs}}}}
| {{Coins|({{GEP|Teak plank}} - {{GEP|Teak logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 30
| 9
| {{Coins|({{GEP|Teak plank}} - {{GEP|Teak logs}}) / 9 round 2}}
| {{#expr: 9 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Teak plank}}
| {{plinkt|Refined Teak planks}}
| {{Coins|{{GEP|Teak plank|4}}}}
| {{Coins|{{GEP|Refined Teak planks}}}}
| {{Coins|{{GEP|Refined Teak planks}} - {{GEP|Teak plank|4}}}}
| {{Coins|({{GEP|Refined Teak planks}} - {{GEP|Teak plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 36
| {{Coins|({{GEP|Refined Teak planks}} - {{GEP|Teak plank|$}}) / 36 round 2}}
| {{fe|36 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Teak logs}}
| {{plinkt|Refined Teak planks}}
| {{Coins|{{GEP|Teak logs|4}}}}
| {{Coins|{{GEP|Refined Teak planks}}}}
| {{Coins|{{GEP|Refined Teak planks}} - {{GEP|Teak logs|4}}}}
| {{Coins|({{GEP|Refined Teak planks}} - {{GEP|Teak logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 45
| {{Coins|({{GEP|Refined Teak planks}} - {{GEP|Teak logs|4}}) / 45 round 2}}
| {{#expr: 45 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Maple logs}}
| {{plinkt|Maple plank}}
| {{Coins|{{GEP|Maple logs}}}}
| {{Coins|{{GEP|Maple plank}}}}
| {{Coins|{{GEP|Maple plank}} - {{GEP|Maple logs}}}}
| {{Coins|({{GEP|Maple plank}} - {{GEP|Maple logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 40
| 12
| {{Coins|({{GEP|Maple plank}} - {{GEP|Maple logs}}) / 12 round 2}}
| {{#expr: 12 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Maple plank}}
| {{plinkt|Refined Maple planks}}
| {{Coins|{{GEP|Maple plank|4}}}}
| {{Coins|{{GEP|Refined Maple planks}}}}
| {{Coins|{{GEP|Refined Maple planks}} - {{GEP|Maple plank|4}}}}
| {{Coins|({{GEP|Refined Maple planks}} - {{GEP|Maple plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 48
| {{Coins|({{GEP|Refined Maple planks}} - {{GEP|Maple plank|4}}) / 48 round 2}}
| {{fe|48 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Maple logs}}
| {{plinkt|Refined Maple planks}}
| {{Coins|{{GEP|Maple logs|4}}}}
| {{Coins|{{GEP|Refined Maple planks}}}}
| {{Coins|{{GEP|Refined Maple planks}} - {{GEP|Maple logs|4}}}}
| {{Coins|({{GEP|Refined Maple planks}} - {{GEP|Maple logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 60
| {{Coins|({{GEP|Refined Maple planks}} - {{GEP|Maple logs|4}}) / 60 round 2}}
| {{fe|60 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Acadia logs}}
| {{plinkt|Acadia plank}}
| {{Coins|{{GEP|Acadia logs}}}}
| {{Coins|{{GEP|Acadia plank}}}}
| {{Coins|{{GEP|Acadia plank}} - {{GEP|Acadia logs}}}}
| {{Coins|({{GEP|Acadia plank}} - {{GEP|Acadia logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 50
| 15.5
| {{Coins|({{GEP|Acadia plank}} - {{GEP|Acadia logs}}) / 15.5 round 2}}
| {{fe|15.5 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Acadia plank}}
| {{plinkt|Refined Acadia planks}}
| {{Coins|{{GEP|Acadia plank|4}}}}
| {{Coins|{{GEP|Refined Acadia planks}}}}
| {{Coins|{{GEP|Refined Acadia planks}} - {{GEP|Acadia plank|4}}}}
| {{Coins|({{GEP|Refined Acadia planks}} - {{GEP|Acadia plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 62
| {{Coins|({{GEP|Refined Acadia planks}} - {{GEP|Acadia plank|4}}) / 62 round 2}}
| {{fe|62 * {{#var: hourlyRefinedFromPlanks}}}}
|-
| {{plinkt|Acadia logs}}
| {{plinkt|Refined Acadia planks}}
| {{Coins|{{GEP|Acadia logs|4}}}}
| {{Coins|{{GEP|Refined Acadia planks}}}}
| {{Coins|{{GEP|Refined Acadia planks}} - {{GEP|Acadia logs|4}}}}
| {{Coins|({{GEP|Refined Acadia planks}} - {{GEP|Acadia logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 77.5
| {{Coins|({{GEP|Refined Acadia planks}} - {{GEP|Acadia logs|4}}) / 77.5 round 2}}
| {{fe|77.5 * {{#var: hourlyRefinedFromPlanks}}}}
|-
| {{plinkt|Mahogany logs}}
| {{plinkt|Mahogany plank}}
| {{Coins|{{GEP|Mahogany logs}}}}
| {{Coins|{{GEP|Mahogany plank}}}}
| {{Coins|{{GEP|Mahogany plank}} - {{GEP|Mahogany logs}}}}
| {{Coins|({{GEP|Mahogany plank}} - {{GEP|Mahogany logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 60
| 19.5
| {{Coins|({{GEP|Mahogany plank}} - {{GEP|Mahogany logs}}) / 19.5 round 2}}
| {{fe|19.5 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Mahogany plank}}
| {{plinkt|Refined Mahogany planks}}
| {{Coins|{{GEP|Mahogany plank|4}}}}
| {{Coins|{{GEP|Refined Mahogany planks}}}}
| {{Coins|{{GEP|Refined Mahogany planks}} - {{GEP|Mahogany plank|4}}}}
| {{Coins|({{GEP|Refined Mahogany planks}} - {{GEP|Mahogany plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 78
| {{Coins|({{GEP|Refined Mahogany planks}} - {{GEP|Mahogany plank|4}}) / 78 round 2}}
| {{fe|78 * {{#var: hourlyRefinedFromPlanks}}}}
|-
| {{plinkt|Mahogany logs}}
| {{plinkt|Refined Mahogany planks}}
| {{Coins|{{GEP|Mahogany logs|4}}}}
| {{Coins|{{GEP|Refined Mahogany planks}}}}
| {{Coins|{{GEP|Refined Mahogany planks}} - {{GEP|Mahogany logs|4}}}}
| {{Coins|({{GEP|Refined Mahogany planks}} - {{GEP|Mahogany logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 97.5
| {{Coins|({{GEP|Refined Mahogany planks}} - {{GEP|Mahogany logs|4}}) / 97.5 round 2}}
| {{fe|97.5 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Yew logs}}
| {{plinkt|Yew plank}}
| {{Coins|{{GEP|Yew logs}}}}
| {{Coins|{{GEP|Yew plank}}}}
| {{Coins|{{GEP|Yew plank}} - {{GEP|Yew logs}}}}
| {{Coins|({{GEP|Yew plank}} - {{GEP|Yew logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 70
| 24
| {{Coins|({{GEP|Yew plank}} - {{GEP|Yew logs}}) / 24 round 2}}
| {{fe|24 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Yew plank}}
| {{plinkt|Refined Yew planks}}
| {{Coins|{{GEP|Yew plank|4}}}}
| {{Coins|{{GEP|Refined Yew planks}}}}
| {{Coins|{{GEP|Refined Yew planks}} - {{GEP|Yew plank|4}}}}
| {{Coins|({{GEP|Refined Yew planks}} - {{GEP|Yew plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 96
| {{Coins|({{GEP|Refined Yew planks}} - {{GEP|Yew plank|4}}) / 96 round 2}}
| {{fe|96 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Yew logs}}
| {{plinkt|Refined Yew planks}}
| {{Coins|{{GEP|Yew logs|4}}}}
| {{Coins|{{GEP|Refined Yew planks}}}}
| {{Coins|{{GEP|Refined Yew planks}} - {{GEP|Yew logs|4}}}}
| {{Coins|({{GEP|Refined Yew planks}} - {{GEP|Yew logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 120
| {{Coins|({{GEP|Refined Yew planks}} - {{GEP|Yew logs|4}}) / 120 round 2}}
| {{fe|120 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Magic logs}}
| {{plinkt|Magic plank}}
| {{Coins|{{GEP|Magic logs}}}}
| {{Coins|{{GEP|Magic plank}}}}
| {{Coins|{{GEP|Magic plank}} - {{GEP|Magic logs}}}}
| {{Coins|({{GEP|Magic plank}} - {{GEP|Magic logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 80
| 29
| {{Coins|({{GEP|Magic plank}} - {{GEP|Magic logs}}) / 29 round 2}}
| {{fe|29 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Magic plank}}
| {{plinkt|Refined Magic planks}}
| {{Coins|{{GEP|Magic plank|4}}}}
| {{Coins|{{GEP|Refined Magic planks}}}}
| {{Coins|{{GEP|Refined Magic planks}} - {{GEP|Magic plank|4}}}}
| {{Coins|({{GEP|Refined Magic planks}} - {{GEP|Magic plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 116
| {{Coins|({{GEP|Refined Magic planks}} - {{GEP|Magic plank|4}}) / 116 round 2}}
| {{fe|116 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Magic logs}}
| {{plinkt|Refined Magic planks}}
| {{Coins|{{GEP|Magic logs|4}}}}
| {{Coins|{{GEP|Refined Magic planks}}}}
| {{Coins|{{GEP|Refined Magic planks}} - {{GEP|Magic logs|4}}}}
| {{Coins|({{GEP|Refined Magic planks}} - {{GEP|Magic logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 145
| {{Coins|({{GEP|Refined Magic planks}} - {{GEP|Magic logs|4}}) / 145 round 2}}
| {{fe|145 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Elder logs}}
| {{plinkt|Elder plank}}
| {{Coins|{{GEP|Elder logs}}}}
| {{Coins|{{GEP|Elder plank}}}}
| {{Coins|{{GEP|Elder plank}} - {{GEP|Elder logs}}}}
| {{Coins|({{GEP|Elder plank}} - {{GEP|Elder logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 90
| 34.5
| {{Coins|({{GEP|Elder plank}} - {{GEP|Elder logs}}) / 34.5 round 2}}
| {{fe|34.5 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Elder plank}}
| {{plinkt|Refined Elder planks}}
| {{Coins|{{GEP|Elder plank|4}}}}
| {{Coins|{{GEP|Refined Elder planks}}}}
| {{Coins|{{GEP|Refined Elder planks}} - {{GEP|Elder plank|4}}}}
| {{Coins|({{GEP|Refined Elder planks}} - {{GEP|Elder plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 138
| {{Coins|({{GEP|Refined Elder planks}} - {{GEP|Elder plank|4}}) / 138 round 2}}
| {{fe|138 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Elder logs}}
| {{plinkt|Refined Elder planks}}
| {{Coins|{{GEP|Elder logs|4}}}}
| {{Coins|{{GEP|Refined Elder planks}}}}
| {{Coins|{{GEP|Refined Elder planks}} - {{GEP|Elder logs|4}}}}
| {{Coins|({{GEP|Refined Elder planks}} - {{GEP|Elder logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 172.5
| {{Coins|({{GEP|Refined Elder planks}} - {{GEP|Elder logs|4}}) / 172.5 round 2}}
| {{fe|172.5 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Eternal magic logs}}
| {{plinkt|Eternal plank}}
| {{Coins|{{GEP|Eternal magic logs}}}}
| {{Coins|{{GEP|Eternal plank}}}}
| {{Coins|{{GEP|Eternal plank}} - {{GEP|Eternal magic logs}}}}
| {{Coins|({{GEP|Eternal plank}} - {{GEP|Eternal magic logs}}) * {{#var: hourlyPlanks}}}}
| rowspan="3" | 95
| 40
| {{Coins|({{GEP|Eternal plank}} - {{GEP|Eternal magic logs}}) / 40 round 2}}
| {{fe|40 * {{#var: hourlyPlanks}}}}
|-
| {{plinkt|Eternal plank}}
| {{plinkt|Refined Eternal planks}}
| {{Coins|{{GEP|Eternal plank|4}}}}
| {{Coins|{{GEP|Refined Eternal planks}}}}
| {{Coins|{{GEP|Refined Eternal planks}} - {{GEP|Eternal plank|4}}}}
| {{Coins|({{GEP|Refined Eternal planks}} - {{GEP|Eternal plank|4}}) * {{#var: hourlyRefinedFromPlanks}}}}
| 160
| {{Coins|({{GEP|Refined Eternal planks}} - {{GEP|Eternal plank|4}}) / 160 round 2}}
| {{fe|160 * {{#var: hourlyRefinedFromLogs}}}}
|-
| {{plinkt|Eternal magic logs}}
| {{plinkt|Refined Eternal planks}}
| {{Coins|{{GEP|Eternal magic logs|4}}}}
| {{Coins|{{GEP|Refined Eternal planks}}}}
| {{Coins|{{GEP|Refined Eternal planks}} - {{GEP|Eternal magic logs|4}}}}
| {{Coins|({{GEP|Refined Eternal planks}} - {{GEP|Eternal magic logs|4}}) * {{#var: hourlyRefinedFromLogs}}}}
| 233
| {{Coins|({{GEP|Refined Eternal planks}} - {{GEP|Eternal magic logs|4}}) / 233 round 2}}
| {{fe|233 * {{#var: hourlyRefinedFromLogs}}}}
|}

==Products==
{{Uses facility list}}

==Transcript==
{{Hastranscript|scenery}}

==Update history==
{{UH|
* {{UL|type=update|update=Player Owned Housing Rework Out Now!|date=13 July 2026}}
** Added a variant to Rimmington.

* {{UL|type=update|update=New Foundations & DXP! - This Week In RuneScape|date=13 February 2023}}
** Added to game.
}}

{{Fort Forinthry}}
{{Murder on the Border}}
{{There's No Place Like Home...}}
