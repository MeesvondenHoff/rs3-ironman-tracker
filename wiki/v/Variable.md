# Variable

Bron: https://runescape.wiki/w/Variable (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37301132 · 2026-11-29

{{Otheruses|the technical term|the Invention component|Variable components}}
{{RSW Vars Project}}
Variables, sometimes known as vars, are used to store data in RuneScape. They are referenced in the game cache, in RuneScript, and within the server's code to influence the state of the game. There are several different variable types, such as VarPlayer for storing player data, and VarObj for storing data relevant to a specific item. The default data type for a variable is a signed 32-bit integer. Each variable has an internal config name, and the names must be unique across all configs (including other variable types).

Only VarPlayer and VarClient variables can be accessed in the RuneScape Client API.

==VarBits==
{{Main|VarBit}}
VarBits, known as varbs, are bit fields stored within a "base var" of an existing var type (internally referred to as the domain). They are defined by their least significant bit (LSB) and most significant bit (MSB), which determine the range inside the base var that the varb uses. A varb's value is always an unsigned integer. Most modern content in RuneScape uses varbs, with most base vars being a VarPlayer.

==Server-controlled variables==
Most variables are controlled and set by the server and their values are transmitted to the client when they are required.

* VarPlayers, or varps, store information about the current player's state. Changing the value of a varp can affect many things, such as what players can do and have access to, how the user interface looks, and how certain clientscripts work.
* VarPlayerGroup stores data related to the group that the player is in, such as the group's type and whether LootShare is enabled.
* VarClan and VarClanSettings stores data about the player's clan, such as the state of the Clan Citadel.
* VarNPCs, or varns, are variables set directly on various NPCs.
* VarObj variables are set directly on various items (objects). They are used for tracking and altering an item's state, such as storing the current clue step of a clue scroll, the item being smithed, or the perks of an augmented item.

==Client-controlled variables==
VarClients, or varcs, are only set and visible to the client. They are typically used for tracking the state of the user interface and caching some data in-memory.

{{Mechanics}}
