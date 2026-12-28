# Deadlines and rules with a date

The one place for everything that changes with the calendar. Other pages link here instead of repeating dates.

`python tools/check.py` warns about deadlines within the next 120 days, and about dates that have passed and are still under "Coming up".

Last full check: 2026-12-28

## Coming up

| Date | Who | What | Source |
|---|---|---|---|
| 2027-01-01 | California, Apple, Google | Apps can get the age range of people in California. On Google Play the system behind it becomes mandatory during January. Apple provides it for accounts created from this day on | [apple-age], [android-regional-age] |
| 2027-01-12 | Apple | Answer the two new age questions, "Shared Location" and "Dating and Relationships", for **every** app, not only for updates | [apple-asc-notes] |
| 2027-02-01 | Google Play | Updates that don't support 16 KB memory pages can't be released any more. Concerns apps with native libraries, and that includes Flutter and React Native apps: use current versions | [android-page-size] |
| 2027-02-15 | Google Play | Memory use and code shrinking may affect how visible an app is. Limits in [chapter 14](../guide/14-performance.md) | [android-vitals] |
| 2027-04-01 | Apple | Some day in April: build with the iOS 27 SDK, and target iOS 15 or later | [apple-submitting] |
| 2027-04-01 | Apple | Some day in April: screenshots for iPhone Duo | [apple-news-duo] |
| 2027-08-31 | Google Play | Expected from the pattern of past years, not announced yet: new apps and updates target Android 17 (API level 37) | [play-target] |
| 2027-09-30 | Google Play | The new fees reach the rest of the world. See [chapter 18](../guide/18-money.md) | [play-fees-rollout] |
| 2027-12-31 | Android | During 2027, no exact date: apps from anywhere need a verified developer, worldwide | [android-verification] |

## In force

| Since | Who | What | Source |
|---|---|---|---|
| 2026-10-23 | Apple | iPhone Duo is on sale. Apps built with Xcode 26 or earlier don't use its whole screen | [apple-news-duo], [apple-duo-prepare] |
| 2026-09-30 | Android | Verified developers in Brazil, Indonesia, Singapore and Thailand | [android-verification] |
| 2026-08-31 | Google Play | New apps and updates target Android 16 (API level 36). Older apps need at least level 35 to be offered to new people on newer phones | [play-target] |
| 2026-06-04 | Texas | Age range for new accounts, with parents' consent for minors | [apple-age], [play-state-laws] |
| 2026-04-28 | Apple | Build with Xcode 26 and the iOS 26 SDK or later | [apple-upcoming] |
| 2026-04-22 | United States | Companies have to follow the changed children's privacy rule (COPPA) | [us-coppa] |
| 2026-02-24 | Apple | Apps rated 18+ need confirmed adults in Australia, Brazil and Singapore | [apple-age] |
| 2026-01-31 | Apple | The new age questions have to be answered before you can send an update | [apple-upcoming] |
| 2025-06-28 | European Union | The European Accessibility Act applies. See [chapter 15](../guide/15-accessibility.md) | [eu-accessibility-act] |
| 2024-05-01 | Apple | Approved reasons for certain system functions, for libraries too | [apple-required-reasons] |
| 2023-11-13 | Google Play | Personal accounts opened after this day: a test with 12 people for 14 days before the first release | [play-testers] |

Builds with the iOS 27 SDK also need a launch screen in `Info.plist`, or the upload is refused [apple-launch-screen].

## Unclear

Look these up before you rely on them.

| What | State at the last check |
|---|---|
| Age laws in Alabama, Utah and Louisiana | Alabama's law takes effect on 2027-01-01, but its rules aren't final. Apple has paused its solution there, and lists Utah and Louisiana as "coming soon" [apple-age], [android-regional-age] |
| The new European accessibility standard, EN 301 549 V4.1.1 | Adopted in August 2026. In September 2026 it had no legal effect yet [en301549-status] |

## Every year

| Month | Usual event |
|---|---|
| April | Apple raises the minimum SDK |
| May, June | Google I/O and Apple's WWDC: new systems are shown, first test versions |
| Summer | The final version of Android |
| August 31 | Google Play raises the target API level |
| September | The new iPhone system and iPhones |

## Where to look

- Apple: [upcoming requirements](https://developer.apple.com/support/upcoming-requirements/) and [developer news](https://developer.apple.com/news/)
- Google Play: [target API level](https://support.google.com/googleplay/android-developer/answer/11926878) and the [policy pages](https://play.google/developer-content-policy/)
- Android: [the current version's changes](https://developer.android.com/about/versions)

<!-- links: written by tools/check.py --fix -->
[android-page-size]: https://developer.android.com/guide/practices/page-sizes
[android-regional-age]: https://developer.android.com/distribute/age-appropriate-experiences/regional-protections
[android-verification]: https://developer.android.com/developer-verification
[android-vitals]: https://developer.android.com/topic/performance/vitals
[apple-age]: https://developer.apple.com/support/age-assurance/
[apple-asc-notes]: https://developer.apple.com/help/app-store-connect/release-notes/
[apple-duo-prepare]: https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo
[apple-launch-screen]: https://developer.apple.com/documentation/technotes/tn3208-preparing-your-apps-launch-screen-to-meet-app-store-requirements
[apple-news-duo]: https://developer.apple.com/news/?id=kkphp5qo
[apple-required-reasons]: https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api
[apple-submitting]: https://developer.apple.com/app-store/submitting/
[apple-upcoming]: https://developer.apple.com/support/upcoming-requirements/
[en301549-status]: https://www.sitebrunch.com/en/facts/en-301-549
[eu-accessibility-act]: https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/european-accessibility-act-eaa_en
[play-fees-rollout]: https://android-developers.googleblog.com/2026/03/a-new-era-for-choice-and-openness.html
[play-state-laws]: https://support.google.com/googleplay/android-developer/answer/16569691
[play-target]: https://support.google.com/googleplay/android-developer/answer/11926878
[play-testers]: https://support.google.com/googleplay/android-developer/answer/14151465
[us-coppa]: https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule
