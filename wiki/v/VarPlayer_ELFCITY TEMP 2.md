# VarPlayer/ELFCITY TEMP 2

Bron: https://runescape.wiki/w/VarPlayer/ELFCITY_TEMP_2 (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37307402 · 2026-11-29

{{Infobox Var
|type = Varplayer
|index = 4783
|name = ELFCITY_TEMP_2
|content = Voice of Seren
|class = Bitmap
}}
Stores the current Voice of Seren in Prifddinas. 
The slot 1 clan ID is mask 0x7f, shift 0.
The slot 2 clan ID is mask 0x1F80, shift 7.

The clans in order are:
<syntaxhighlight lang="lua" line>
local clanNames = {
  [1] = "Iorwerth",
  [2] = "Trahaearn",
  [3] = "Crwys",
  [4] = "Cadarn",
  [5] = "Amlodd",
  [6] = "Meilyr",
  [7] = "Hefin",
  [8] = "Ithell",
}

-- The bitmasks used by ELFCITY_TEMP_2
local masks = { { slot = 1, mask = 0x7f, shift = 0 }, { slot = 2, mask = 0x1f80, shift = 7 } }
local activeClans = {}

for _, entry in ipairs(masks) do
  local clanId = (value & entry.mask) >> entry.shift
  activeClans[entry.slot] = clanNames[clanId]
end

local firstClan = activeClans[1]
local secondClan = activeClans[2]
</syntaxhighlight>

{{Similar Vars}}
