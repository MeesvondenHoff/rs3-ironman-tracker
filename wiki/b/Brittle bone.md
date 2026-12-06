# Brittle bone

Bron: https://runescape.wiki/w/Brittle_bone (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37273527 · 2026-11-13

{{Havenhythe content}}
{{Infobox Scenery
|name = Brittle bone
|image = 
|release = 23 March 2026
|update = Havenhythe Out Now
|members = Yes
|quest = No
|location = Hollow Hill
|leagueRegion = Havenhythe
|options = Examine
|examine = The bones of a poor creature.
|map = no
|configname = big_game_hunter_havenhythe_bone_crunch
|id = 136961
}}
Brittle bone is a scenery object found inside the Big Game Hunter encounter with the giant chinchompa and its higher-level variants. When the encounter starts, 5 of these bones will be littered randomly around the arena. Stepping on this bone will cause the player to send the message *crunch* in game chat, as well as send the message {{RSFont|Stepping on the bones makes a loud crunching sound, alerting the creature to your location.}} in game chat.

Once the bones have been stepped on, the giant chinchompa will immediately leave its normal route to investigate the bones that were stepped on. Once it reaches the bones, its aggression level will be set to 7/10 (10/14 with Sugilite moth (status) active) and the message {{RSFont|You've been sniffed out and the creature is now hunting you. Stay hidden.}} will be sent in game chat. Even if the current aggression level is above these thresholds, they will be reset to those values when the chinchompa investigates the bones. Once the chinchompa has investigated the bones, it will actively chase the player around the arena. While chasing the player, aggression will decay as normal. Once it reaches the player's location, at which point it stops and enters a searching mode.

While searching, the chinchompa is completely immobile. Unlike usual, where aggression decay is paused if the player is hiding within the chinchompa's detection radius, aggression will decay while the player is hidden even if they are within the detection radius. Additionally, while the player is hiding in tall grass during this mode, a tooltip will appear above the player's head counting down the current aggression level. The chinchompa will exit search mode with a *grunt* once the aggression level remains at 0 for two consecutive ticks, at which point it will return to the point on its route where it originally left to investigate the bones.

The implementation of the search behaviour causes two unusual quirks:

* If the player steps on bones and then hides very far away from the point where they did, the aggression may completely decay to 0 before the chinchompa reaches them. If this happens, once the chinchompa does reach them, it will immediately grunt and leave back to its normal route.
* If the chinchompa reaches the player with high aggression (whether or not the player is hiding), it will stop and wait there. The player can use this opportunity to use a Surge + Dive combo to immediately leave the chinchompa's detection radius, at which point it will sit at the original spot immobile until the aggression level has fully reset.

==Update history==
{{UH|
* {{UL|type=update|update=Havenhythe Out Now|date=23 March 2026}}
** Added to game.
}}

{{Havenhythe Big Game Hunter}}
