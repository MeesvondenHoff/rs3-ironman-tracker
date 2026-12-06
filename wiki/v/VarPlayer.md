# VarPlayer

Bron: https://runescape.wiki/w/VarPlayer (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37301134 · 2026-11-29

{{RSW Vars Project}}
VarPlayers, known as varps, are a type of game variable which contains information about the current player's state. These variables are set by the server and their values are transmitted to the client when they are required, typically when first connecting to a world (though some may only be transmitted later). Changing the value of a varp can affect many things, such as the user interface, how certain clientscripts work, and what players can do and have access to in the game.

While the server is the authoritative source for VarPlayer values, if a variable's value is expected to change, the client may pre-emptively update a value for the local session before it has received an update from the server (in UI/UX design, this is typically called optimistic rendering).

VarPlayers store data as signed 32-bit integer values. For much older content, it is normal for a single VarPlayer to represent a single piece of game state, but the vast majority of VarPlayer variables instead act as base variables for many VarBits which each share a "section" of one varp.

The game cache provides information about varps, and numerous enums and structs in the cache reference them. Varps can be accessed in the RuneScape Client API by querying the var.VarPlayer object.

==List of VarPlayers==
As of November 2026, there are over 13,700 VarPlayers in RuneScape. An incomplete list of documented varps can be seen at Bucket:Varplayer.

{{Mechanics}}
