# 21. Settings and detail pages

Two screens that almost every app has, and that fill up by themselves: the settings, and the page about one thing (a film, a product, a recipe, a contact). Each new feature adds a line to one of them, and nobody ever takes one away.

## The short version

- Settings: show what's set now, not what the row is about. If the name is enough, stop there.
- Put rows into a few groups on a shared background. No description, arrow and line for each of them.
- A detail page says each thing once. One picture, one score, one main button.
- The rest goes further down, or behind one tap with a clear name. Not behind tabs.
- Read a service's rules before you show its scores or its logo. Some forbid the logo, others demand it.

## Settings: what belongs there

- **Should.** Good defaults first. Every setting is a decision you hand over to people [hig-settings].
- **Should.** Put an option where it's used, such as sorting above the list, and only the rest under Settings [hig-settings], [android-settings].
- **Should.** Don't rebuild what the phone already has, such as text size or accessibility. People then wonder which of the two counts [hig-settings], [android-settings].
- **Should.** Keep Settings reachable without being signed in [android-settings].
- Version, licenses and help aren't settings. Android's guide wants them off the overview, on a screen of their own [android-settings]. **Should.** Put them together under "About", as the last row, with the readable version number in it.
- Accounts are where the platforms differ. Android advises against managing them in the settings, and still allows a shared place if it makes sense [android-settings]. Apple names account options as an example of what fits [hig-settings]. Choose one place, and don't build two.

## Settings: the overview

People come here rarely, look for one row, and want to leave again. So the page is for finding, not for reading.

| Part of a row | Rule |
|---|---|
| Name | One to three words, the most important first. Not "General", not "Manage..." [android-settings] |
| Second line, or the text on the right | What's set now: "Dark", "On", "2 accounts". Not a description. Leave it out if the name is enough [android-settings] |
| Icon | Optional [android-settings-system]. Good for finding a row again, always next to the name [nng-icons] |
| Arrow | Our judgment: leave it out on Android when every row opens a screen. On iPhone it's the normal sign for that [hig-lists] |

- **Should.** Let people see at a glance what's set, without opening anything [android-settings-system].
- **Should.** Put related rows into a group with a shared background, and a heading if the group needs one. Separate groups, not single rows [android-settings]. A shared background is a stronger sign than space alone, but boxes around everything become clutter of their own [nng-common-region].
- **Should.** Put what people change most at the top. More than 10 to 15 rows are too many for one screen [android-settings-system], so split them into groups on their own screens from about 15 [android-settings].
- **Should.** Name the screen exactly like the row that opened it [android-settings].
- **Should.** Stop at two levels. With more, people get lost [nng-progressive-disclosure].
- **Consider.** A search, if there are many settings on several levels [android-settings].
- **Consider.** One setting in two places, if people look for it in both. Then both rows open the same screen [android-settings-system].

Why the names matter so much: in a study of 100,000 Android apps, over a third of the privacy settings it found counted as hidden. The main reasons were a poor choice of groups and confusing descriptions [study-hidden-settings-2019]. We read the summary, not the whole paper.

## Settings: a single screen

- **Should.** Changes take effect at once, without "Save".
- **Should.** A switch for on and off, a list of choices for one of several [android-settings]. Which part for which job: [chapter 6](06-components.md#which-part-for-which-job).
- **Should.** Switch a whole feature with one switch at the top. What depends on it sits below, and says why it's gray [android-settings].
- **Should.** Say things in a neutral way: "Block", not "Don't allow" [android-settings].
- **Should.** Put a long explanation on the setting's own screen, never into the overview [android-settings].

## Detail pages: what to show first

Everything extra competes with what matters, and makes it harder to see [nng-minimalism]. First impressions count too: in a study with pictures of 119 websites, people liked those that were simple and looked familiar best, and the difference showed after a fraction of a second [study-tuch-2012]. Those were websites, not apps, and it was about liking them, not about using them.

Before you draw, answer three questions for the first screen, in this order:

1. **What is it?** Name, one picture, one line of facts.
2. **Is it for me?** One score or one sentence.
3. **What do I do now?** One main button, and where I am with it.

Then go through the draft and strike out:

- **Should.** Everything that's said twice. Typical ones: the status in a line, on a button and again in a heading, or the name next to a cover that already carries it.
- **Should.** The second and third picture of the same thing.
- **Should.** The second and third score. Show one, and open the others with a tap. Keep the number of votes with them: many shoppers distrust an average without it [baymard-ratings].
- **Should.** Buttons that hardly anybody needs. One is highlighted ([chapter 6](06-components.md#buttons)), about three more are visible, and the rest is in the menu.
- **Should.** Filled shapes behind everything. If each button has one, none stands out.

What belongs together goes together: the next episode, the progress and the button that counts it are one thing, not three.

- **Must.** Check that the main button makes sense in every state: not started, in the middle, finished, and *not available yet*. "Mark as watched" for something that comes out next week is a mistake, and people notice.

## Detail pages: the rest

Don't throw content away because the page feels full. In shop tests, a single detail often decided, and some people who missed it gave up on the product [baymard-subpages]. Arrange it instead.

| Way | What the tests showed | Use it for |
|---|---|---|
| One long page with clear headings | Works well while the page is short [baymard-tabs]. People jump from heading to heading [nng-headings] | Pages with pictures, things people browse |
| Closed sections, one below the other | Looks less overwhelming, and shows at once what there is [baymard-subpages], [nng-accordions]. The better choice for long pages on phones [baymard-tabs] | Pages with a lot of facts |
| Tabs beside each other | People overlooked whole parts of the content, mostly seen on desktop pages [baymard-tabs] | Not for the main sections |
| Pages behind the page | Some people never found them, others got lost on the way back [baymard-subpages] | Long lists only, such as all episodes or all reviews |

The tests were made with shops. We take them as a strong hint for other pages about one thing.

- **Should.** If you close sections, close all the main ones and make them work the same way. A mix confuses [baymard-subpages].
- **Should.** Let a closed section answer the most common question already: "Episodes, 4 of 28".
- **Should.** Leave out a section that has nothing to say, instead of showing it empty.
- **Consider.** Let Back close a section that was just opened, before it leaves the page [nng-accordions].
- Closed sections aren't fewer things. Count what's visible on the first screen before and after.

## Scores and logos of other services

- **Must.** Read the rules of each service before you show its data or its logo. They contradict each other: IMDb forbids its logo in links without written permission, and its trademarks with products of others [imdb-conditions]. Simkl demands its name, its mark and a link to the title wherever its data appears [simkl-rules].
- **Should.** Without permission, name the source in plain letters of your own font. Don't imitate the logo with a colored box.
- **Should.** Treat logos as something that draws attention, even where they're allowed. Three colored logos in a row are louder than the name of the page.
- **Should.** Write down for each service: what it allows, what it demands, where you read it and when.

## How to compare two versions

- [ ] Count the texts, pictures and icons on the first screen, in both
- [ ] Show somebody the page for five seconds. What was it about, and what could you do there?
- [ ] Ask people to find one certain setting, and time it
- [ ] Look at every state, the longest name and text at 200%

## Common mistakes

- A description under every row, and none of them says what's set.
- One row, one arrow, one line, fourteen times.
- A group called "Other".
- The same status in three places on one page.
- All scores at once, each with its source and its number of votes.
- A main button that offers something that isn't possible yet.
- A logo that was put in because everybody does it.

<!-- links: written by tools/check.py --fix -->
[android-settings]: https://developer.android.com/design/ui/mobile/guides/patterns/settings
[android-settings-system]: https://source.android.com/docs/core/settings/settings-guidelines
[baymard-ratings]: https://baymard.com/blog/user-perception-of-product-ratings
[baymard-subpages]: https://baymard.com/blog/avoid-using-subpages
[baymard-tabs]: https://baymard.com/blog/avoid-horizontal-tabs
[hig-lists]: https://developer.apple.com/design/human-interface-guidelines/lists-and-tables
[hig-settings]: https://developer.apple.com/design/human-interface-guidelines/settings
[imdb-conditions]: https://m.imdb.com/conditions
[nng-accordions]: https://www.nngroup.com/articles/mobile-accordions/
[nng-common-region]: https://www.nngroup.com/articles/common-region/
[nng-headings]: https://www.nngroup.com/articles/layer-cake-pattern-scanning/
[nng-icons]: https://www.nngroup.com/articles/icon-usability/
[nng-minimalism]: https://www.nngroup.com/articles/aesthetic-minimalist-design/
[nng-progressive-disclosure]: https://www.nngroup.com/articles/progressive-disclosure/
[simkl-rules]: https://api.simkl.org/api-rules
[study-hidden-settings-2019]: https://doi.org/10.1109/sp.2019.00054
[study-tuch-2012]: https://research.google/pubs/the-role-of-visual-complexity-and-prototypicality-regarding-first-impression-of-websites-working-towards-understanding-aesthetic-judgments/
