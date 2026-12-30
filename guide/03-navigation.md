# 3. Finding your way around

## The short version

- Two to five main sections: put them in a bar that's always visible.
- Navigation takes you places. It never performs actions.
- Back must always work, and must do what the phone's owner expects.
- Every tab remembers where you were.
- The bar may have character. Change its look, not how it works.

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

### A bar with character

The standard bar works, and looks like everybody's. Apple's advice is to keep bars standard and show the brand in the content. The exception it encourages is a set of your own icons [apple-brand-talk]. So take the first step that's enough:

| Step | What changes | The price |
|---|---|---|
| 1. Accent color | The current item gets it [hig-branding] | None |
| 2. Your own icons | A small shape from the logo returns in each of them | Quiet: people notice it at the second look |
| 3. A marker of your own | The shape that shows the current item comes from the logo | It moves at every tap, and that can get tiring |
| 4. One special item | The section that matters most, often search, gets its own shape | It always draws the eye, even when people are somewhere else |

- **Should.** Give the sign a job. Something that only shows the brand takes room from the content [hig-branding].
- **Should.** Change one thing only. Size, place and behavior stay as people know them [hig-branding], and so do the names and the order.
- **Should.** Own icons are easy to recognize, belong together and stay clear when they're small [apple-brand-talk]. Test: cover the labels, and ask somebody what each one means.
- **Should.** Keep the label under a special item. A raised button in the middle usually means an action such as "New" [mobbin-tab-bar]. Without a word, people expect that.
- **Should.** Put a solid surface behind everything that rises over the page. Pictures that shine through a gap spoil the shape. Look at it over your busiest screen, in light and dark.
- **Should.** Keep a moving marker under 300 ms, and switch the movement off when people want less of it ([chapter 8](08-motion-haptics-sound.md)).
- **Consider.** Holding an item as a shortcut. Not everybody will find it, so the same thing needs a visible place too ([chapter 11](11-behavior.md#gestures)).
- On iPhone, stop at step 2. Apple warns that homemade versions of everyday controls rarely help a brand, and can make an app look dated [apple-brand-talk].

### Floating bars

On iPhone, the standard bar floats above the content [hig-tab-bars]. On Android it's less clear. Google Photos has had a floating bar with a separate search circle since July 2026, and Chat and Finance have one too [google-photos-bar]. But Google's guide describes its floating toolbar as a place for controls of the current page, or for moving between related pages, not for the main sections [android-floating-toolbar].

- **Should.** Use the platform's standard bar if you have no strong reason against it.
- **Consider.** A floating bar on Android if pictures or a map gain from running on underneath. The price is less room for each item.
- **Should.** Let the content fade out behind it, and leave enough space at the end of a list so that the last row isn't covered.

## The top bar

- **Should.** Name the screen in under 15 characters. Don't use the app's name [hig-toolbars].
- **Should.** Show at most one highlighted main action, on the trailing side [hig-toolbars].
- **Should.** Use the standard back and close symbols [hig-toolbars].
- **Consider.** Move everything that's rarely used into an overflow menu.

### A tall header that folds

Samsung's own apps start with a lot of empty space. The title stands large in the middle of it, and the content begins far down the screen. Scroll, and the header folds into a normal bar [samsung-app-bar]. On two Samsung screens we measured, the content began at about 40% of the height.

The idea behind it: the top of the screen is for looking, the rest is for touching [samsung-layout]. The first rows and the buttons come down to where people touch most accurately anyway ([chapter 4](04-layout-and-touch.md#forget-the-thumb-zone-map)). The price is that the first screen shows less, so use it because it fits your app, not because it looks modern.

How it's built:

- **Should.** Two states, open and folded, and nothing in between. When the finger lifts, the header moves on to the nearer one, or in the direction of the flick.
- **Should.** Keep the row with Back and the buttons at the lower edge of the open header [samsung-app-bar]. At the top edge they'd be farther away than before, and the whole point is lost.
- **Should.** Open the header only when the list is back at its top. Samsung's text says that it opens when people scroll up [samsung-app-bar]. Android has both kinds ready-made: `enterAlways` opens at once, and `exitUntilCollapsed` waits for the top [android-app-bars]. Apple's large title waits for the top, too [hig-toolbars]. With a header this tall, the first kind would push the content away in the middle of reading.
- **Should.** Bring it back as people left it, open or folded [samsung-app-bar].
- **Should.** Keep buttons and links out of the empty space. A title is enough, with one line below it if there's news, such as "3 new" [samsung-layout].
- **Should.** At most three buttons in the row [samsung-app-bar].
- **Should.** Keep it folded when there's no room to spare: in low windows, with the keyboard open, with search results, and with very large text.
- **Should.** Say the title once to screen readers. It's drawn twice, large and small, but it's one heading.
- **Must.** Let the list end above the bottom of the window in both states. Screen readers and keyboards scroll without a finger, so the header may still be open when they reach the last row.
- **Consider.** Limiting the open height, so that a tablet doesn't start with half a page of nothing.

Where it doesn't fit: pages that open with a picture (the picture already is the space for looking, and Samsung cuts it off with a straight line [samsung-layout]), games, forms that must fit on one screen, sheets, and pages where the result of a tap has to be seen at once. On iPhone, use the system's large title instead [hig-toolbars].

Test it with a short drag, a long drag, a flick down to the end and back, and a list that's too short to scroll.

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
- Apple describes two kinds [hig-search-fields]. **Consider** the one that fits how people search:

| | What a tap does | Good when people |
|---|---|---|
| A normal tab | Opens a page with suggestions and the field at the top | Want to look around |
| A separate button | Opens the field and the keyboard at once | Already know what they want |

- **Should.** Take this from the system's own component. The look is still changing: iOS 26 moved search out of the bar, reviewers found the rest of the bar cramped [nng-liquid-glass], and the test version of iOS 26.4 put it back in two of Apple's own apps [ios-264-search].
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
- A tall header that stops halfway, or that opens in the middle of a list.
- An "Add" button disguised as a tab.
- A section disguised as an "Add" button: raised, in the middle, and without a label.
- A close button in the only corner that can't be reached.
- Losing the list position after opening one item.

<!-- links: written by tools/check.py --fix -->
[android-16]: https://developer.android.com/about/versions/16/behavior-changes-16
[android-app-bars]: https://developer.android.com/develop/ui/compose/components/app-bars
[android-app-links]: https://developer.android.com/training/app-links/about
[android-back-design]: https://developer.android.com/design/ui/mobile/guides/patterns/predictive-back
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[android-deep-links]: https://developer.android.com/training/app-links/create-deeplinks
[android-floating-toolbar]: https://developer.android.com/develop/ui/compose/components/floating-toolbar
[android-nav-design]: https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns
[android-nav-principles]: https://developer.android.com/guide/navigation/principles
[apple-brand-talk]: https://developer.apple.com/videos/play/wwdc2026/251/
[apple-universal-links]: https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app
[baymard-apps]: https://baymard.com/research-articles/mobile-app-ux-trends
[google-photos-bar]: https://9to5google.com/2026/07/17/google-photos-floating-bottom-bar-android/
[hig-branding]: https://developer.apple.com/design/human-interface-guidelines/branding
[hig-iphone-duo]: https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo
[hig-modality]: https://developer.apple.com/design/human-interface-guidelines/modality
[hig-search-fields]: https://developer.apple.com/design/human-interface-guidelines/search-fields
[hig-searching]: https://developer.apple.com/design/human-interface-guidelines/searching
[hig-sheets]: https://developer.apple.com/design/human-interface-guidelines/sheets
[hig-tab-bars]: https://developer.apple.com/design/human-interface-guidelines/tab-bars
[hig-toolbars]: https://developer.apple.com/design/human-interface-guidelines/toolbars
[ios-264-search]: https://9to5mac.com/2026/02/23/ios-26-4-makes-two-app-updates-that-bring-back-ios-18-designs/
[mobbin-tab-bar]: https://mobbin.com/glossary/tab-bar
[nng-bottom-sheets]: https://www.nngroup.com/articles/bottom-sheet/
[nng-hidden-navigation]: https://www.nngroup.com/articles/hamburger-menus/
[nng-icons]: https://www.nngroup.com/articles/icon-usability/
[nng-liquid-glass]: https://www.nngroup.com/articles/liquid-glass/
[nng-menu-icon]: https://www.nngroup.com/articles/hamburger-menu-icon-recognizability/
[nng-subnavigation]: https://www.nngroup.com/articles/mobile-subnavigation/
[samsung-app-bar]: https://developer.samsung.com/one-ui/comp/app-bar.html
[samsung-layout]: https://developer.samsung.com/one-ui/layout/basic.html
