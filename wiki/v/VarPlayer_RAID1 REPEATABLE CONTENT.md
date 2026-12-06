# VarPlayer/RAID1 REPEATABLE CONTENT

Bron: https://runescape.wiki/w/VarPlayer/RAID1_REPEATABLE_CONTENT (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37307509 · 2026-11-29

{{Infobox Var
|type = Varplayer
|index = 5788
|name = RAID1_REPEATABLE_CONTENT
|content = Trinks
|class = Bitmap
}}
Stores the player's daily tasks from Trinks: whether they have met him, the current task, its progress, and how many tasks were completed today.

{| class="wikitable"
! Bits !! Varbit !! Meaning
|-
| 0 ||RAID1_GOEBIE_GIVER_MET_STATE || Has met Trinks
|-
| 1-5 ||RAID1_GOEBIE_CURRENT_QUEST || Current task
|-
| 6-8 ||RAID1_GOEBIE_CURRENT_QUEST_PROGRESS || Current task's progress
|-
| 9-14 ||RAID1_GOEBIE_NPC_SUBTASK || Tracks number of npcs killed for the task
|-
| 15-20 ||RAID1_GOEBIE_LOC_SUBTASK || Scenery part of the task (use unknown)
|-
| 21-26 || RAID1_GOEBIE_OBJ_SUBTASK || Item part of the task (use unknown)
|-
| 27-29 || RAID1_GOEBIE_QUESTS_COMPLETE_TODAY || Tasks completed today 
|}

{{Similar Vars}}
