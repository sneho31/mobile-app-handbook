# iPhone and Android, side by side

What to keep the same, what to leave to each platform, and where the two contradict each other.

## Share this

Content, structure, names of things, colors, your icons and pictures, the data, and what the app can do. People who switch phones should feel at home.

## Leave this to each platform

| | iPhone | Android |
|---|---|---|
| Main sections | Tab bar at the bottom [hig-tab-bars] | Navigation bar at the bottom, a rail at the side on wide windows [android-nav-design] |
| Back | Button in the top bar, swipe from the left edge | System gesture from both edges, or a system button. None of your own in the content [android-core-quality] |
| Large title | Shrinks into the bar when people scroll, and is large again at the top [hig-toolbars] | Small, medium or large top bar [android-app-bars]. Samsung: centered in a tall header [samsung-app-bar] |
| Main action | A button in the top bar, or in the content | Often a floating button. At most one [android-nav-design] |
| More actions | Menu behind "..." in the top bar | The same, behind three dots |
| Choices after a tap | Action sheet [hig-action-sheets] | Bottom sheet or menu |
| Dialog buttons | Verbs in title style: "Delete Photo" | Verbs in sentence style: "Delete photo" |
| Date and time | The system's picker | The system's picker |
| Switches, checkboxes | Switch in settings, checkmark in lists | Switch, checkbox, radio button |
| Typeface | San Francisco | Roboto, or what the phone's maker uses |
| Feedback on touch | Dims or highlights | A ripple |
| Sharing | Share sheet | Sharesheet |
| Notifications by kind | Your own settings screen [hig-notifications] | Channels in the system settings [android-notification-design] |
| Live status | Live Activity [hig-live-activities] | Live Update [android-live-updates] |
| Sign-in helper | Passwords app and Keychain | Credential Manager |

## Where they contradict each other

| Question | Apple says | Google says | What we do |
|---|---|---|---|
| A light/dark switch inside the app? | Avoid it, follow the system [hig-dark-mode] | Fine, with "system default" as the recommended choice [android-themes] | Follow the system. Add a switch only if people ask |
| Your own screen before the permission question? | Exactly one button that goes on to the question, no way out [hig-privacy] | People must be able to say no there [android-permissions] | Build it twice, or explain it in the normal screen and skip the extra one |
| An app for the biggest screens? | iPad and iPhone Duo through size classes [hig-layout] | Window size classes [android-window-classes] | Lay out by the window, never by the device |
| Asking for a rating | At a good moment, a week or two apart [hig-ratings] | No question before it, no button [android-review-prompt] | Follow the stricter rule on both: no question, no button |
| A floating bar for the main sections? | Yes, it's the standard [hig-tab-bars] | Its floating toolbar is meant for the current page [android-floating-toolbar], yet Google Photos uses such a bar [google-photos-bar] | The standard bar on both. Floating on Android only with a good reason |
| Smallest target | 44 pt [hig-accessibility] | 48 dp [android-core-quality] | 48 on both. It costs nothing |
| Smallest text | 11 pt [hig-typography] | 12 sp for reading text [android-accessibility-design] | 12 on both |
| Deleting the account | In the app [apple-deletion] | In the app and on the web [play-deletion] | Both |

## In the background

| | iPhone | Android |
|---|---|---|
| Finish something short | `beginBackgroundTask` [apple-background] | Expedited work in WorkManager [android-background] |
| Large uploads and downloads | Background `URLSession` [apple-background] | WorkManager or a user-started transfer [android-background] |
| Refresh now and then | `BGAppRefreshTask`, up to 30 seconds. The system picks the time [apple-background] | Periodic work in WorkManager. The system picks the time [android-background] |
| Always on | Only for music, navigation, calls and the like | Only with a foreground service of a permitted kind, and a visible notification [play-foreground] |

Neither system lets an app run whenever it likes. Plan so that nothing breaks if background work comes hours late, or not at all.

## Units

- **pt** (iPhone) and **dp** (Android) both mean "independent of how fine the screen is". One is close to the other, so the same numbers work on both.
- **sp** is dp that also grows with the person's text size. Use it for all text on Android.
- Never design in pixels.

<!-- links: written by tools/check.py --fix -->
[android-accessibility-design]: https://developer.android.com/design/ui/mobile/guides/foundations/accessibility
[android-app-bars]: https://developer.android.com/develop/ui/compose/components/app-bars
[android-background]: https://developer.android.com/develop/background-work/background-tasks
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[android-floating-toolbar]: https://developer.android.com/develop/ui/compose/components/floating-toolbar
[android-live-updates]: https://developer.android.com/develop/ui/views/notifications/live-update
[android-nav-design]: https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns
[android-notification-design]: https://developer.android.com/design/ui/mobile/guides/home-screen/notifications
[android-permissions]: https://developer.android.com/training/permissions/requesting
[android-review-prompt]: https://developer.android.com/guide/playcore/in-app-review
[android-themes]: https://developer.android.com/design/ui/mobile/guides/styles/themes
[android-window-classes]: https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes
[apple-background]: https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app
[apple-deletion]: https://developer.apple.com/support/offering-account-deletion-in-your-app/
[google-photos-bar]: https://9to5google.com/2026/07/17/google-photos-floating-bottom-bar-android/
[hig-accessibility]: https://developer.apple.com/design/human-interface-guidelines/accessibility
[hig-action-sheets]: https://developer.apple.com/design/human-interface-guidelines/action-sheets
[hig-dark-mode]: https://developer.apple.com/design/human-interface-guidelines/dark-mode
[hig-layout]: https://developer.apple.com/design/human-interface-guidelines/layout
[hig-live-activities]: https://developer.apple.com/design/human-interface-guidelines/live-activities
[hig-notifications]: https://developer.apple.com/design/human-interface-guidelines/managing-notifications
[hig-privacy]: https://developer.apple.com/design/human-interface-guidelines/privacy
[hig-ratings]: https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews
[hig-tab-bars]: https://developer.apple.com/design/human-interface-guidelines/tab-bars
[hig-toolbars]: https://developer.apple.com/design/human-interface-guidelines/toolbars
[hig-typography]: https://developer.apple.com/design/human-interface-guidelines/typography
[play-deletion]: https://support.google.com/googleplay/android-developer/answer/13327111
[play-foreground]: https://support.google.com/googleplay/android-developer/answer/13392821
[samsung-app-bar]: https://developer.samsung.com/one-ui/comp/app-bar.html
