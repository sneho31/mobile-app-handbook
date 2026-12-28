# 4. Layout, screens and fingers

## The short version

- Lay out by the space the window has, never by the device or its orientation.
- Keep content out from under cameras, bars, rounded corners and folds.
- Make targets at least 44 pt (iPhone) or 48 dp (Android), and larger near the edges.
- Test the smallest and the largest window first. The middle usually takes care of itself.

## Think in windows, not devices

One app now runs on small phones, foldables, tablets, split screens and desktop windows, and can change size while it's open.

| Window width | Name on Android | Typical layout |
|---|---|---|
| Under 600 dp | Compact | One column, bottom bar |
| 600 to 839 dp | Medium | One wide or two narrow panes, side rail |
| 840 to 1199 dp | Expanded | List beside detail, side rail |
| 1200 to 1599 dp | Large | Two or three panes |
| 1600 dp and more | Extra-large | Three panes, still with a limited text width |

[android-window-classes]. On Apple devices the same idea has two sizes, compact and regular [hig-layout].

- **Must.** Don't lock the app to portrait. For apps that target Android 16, the system ignores the lock on screens 600 dp and wider. For apps that target Android 17 there's no way to opt out, except for games [android-16], [android-17].
- **Must.** Don't use the screen size, "is this a tablet?" or the rotation to choose a layout. Use the window's size class [hig-iphone-duo], [android-window-classes].
- **Should.** Offer the same functions at every size. Only the arrangement changes [hig-layout].
- **Should.** Keep the scroll position, typed text and selection while the window changes size [android-core-quality].

### Layouts that work

- **List and detail.** One pane on phones, two side by side from 840 dp. Best for mail, notes, settings [android-canonical], [android-window-classes].
- **Main and supporting pane.** About 70% for the main content and 30% for the extras on wide windows [android-canonical].
- **Feed.** A grid that adds columns as space grows [android-canonical].

- **Should.** Keep lines of text between 45 and 75 characters. On a tablet that means a maximum width, not a wall-to-wall paragraph [android-core-quality].
- **Should.** Don't stretch buttons and fields across a wide window.

## Safe areas

- **Must.** Draw backgrounds edge to edge, and keep text and controls inside the safe area. On Android the opt-out is gone for apps that target Android 16 [android-16].
- **Must.** Ask the system for the safe area [hig-layout], [android-insets]. Never hard-code the height of a bar or notch. It differs by phone and can change while the app is open.
- **Must.** Put nothing that people tap or drag under the system's gesture areas at the edges and bottom [android-edge-design].
- **Must.** When the keyboard opens, the field being typed in and the button to continue stay visible.

## Foldables

What's true for Android foldables and iPhone Duo alike:

- Opening or closing the phone keeps the state: same screen, same position, same text [hig-iphone-duo], [android-adaptive-quality].
- No control sits on the fold [hig-iphone-duo].
- Grids use an even number of columns, so that no item lies across the fold [hig-iphone-duo].

And for iPhone Duo in particular:

- The outer screen is wider and shorter than on other iPhones, so the system moves the bars to the side. They stay there when the phone is open in landscape [hig-iphone-duo].
- Give every bar item a symbol *and* a title. An item without a symbol isn't shown in a side bar [apple-duo-prepare].
- The safe areas are uneven, because the bars sit on one side only [hig-iphone-duo].
- **Must.** Build with Xcode 27.1 or later. Apps built with Xcode 26 or earlier don't use the whole screen [apple-news-duo], [apple-duo-prepare].

## Touch targets

| | Minimum | Source |
|---|---|---|
| iPhone and iPad | 44 x 44 pt. Never under 28 x 28 pt | [hig-accessibility] |
| Android | 48 x 48 dp | [android-core-quality] |
| Any platform, as a physical size | About 1 x 1 cm | [nng-touch-targets] |

- In a lab study of one-handed thumb use, errors stopped falling at about 9.6 mm for single taps and 7.7 mm for repeated ones [study-parhi-2006].
- **Should.** Leave room between targets: about 12 pt around controls with a visible shape and 24 pt around those without [hig-accessibility].
- **Should.** Make the whole row tappable, not just the text in it [hoober-touch].
- **Must.** Keep destructive actions away from common ones.
- The visible icon can be small. The area that reacts can't.

### Forget the thumb-zone map

The popular picture of green and red thumb zones assumes that everybody holds the phone in one hand. In 1,333 observations on streets, trains and in cafés, 49% held it in one hand, 36% cradled it in two hands and tapped with one, and 15% used both thumbs. People also kept switching [hoober-holding].

What holds up better:

- People look at and touch the **center** of the screen most accurately. Targets of 7 mm work there, but corners need about 12 mm [hoober-touch].
- So put the content and the main action in the middle or lower part, and keep rare actions in the corners. Apple also calls the middle and the bottom easier to reach [hig-ios].
- Taps are off in predictable ways, depending on where on the screen they land. Correcting for that in software removed only about 8% of the errors in a game with over 12,000 installations [study-henze-2011]. Larger targets remain the main remedy.

## Spacing

- **Should.** Use 16 dp side margins and a four-column grid on phones [android-content-structure]. Keep the spacing between similar things the same [android-layout].
- **Consider.** One spacing scale for everything: 4, 8, 12, 16, 24, 32, 48. Close things belong together, distant things don't.
- **Should.** Make the gap inside a group clearly smaller than the gap between groups. The same 16 everywhere tells people nothing [expo-native-slop].

## With a keyboard, mouse or pen

Tablets, foldables and desktop windows often have one, and an app for phones runs there too. This is what people expect [android-adaptive-optimized]:

| They use | It does |
|---|---|
| Tab and arrow keys | Reach everything, with a visible sign where they are |
| Ctrl or Command with C, X, V, A or Z | Copy, cut, paste, select all, undo. Don't give these keys another job [hig-physical-keyboards] |
| Enter | Sends a message |
| Esc | Closes the menu, dialog or sheet, or clears the search |
| Space | Plays and pauses |
| Right click | Opens the same menu as a long press |
| Pointer over a button | Shows that it can be clicked |
| Ctrl with the mouse wheel, or a pinch on the trackpad | Zooms |

- **Should.** Connecting or removing a keyboard restarts nothing and loses no text [android-adaptive-ready].
- **Should.** Test one task from start to end with a keyboard only. It helps people with switch control as well ([chapter 15](15-accessibility.md)).

## Sizes to test

Test these at normal text size *and* at the largest one:

| Case | Size |
|---|---|
| Smallest phone you support | 360 dp wide on Android; the smallest iPhone your minimum iOS runs on |
| Foldable, open | 802 x 802 and 1024 x 768 dp |
| Tablet | 1024 x 640 and 1280 x 800 dp |
| Desktop window | 1600 x 900 dp |
| Split screen | Half of each of the above |
| iPhone Duo | Closed, open and half folded, in both directions |

The dp sizes come from Google's quality checklist [android-adaptive-quality].

## Common mistakes

- `if (width > 600) showTabletLayout()` evaluated once, at launch.
- A button that sits under the home indicator on some phones.
- Bars that look right in portrait and cover half the screen in landscape.
- A list row where only the title reacts.

<!-- links: written by tools/check.py --fix -->
[android-16]: https://developer.android.com/about/versions/16/behavior-changes-16
[android-17]: https://developer.android.com/about/versions/17/behavior-changes-17
[android-adaptive-optimized]: https://developer.android.com/docs/quality-guidelines/adaptive-app-quality/tier-2
[android-adaptive-quality]: https://developer.android.com/docs/quality-guidelines/adaptive-app-quality
[android-adaptive-ready]: https://developer.android.com/docs/quality-guidelines/adaptive-app-quality/tier-3
[android-canonical]: https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts
[android-content-structure]: https://developer.android.com/design/ui/mobile/guides/layout-and-content/content-structure
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[android-edge-design]: https://developer.android.com/design/ui/mobile/guides/layout-and-content/edge-to-edge
[android-insets]: https://developer.android.com/develop/ui/compose/system/insets
[android-layout]: https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-basics
[android-window-classes]: https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes
[apple-duo-prepare]: https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo
[apple-news-duo]: https://developer.apple.com/news/?id=kkphp5qo
[expo-native-slop]: https://github.com/expo/skills/blob/main/plugins/expo/skills/expo-design-system/references/native-slop.md
[hig-accessibility]: https://developer.apple.com/design/human-interface-guidelines/accessibility
[hig-ios]: https://developer.apple.com/design/human-interface-guidelines/designing-for-ios
[hig-iphone-duo]: https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo
[hig-layout]: https://developer.apple.com/design/human-interface-guidelines/layout
[hig-physical-keyboards]: https://developer.apple.com/design/human-interface-guidelines/keyboards
[hoober-holding]: https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php
[hoober-touch]: https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php
[nng-touch-targets]: https://www.nngroup.com/articles/touch-target-size/
[study-henze-2011]: https://doi.org/10.1145/2037373.2037395
[study-parhi-2006]: https://doi.org/10.1145/1152215.1152260
