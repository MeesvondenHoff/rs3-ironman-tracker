# Hidey-holes/Item/doc

Bron: https://runescape.wiki/w/Hidey-holes/Item/doc (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36044292 · 2023-04-18

{{Documentation}}
{{TemplateData|<templatedata>
{
	"params": {
		"1": {
			"label": "Item",
			"required": true,
			"type": "wiki-page-name"
		},
		"2": {
			"label": "Quantity",
			"default": "1",
			"type": "number"
		},
		"var": {
			"label": "Variable Name",
			"default": "total",
			"type": "string"
		}
	}
}
</templatedata>}}

== Example ==
<pre>
{| class="wikitable lighttable"
|-
! scope="col" | Item
! scope="col" | Number
! scope="col" | Cost each
! scope="col" | Cost for all
|-
{{var|total|0}}
{{:Hidey-holes/Item|Air tiara}}
{{:Hidey-holes/Item|Bronze platelegs|2}}
{{:Hidey-holes/Item|Emerald ring|3}}
{{:Hidey-holes/Item|Ring of devotion}}
|- class="nohighlight"
! scope="row" colspan="2" | Total
| colspan="2" | {{Coins|{{#var:total}}}}
|}
</pre>
{| class="wikitable lighttable"
|-
! scope="col" | Item
! scope="col" | Number
! scope="col" | Cost each
! scope="col" | Cost for all
|-
{{var|total|0}}
{{:Hidey-holes/Item|Air tiara}}
{{:Hidey-holes/Item|Bronze platelegs|2}}
{{:Hidey-holes/Item|Emerald ring|3}}
{{:Hidey-holes/Item|Ring of devotion}}
|- class="nohighlight"
! scope="row" colspan="2" | Total:
| colspan="2" | {{Coins|{{#var:total}}}}
|}
