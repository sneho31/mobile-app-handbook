# 3. Finding your way around

## The short version

- Two to five main sections: put them in a bar that's always visible.
- Navigation takes you places. It never performs actions.
- Back must always work, and must do what the phone's owner expects.
- Every tab remembers where you were.

## Choosing a structure

| Main sections | Use |
|---|---|
| 1 | No bar. One screen with a clear title |
| 2 to 5 | A bottom bar on phones. Google suggests three to five [android-nav-design] |
| More than 5 | Regroup first. Eight sections often turn out to be four, plus settings |
| Still more than 5 | Bottom bar for the main ones, and the rest behind a visible item labeled "Menu". A last resort: Apple advises against a "More" tab, because people miss what's in it [hig-tab-bars] |

**Why not hide it all behind a menu icon?** In a test with 179 people, hidden navigation on phones was used in 57% of cases, against 86% when part of it was visible. People were 15% slower, and content was over 20% harder to discover [nng-hidden-navigation]. Most people do recognize the three-line icon today [nng-menu-icon], but recognizing it isn't the same as opening it.

## The bottom bar

- **Must.** Use it only for moving between sections. An "Add" action belongs in a button [hig-tab-bars].
- **Should.** Keep it visible on every screen, except under a sheet or full-screen task [hig-tab-bars].
- **Should.** Give each item an icon *and* a short label, one word if possible [hig-tab-bars], [nng-icons].
- **Should.** Never hide or disable an item. If a section is empty, open it and explain why [hig-tab-bars].
- **Should.** Keep each section's own place: its scroll position and the screens opened inside it.
- **Should.** Use badges only for things that need attention [hig-tab-bars].
- **Consider.** Tapping the current item again returns to its first screen and scrolls to the top. Many apps do this, so people try it.

On wide windows the bar moves. On Android, large screens get a rail at the side instead, and medium ones can use either [android-nav-design]. On iPhone Duo the system puts bars at the side by itself, on the outer screen and when the phone is open in landscape [hig-iphone-duo]. Use the standard components and you get this for free.

## The top bar

- **Should.** Name the screen in under 15 characters. Don't use the app's name [hig-toolbars].
- **Should.** Show at most one highlighted main action, on the trailing side [hig-toolbars].
- **Should.** Use the standard back and close symbols [hig-toolbars].
- **Consider.** Move everything that's rarely used into an overflow menu.

## Back

Cross-platform apps easily get this wrong, because the two systems expect different things.

| | iPhone | Android |
|---|---|---|
| How | Swipe from the left edge, or the back button in the top bar | A system gesture from either edge, or a system button |
| Draw your own back button in the content? | No, use the standard one in the top bar | No, never [android-core-quality] |
| Closes | The current screen or sheet | The keyboard, a sheet, a dialog, then the screen, then the app |
| Preview while swiping | Built in | Built in from Android 16, if the app uses the new back system [android-16] |

- **Must.** Never block the swipe with your own horizontal gesture at the edge.
- **Must.** Once your app targets Android 16, the system no longer calls the old way of catching back (`onBackPressed`). Use the current one from your framework [android-16].
- **Must.** Back closes sheets, menus and full-screen photos before it leaves the screen [nng-bottom-sheets].
- **Should.** Only stop people from leaving when they'd lose something they typed.
- **Should.** Going back returns to the same scroll position, filter and selection.
- **Consider.** If you draw your own transitions on Android, let them follow the finger. The screen shrinks a little while people swipe, and springs back if they let go early [android-back-design].
- On Android, the arrow in the top bar (Up) and Back do the same thing inside the app, but Up never leaves the app [android-nav-principles].

## Going deeper

| Items on the next level | Use [nng-subnavigation] |
|---|---|
| Under 6 | Expand in place |
| 6 to 15 | A menu screen for that section |
| Over 15 | A landing page with groups and a search |

- **Should.** Avoid menus that slide over menus. People press Back and fall out of all of them [nng-subnavigation].
- **Consider.** Three levels as a limit. Deeper than that, offer search or shortcuts.

## Sheets and full-screen tasks

- **Should.** Use them for a short, self-contained task, with one way in and one way out [hig-modality].
- **Should.** Show one at a time. Never stack a sheet on a sheet [hig-sheets], [nng-bottom-sheets].
- **Should.** Put Cancel on the leading side and Done on the trailing side on iPhone [hig-sheets].
- **Should.** Let people drag a sheet down to close it, *and* show a close button [hig-sheets], [nng-bottom-sheets].
- **Must.** Ask before closing if something typed would be lost.

## Search

- **Should.** Give search its own place in the bar if people come to look for things. On iPhone it sits at the trailing end [hig-tab-bars].
- **Should.** Aim for one place that finds everything, and say what's being searched: "Search your lists" [hig-searching].
- **Should.** Show recent searches and suggestions before the first letter, and let people clear them. Others may be looking at the screen [hig-searching].
- **Should.** Keep the search text in the field after showing results. A third of shopping apps don't [baymard-apps].
- **Should.** Put a visible search button next to the field. Nine in ten shopping apps leave it out, and people get stuck [baymard-apps].
- **Should.** When nothing matches, say what was searched and offer a next step: other words, fewer filters, related items.

## Links into the app

- **Should.** Give every important screen an address, so that a link, notification, widget or search result can open exactly that screen.
- **Should.** Use normal web addresses on a domain of your own: Universal Links on iPhone [apple-universal-links], App Links on Android. With the app installed they open the app, and without it your website. No other app can catch them, because you prove that the domain is yours [android-app-links].
- **Must.** Check everything that arrives in a link. It's outside input ([chapter 16](16-security-and-privacy.md)).
- **Should.** Opening from a link builds the path behind it, so Back goes to the parent screen, not out of the app [android-nav-principles].
- **Should.** Go straight to the content, with no pop-ups or login in between where possible [android-deep-links].

## Common mistakes

- A bottom bar that disappears on the second level.
- An "Add" button disguised as a tab.
- A close button in the only corner that can't be reached.
- Losing the list position after opening one item.

<!-- links: written by tools/check.py --fix -->
[android-16]: https://developer.android.com/about/versions/16/behavior-changes-16
[android-app-links]: https://developer.android.com/training/app-links/about
[android-back-design]: https://developer.android.com/design/ui/mobile/guides/patterns/predictive-back
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[android-deep-links]: https://developer.android.com/training/app-links/create-deeplinks
[android-nav-design]: https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns
[android-nav-principles]: https://developer.android.com/guide/navigation/principles
[apple-universal-links]: https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app
[baymard-apps]: https://baymard.com/research-articles/mobile-app-ux-trends
[hig-iphone-duo]: https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo
[hig-modality]: https://developer.apple.com/design/human-interface-guidelines/modality
[hig-searching]: https://developer.apple.com/design/human-interface-guidelines/searching
[hig-sheets]: https://developer.apple.com/design/human-interface-guidelines/sheets
[hig-tab-bars]: https://developer.apple.com/design/human-interface-guidelines/tab-bars
[hig-toolbars]: https://developer.apple.com/design/human-interface-guidelines/toolbars
[nng-bottom-sheets]: https://www.nngroup.com/articles/bottom-sheet/
[nng-hidden-navigation]: https://www.nngroup.com/articles/hamburger-menus/
[nng-icons]: https://www.nngroup.com/articles/icon-usability/
[nng-menu-icon]: https://www.nngroup.com/articles/hamburger-menu-icon-recognizability/
[nng-subnavigation]: https://www.nngroup.com/articles/mobile-subnavigation/
