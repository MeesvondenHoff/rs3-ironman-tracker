# Money making guide/Performing manifest ectoplasm rituals

Bron: https://runescape.wiki/w/Money_making_guide/Performing_manifest_ectoplasm_rituals (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37076606 · 2026-06-21

{{Mmgtable
|Define variables = {{#vardefine:ritual_time_seconds|{{#expr:99.6}}}}
{{#vardefine:bucket_gather_time_seconds|{{#expr:20 * 1.2}}}}
{{#vardefine:total_num_rituals|{{#expr:3600 / ({{#var:ritual_time_seconds}} + {{#var:bucket_gather_time_seconds}}) round 0}}}}
{{#vardefine:total_num_buckets|{{#expr:{{#var:total_num_rituals}}*20}}}}
{{#vardefine:daily_num_buckets|{{#expr:(28 + 30) * 20}}}}
{{#vardefine:max_ecto|{{#expr:213}}}}
{{#vardefine:total_ritual_time_minutes|{{#var:ritual_time_seconds}}*{{#var:total_num_rituals}} / 60}}
{{#vardefine:total_time|{{#expr:{{#var:bucket_gathering_time_minutes}} + {{#var:total_ritual_time_minutes}} round 0}}}}
|Activity = Performing manifest ectoplasm rituals
|Image = 
|Skill = * {{mmgreq|Necromancy|95}}
|Item = * {{mmgreq|Alteration necklace}}
* {{mmgreq|Necromancy cape|required=recommended}}
* {{mmgreq|Ring of Kayazu|required=recommended}}
|Quest = * {{mmgreq|Necromancy!}}
|Other = * {{mmgreq|Elite Morytania achievements|pic=Morytania task set icon}}
|Experience1 = Necromancy
|Experience1num = 6600*{{#var:total_num_rituals}}
|Input1 = Basic ghostly ink
|Input1num = (2*(2/12))*{{#var:total_num_rituals}}
|Input1value = 3
|Input2 = Regular ghostly ink
|Input2num = (2*(3/12)+4*(3/18))*{{#var:total_num_rituals}}
|Input3 = Greater ghostly ink
|Input3num = (4*(2/18)+2*(1/18)+3*(2/9))*{{#var:total_num_rituals}}
|Input4 = Powerful ghostly ink
|Input4num = (2*(2/18)+3*(2/9))*{{#var:total_num_rituals}}
|Input5 = Ectoplasm
|Input5num = (3*(2/9))*{{#var:total_num_rituals}}
|Input6 = Basic ritual candle
|Input6num = 10/6*{{#var:total_num_rituals}}
|Input6value = 3
|Input7 = Bucket of slime
|Input7num = {{#var:total_num_buckets}}
|Input7value = 0
|Input8 = Magic notepaper
|Input8num = {{#var:total_num_buckets}}
|Output1 = Ectoplasm
|Output1num = {{#expr:{{#var:total_num_rituals}}*{{#var:max_ecto}}}}
|Location = City of Um ritual site
|Category = Processing
|Members = Yes
|Intensity = Low
|Details = At level 95 Necromancy, players can perform Manifest ectoplasm rituals to create ectoplasm, an important ingredient used in Necromancy combat. The limiting factor of this money making method is gathering buckets of slime, which are untradable. The fastest way to gather buckets of slime is to bring a stack of Magic notepaper to the pool below the Ectofuntus, where you can gather {{#var:total_num_buckets}} buckets in the first {{#expr:{{#var:total_num_buckets}} / 1.2 / 60 round 0}} minutes of your hour. It's recommended to gather much more than {{#var:total_num_buckets}} buckets per trip to save time banking. It is currently not possible to use the notepaper on the buckets, but you can use the bucket on the notepaper to convert the buckets into bank notes.

A cheaper way to gather buckets of slime (without Magic notepaper) is to use Morytania legs 2, Morytania legs 3, or Morytania legs 4 which grant 5, 10, or unlimited free daily teleports to the Ectofuntus slime pool, respectively. If using a Pack yak and Morytania legs 4, it is possible to gather {{#var:daily_num_buckets}} buckets of slime in about {{#expr:({{#var:daily_num_buckets}} / (28 + 30) * 98) / 60 round 0}} minutes. This method saves {{Coins|{{#var:daily_num_buckets}}*{{GEP|Magic notepaper}}}} for about 2 hours worth of rituals, but can only be performed once per day.

The maximum number of ectoplasms per ritual is {{#var:max_ecto}}, which requires the following:
* Place 3 {{Plink|Multiply III}} glyphs on the ritual site ({{Skill clickpic|Necromancy|103}} required but can be boosted)
* Wear an Alteration necklace
* Wear a Necromancy cape attuned to {{Plink|Multiply III}} ({{Skill clickpic|Necromancy|103}} required)

The buckets of slime can be converted in {{#var:total_num_rituals}} rituals using the remainder of the hour, yielding {{formatnum:{{#expr:{{#var:total_num_rituals}}*{{#var:max_ecto}}}}}} ectoplasm per hour.
}}
