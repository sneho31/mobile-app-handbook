# 2. Decide before you build

## The short version

- Check that it should be an app at all.
- Leave out accounts, servers and tracking unless a task needs them. Each one brings duties that never end.
- Pick the framework you already know, unless it can't do the job.
- Budget for upkeep: both stores raise their minimum requirements every year.

## App or website?

| Build an app when | Build a website when |
|---|---|
| People will use it often | People will use it once or rarely |
| It must work offline | It's mostly reading or a form |
| It needs notifications, widgets, background work, the camera or sensors | It needs to be found by search and opened from a link |
| Speed and feel matter to the task | It changes every day |

**Must.** An app has to offer more than a website in a wrapper. Apple rejects the rest [apple-review] 4.2.

A good middle road is to start with a website that works well on phones, then build the app once people come back often.

## The first version

- **Should.** Ship one complete job, not ten half-done ones. "Complete" includes errors, offline, large text and dark mode.
- **Should.** Write down what the first version will *not* do. It saves more time than any plan.
- **Consider.** Build it for one platform first if your users are clearly on one. With a cross-platform framework, still test on both from the first week.

## Accounts, servers and data

Ask these in order. Stop at the first yes.

1. Can everything stay on the phone? Then you need no server, no login and no account deletion flow, and the privacy forms are short.
2. Is it only needed on the person's own devices? Then sync through their own cloud storage ([chapter 12](12-offline-and-sync.md)).
3. Do people share or work together? Then you need accounts and a server.

What an account costs you:

- **Must.** In-app account deletion on both stores, plus a web page for Google Play [apple-deletion], [play-deletion].
- **Must.** If the app isn't built around accounts, it must work without signing in [apple-review] 5.1.1(v).
- Password resets, stolen accounts, data requests and server bills.

Start the [data inventory](../templates/data-inventory.md) now. You'll need the same answers for the privacy policy and for both stores' privacy forms.

## Which phones to support

Share of active Android phones that run at least this version, 1 October 2026 [android-share]:

| Lowest version | API level | Reaches |
|---|---|---|
| Android 9 | 28 | 97.0% |
| Android 10 | 29 | 93.9% |
| Android 11 | 30 | 88.2% |
| Android 12 | 31 | 77.7% |
| Android 14 | 34 | 56.3% |

On iPhone, iOS 27 was on 61% of phones, iOS 26 on 32% and iOS 18 on 5% at the end of November 2026, in the data of one analytics company [telemetrydeck-ios].

- **Consider.** Android 10 or 11, and iOS 18, as a starting point for a new app at the end of 2026. Go lower if your users have older phones.
- **Must.** From April 2027, uploads to Apple must target iOS 15 or later [apple-submitting].
- Your framework sets a floor too: see [frameworks.md](../reference/frameworks.md).

## What it costs to publish

| | Apple | Google Play |
|---|---|---|
| Account | 99 USD a year [apple-enrollment] | 25 USD once [play-register] |
| Before the first release | Review of every version | New personal accounts: a closed test with at least 12 people for 14 days in a row [play-testers] |
| Without the store | Test builds through TestFlight: 100 internal and 10,000 external testers [apple-testflight] | A free account for up to 50 devices, with no fee or ID [android-verification] |
| Yearly upkeep | A new minimum SDK, usually in April [apple-upcoming] | A new target API level, usually at the end of August [play-target] |

- **Must.** Start the 12-person test early. It's the step that most often delays a first Android release.
- **Must.** Android's identity check for developers also covers apps installed from outside Google Play. It started in four countries on 30 September 2026 and goes worldwide in 2027 [android-verification].

## Apps that belong to something bigger

If the phone app goes with a computer program, a website or a device:

- **Must.** It has to do something useful on its own, without another app installed [apple-review] 4.2.3.
- **Must.** If it only mirrors software that runs on a computer, Apple allows this only for the person's own computer on the same local network [apple-review] 4.2.7.
- **Must.** Talking to other devices on the home network needs permission: iOS shows a prompt, and so does Android for apps that target Android 17 [apple-local-network], [android-17].
- **Should.** Decide which side owns the data before writing code. Two owners means conflicts.

## Name, look and rights

- **Must.** The name is at most 30 characters on both stores [apple-review] 2.3.7, [play-listing].
- **Must.** Don't use another company's name, logo or a look-alike icon [play-listing].
- **Should.** Search both stores for the name before you fall in love with it.
- **Must.** Show the licenses of the open-source parts you use, for example on a page in the settings. Most of them ask for it [google-oss-notices]. Frameworks and build tools can create that page for you.

## Common mistakes

- Adding a login because other apps have one.
- Choosing a framework because it's fashionable, then learning it on a deadline.
- Forgetting the yearly work. An app nobody maintains stops being shown to new phones [play-target].

<!-- links: written by tools/check.py --fix -->
[android-17]: https://developer.android.com/about/versions/17/behavior-changes-17
[android-share]: https://composables.com/android-distribution-chart
[android-verification]: https://developer.android.com/developer-verification
[apple-deletion]: https://developer.apple.com/support/offering-account-deletion-in-your-app/
[apple-enrollment]: https://developer.apple.com/support/enrollment/
[apple-local-network]: https://developer.apple.com/documentation/technotes/tn3179-understanding-local-network-privacy
[apple-review]: https://developer.apple.com/app-store/review/guidelines/
[apple-submitting]: https://developer.apple.com/app-store/submitting/
[apple-testflight]: https://developer.apple.com/testflight/
[apple-upcoming]: https://developer.apple.com/support/upcoming-requirements/
[google-oss-notices]: https://developers.google.com/android/guides/opensource
[play-deletion]: https://support.google.com/googleplay/android-developer/answer/13327111
[play-listing]: https://support.google.com/googleplay/android-developer/answer/13393723
[play-register]: https://support.google.com/googleplay/android-developer/answer/6112435
[play-target]: https://support.google.com/googleplay/android-developer/answer/11926878
[play-testers]: https://support.google.com/googleplay/android-developer/answer/14151465
[telemetrydeck-ios]: https://telemetrydeck.com/survey/apple/iOS/majorSystemVersions/
