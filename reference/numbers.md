# Numbers to look up

For the moment when you only need the figure. The chapter in each heading explains it.

These are the stable ones. Dates are in [deadlines.md](deadlines.md), framework versions in [frameworks.md](frameworks.md), and shares of system versions in [chapter 2](../guide/02-plan.md).

## Touch and space ([chapter 4](../guide/04-layout-and-touch.md))

| What | Value |
|---|---|
| Smallest target, iPhone | 44 x 44 pt, never under 28 x 28 [hig-accessibility] |
| Smallest target, Android | 48 x 48 dp [android-core-quality] |
| As a physical size | About 1 x 1 cm [nng-touch-targets] |
| Room between targets | About 12 pt with a visible shape, 24 pt without [hig-accessibility] |
| Side margins on a phone | 16 dp [android-content-structure] |
| Spacing scale | 4, 8, 12, 16, 24, 32, 48 |
| Length of a text line | 45 to 75 characters [android-core-quality] |

## Windows ([chapter 4](../guide/04-layout-and-touch.md))

| Width | Class [android-window-classes] | Height | Class |
|---|---|---|---|
| Under 600 dp | Compact | Under 480 dp | Compact |
| 600 to 839 | Medium | 480 to 899 | Medium |
| 840 to 1199 | Expanded | 900 and more | Expanded |
| 1200 to 1599 | Large | | |
| 1600 and more | Extra-large | | |

## Text ([chapter 5](../guide/05-visual-design.md))

| iPhone style [hig-typography] | Size/line in pt | | Android style [android-m3] | Size/line in sp |
|---|---|---|---|---|
| Large Title | 34/41 | | Display large, medium, small | 57/64, 45/52, 36/44 |
| Title 1 | 28/34 | | Headline large, medium, small | 32/40, 28/36, 24/32 |
| Title 2 | 22/28 | | Title large | 22/28 |
| Title 3 | 20/25 | | Title medium, small | 16/24, 14/20 |
| Headline, semibold | 17/22 | | Body large | 16/24 |
| Body | 17/22 | | Body medium | 14/20 |
| Callout | 16/21 | | Body small | 12/16 |
| Subhead | 15/20 | | Label large | 14/20 |
| Footnote | 13/18 | | Label medium | 12/16 |
| Caption 1, 2 | 12/16, 11/13 | | Label small | 11/16 |

| Rule | Value |
|---|---|
| Smallest text | 11 pt on iPhone [hig-typography]; 12 sp for reading text on Android [android-accessibility-design] |
| Must survive | 200% [hig-accessibility] |
| Contrast, normal text | 4.5:1 [hig-accessibility] |
| Contrast, large or bold text, icons | 3:1 [hig-accessibility], [android-core-quality] |

## Time ([chapter 11](../guide/11-behavior.md), [chapter 8](../guide/08-motion-haptics-sound.md))

| What | Value |
|---|---|
| Feels instant | 0.1 s [nng-response-times] |
| Keeps the train of thought | 1 s [nng-response-times] |
| Loses attention | 10 s [nng-response-times] |
| Spinner | 2 to 10 s [nng-progress] |
| Progress in percent | From 10 s [nng-progress] |
| Animation for a tap | About 100 ms [nng-animation] |
| Animation for a sheet or dialog | 200 to 300 ms [nng-animation] |
| Longest animation | 400 ms [nng-animation] |
| Flashing | At most 3 times a second [w3c-wcag] 2.3.1 |

## Speed ([chapter 14](../guide/14-performance.md))

| What | Value |
|---|---|
| First frame, iPhone | 400 ms [apple-launch-talk] |
| Too slow to start, Android | Cold 5 s, warm 2 s, hot 1 s or more [play-vitals] |
| One frame | 16 ms at 60 Hz, 8 ms at 120 Hz |
| Main thread per frame, iPhone | Under 5 ms [apple-responsiveness] |
| Crashes, limit on Google Play | 1.09% of daily users, 8% on one model [android-vitals] |
| Freezes, limit on Google Play | 0.47% of daily users, 8% on one model [android-vitals] |

## Structure ([chapter 3](../guide/03-navigation.md))

| What | Value |
|---|---|
| Main sections in the bottom bar | 3 to 5 [android-nav-design] |
| Title in the top bar, iPhone | Under 15 characters [hig-toolbars] |
| Tall header, open | About 40% of the window, measured on two Samsung screens. No official number |
| Buttons in Samsung's top bar | At most 3 [samsung-app-bar] |
| Settings on one screen ([chapter 21](../guide/21-settings-and-detail-pages.md)) | Fewer than 15 [android-settings] |
| Levels that hide something | At most 2 [nng-progressive-disclosure] |
| Actions in a notification, Android | Up to 3 [android-notification-design] |

## Icons and pictures ([chapter 5](../guide/05-visual-design.md), [chapter 20](../guide/20-release-and-after.md))

| What | Value |
|---|---|
| App icon, iPhone | 1024 x 1024 px, square, in layers [hig-app-icons] |
| App icon, Android | Two layers of 108 x 108 dp, logo within 66 dp, plus a one-color layer [android-adaptive-icons] |
| Splash icon, Android | 240 x 240 dp with a background, 288 x 288 without [android-splash] |
| iPhone Duo screenshots | 1398 x 2034 and 2007 x 2853 px [apple-screenshots] |

## Store limits ([chapter 20](../guide/20-release-and-after.md))

| What | Apple | Google Play |
|---|---|---|
| Name | 30 [apple-product-page] | 30 [play-listing] |
| Short text | Subtitle, 30 [apple-product-page] | 80 [play-listing] |
| Keywords | 100 bytes [apple-version-info] | None |
| Description | 4,000 [apple-version-info] | 4,000 [play-listing] |
| "What's new" | 4,000 [apple-version-info] | |
| Screenshots | Up to 10 [apple-product-page] | Up to 8 for each kind of device: at least 2 for phones, 3 for foldables, 4 for tablets [play-preview-assets] |
| Feature graphic | None | 1024 x 500 px [play-preview-assets] |
| Testers | 100 internal, 10,000 external [apple-testflight] | |
| Backup | | 25 MB for each app and person [android-backup] |
| Large-app warning | | Over 200 MB [play-size] |

<!-- links: written by tools/check.py --fix -->
[android-accessibility-design]: https://developer.android.com/design/ui/mobile/guides/foundations/accessibility
[android-adaptive-icons]: https://developer.android.com/develop/ui/compose/system/icon_design_adaptive
[android-backup]: https://developer.android.com/identity/data/autobackup
[android-content-structure]: https://developer.android.com/design/ui/mobile/guides/layout-and-content/content-structure
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[android-m3]: https://developer.android.com/develop/ui/compose/designsystems/material3
[android-nav-design]: https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns
[android-notification-design]: https://developer.android.com/design/ui/mobile/guides/home-screen/notifications
[android-settings]: https://developer.android.com/design/ui/mobile/guides/patterns/settings
[android-splash]: https://developer.android.com/develop/ui/views/launch/splash-screen
[android-vitals]: https://developer.android.com/topic/performance/vitals
[android-window-classes]: https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes
[apple-launch-talk]: https://developer.apple.com/videos/play/wwdc2019/423/
[apple-product-page]: https://developer.apple.com/app-store/product-page/
[apple-responsiveness]: https://developer.apple.com/documentation/xcode/improving-app-responsiveness
[apple-screenshots]: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/
[apple-testflight]: https://developer.apple.com/testflight/
[apple-version-info]: https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/
[hig-accessibility]: https://developer.apple.com/design/human-interface-guidelines/accessibility
[hig-app-icons]: https://developer.apple.com/design/human-interface-guidelines/app-icons
[hig-toolbars]: https://developer.apple.com/design/human-interface-guidelines/toolbars
[hig-typography]: https://developer.apple.com/design/human-interface-guidelines/typography
[nng-animation]: https://www.nngroup.com/articles/animation-duration/
[nng-progress]: https://www.nngroup.com/articles/progress-indicators/
[nng-progressive-disclosure]: https://www.nngroup.com/articles/progressive-disclosure/
[nng-response-times]: https://www.nngroup.com/articles/response-times-3-important-limits/
[nng-touch-targets]: https://www.nngroup.com/articles/touch-target-size/
[play-listing]: https://support.google.com/googleplay/android-developer/answer/13393723
[play-preview-assets]: https://support.google.com/googleplay/android-developer/answer/9866151
[play-size]: https://support.google.com/googleplay/android-developer/answer/9859372
[play-vitals]: https://support.google.com/googleplay/android-developer/answer/9844486
[samsung-app-bar]: https://developer.samsung.com/one-ui/comp/app-bar.html
[w3c-wcag]: https://www.w3.org/TR/WCAG22/
