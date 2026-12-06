# VarBit

Bron: https://runescape.wiki/w/VarBit (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37301129 · 2026-11-29

{{RSW Vars Project}}
VarBits, known as varbs, are bit fields stored within a "base var" of an existing var type (internally referred to as the domain), most commonly VarPlayers. They are defined by their least significant bit (LSB) and most significant bit (MSB), which determine the range inside the base var that the varb uses. A varb's value is always an unsigned integer.

Most modern content in RuneScape uses varbs to store state efficiently, as multiple varbs can share the bits of a base var (a technique known as bit packing). For example, one varb could store 8 bits of data, another 10 bits, and a third 14 bits, all in one VarPlayer. The client reads a varb's value by reading the base var, right-shifting its value by the LSB, and applying a bitmask to discard any bits above the MSB.

There can be unused bits before, between, and after varbs in a base var. Changing a varb's value changes the value of its base var, and changing the base var's value can change the value of the varbs that use it, so related pieces of state often share the same base var.

The game cache provides information about varbs, and numerous enums and structs in the cache reference them. Varbs can be accessed in the RuneScape Client API by querying the relevant base var type object, such as var.VarPlayer. Varbs in that object have negative integer IDs that are offset by one and the <code>isVarBit</code> property is true.

==List of VarBits==
As of November 2026, there are over 62,000 VarBits in RuneScape. An incomplete list of documented varbs can be seen at Bucket:Varbit.

==Trivia==
* In Old School RuneScape, the base variable of a VarBit is always a VarPlayer.

{{Mechanics}}
