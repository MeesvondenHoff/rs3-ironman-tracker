# Calculators/Form calculators

Bron: https://runescape.wiki/w/Calculators/Form_calculators (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36170610 · 2023-08-19
Categorieën: Calculators

:For tests, see RuneScape:Calculators/Form calculators/Tests.

Form calculators use a script that enables dynamic loading of templates into parts of a page. A configurable form is used to input parameters into the template.

==Configuration==
The JS calculator's configuration section uses <code>name = value</code> pairs, each separated by a newline. The possible names are:
* <code>template</code> - The name of the template to use on form submittal. If no namespace is provided, then the template namespace will be searched by default. If the template is in the main namespace, you must prepend a colon to the article name. This follows the same convention that's used when transcluding templates into a page.
* <code>form</code> - The unique HTML ID of the element that will contain the form. Each configuration block should specify a different form ID.
* <code>result</code> - The unique HTML ID of the element that will contain the parsed template.
* <code>suggestns</code> - A comma-separated list of namespace IDs to use for autocomplete. This field applies for all article parameter types used in the form. By default, namespace 0 (main) is searched. See the table to the bottom for the valid namespace IDs.
* <code>param</code> - Defines a parameter to be sent to the template, in the format shown in the next section.

===Parameter format===
A <code>param</code> line should be in the following format:

:<code>param = <span style="color:green">Param name</span>|<span style="color:blue">Label name</span>|<span style="color:magenta">Default value</span>|<span style="color:red">Param type</span>|<span style="color:orange">Param range</span></code>

* <code style="color:green">Param name</code> - The name of the parameter as used by the template. Parameter names are case sensitive, and there can be no spaces.
* <code style="color:blue">Label name</code> - The label used for the parameter in the form. If blank, <code style="color:green">Param name</code> is used. <code style="color:blue">Label name</code> supports using HTML to format the labels - including simple formats like {{tag|em|o}}, {{tag|span|o}} and even {{tag|img|s}}.
** However, normal wikiscript can only be used if the config is contained within a div tag instead of a pre tag
* <code style="color:magenta">Default value</code> - The default value used to prefill the form initially.
* <code style="color:red">Param type</code> - The type of the parameter, used for form validation and to control the appearance of the form field. Valid values for <code style="color:red">Param type</code> are:
** <code>string</code> (default) - The input box can contain any value.
** <code>article</code> - The input box should contain an article name. Currently, this means that autocomplete will be enabled for the text box. To set the namespaces searched by autocomplete, use the <code>suggestns</code> field (see above).
** <code>number</code> - The input box must contain a number. A valid range can be specified in <code style="color:orange">Param range</code> in the format min-max. If either min or max is omitted or a range is not given, then infinity is assumed.
** <code>int</code> - The input box must contain an integer. A valid range can be specified (see above).
** <code>select</code> - The input is selected from a comma-separated list of values given in <code style="color:orange">Param range</code>.
** <code>check</code> - A checkbox, with values sent to the template defined by the <code style="color:orange">Param range</code>.
*** The <code style="color:orange">Param range</code> has format <code>value if true,value if false</code>, which defines what the form will pass to the template when ticked or not ticked. The default for this is <code>true,false</code>.
*** The checkbox will be checked by default if the <code style="color:magenta">Default value</code> is set to <code>true</code> or the same as the <code>value if true</code> given in the <code style="color:orange">Param range</code>.
** <code>hs</code> - A special field which attempts to lookup a player's hiscores for values to be passed into other parameters.
*** Currently, <code style="color:magenta">Default value</code> is ignored. The form will automatically try to prefill the form with the last name entered in a <code>hs<</code> type box.
*** <code style="color:orange">Param range</code> has a format of <code>otherparam,skill,value</code> where <code>otherparam</code> is the <code style="color:green">Param name</code> of any other parameter in the form, <code>skill</code> is the integer of the skill to lookup (as defined by the table to the bottom), and <code>value</code> is 0 for rank, 1 for level and 2 for experience (0 for rank and 1 for score in minigames). Multiple parameters can be changed by using <code>;</code> - i.e. <code>otherparam,skill,value;thirdparam,skill2,value2</code>.
** <code>fixed</code> - The value specified by <code style="color:magenta">Default value</code> will be shown but cannot be changed in the form.
** <code>hidden</code> - The value specified by <code style="color:magenta">Default value</code> will be hidden in the form and cannot be changed. No row is generated for the form at all.
** <code>semihidden</code> - A combination of fixed and hidden: The value specified by <code style="color:magenta">Default value</code> will be hidden in the form and cannot be changed, but unlike <code>hidden</code>, a row is added to the form, which is hidden with CSS. This is primarily for inter-script usage (i.e. some other script sets the semihidden value to something so that it is passed to the template when submitted).
* <code style="color:orange">Param range</code> - The allowed range of the parameter. The format of this field depends on the <code style="color:red">Param type</code> chosen.

The configuration section should be contained within a &lt;div&gt; or &lt;pre&gt; tag with the class <code>jcConfig</code>, e.g.:
<pre>
&lt;pre class="jcConfig"&gt;
  ... configuration ...
&lt;/pre&gt;
</pre>

==IDs==
===Namespaces===
{| class="wikitable" style="margin-left: 2em"
|+Namespace IDs
! Namespace !! Article ID !! Talk ID
|-
| Media || -2 || N/A
|-
| Special || -1 || N/A
|-
| (main) || 0 || 1
|-
| User || 2 || 3
|-
| RuneScape || 4 || 5
|-
| File || 6 || 7
|-
| MediaWiki || 8 || 9
|-
| Template || 10 || 11
|-
| Help || 12 || 13
|-
| Category || 14 || 15
|-
| Update || 100 || 101
|-
| Forum || 110 || 111
|-
| Exchange || 112 || 113
|-
| Charm || 114 || 115
|-
| Calculator || 116 || 117
|-
| Map || 118 || 119
|-
| Module || 828 || 829
|}

===Hiscores===
{{:Help:RSHiscores/RS3Ids}}

==License==
This script is released under the GNU General Public License (http://www.gnu.org/copyleft/gpl.html). The source code is available at MediaWiki:Gadget-calc-core.js.

<noinclude></noinclude>
