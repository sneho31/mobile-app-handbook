# 20. Release, and what comes after

## The short version

- Start the paperwork a month early. It takes longer than you think.
- Release to a few people, watch, then to everybody.
- Build in "Please update" from the very first version. You can't add it later to phones that are already out there.
- Never lose the signing key.

## Timeline for the first release

| When | What |
|---|---|
| **A month before** | Open the developer accounts. A company needs a free D-U-N-S number first, which can take up to 28 days [play-verify] |
| | New personal account on Google Play: start the closed test. It needs at least 12 people for 14 days in a row [play-testers] |
| | Put the privacy policy online |
| **Two weeks before** | Write the [store listing](../templates/store-listing.md), take the screenshots |
| | Fill in the privacy and age forms |
| | Prepare a test account for the reviewers |
| **One week before** | Freeze features. Fix only |
| | Build the release version and test it by hand |
| **Release day** | Not on a Friday |
| **Two days after** | Look at crashes, reviews and mail, twice a day |

## The store page

| | Apple | Google Play |
|---|---|---|
| Name | 30 characters [apple-review] 2.3.7 | 30 characters [play-listing] |
| One-liner | Subtitle, 30 characters [apple-product-page] | Short description, 80 characters [play-listing] |
| Description | 4,000 characters [apple-version-info] | 4,000 characters [play-listing] |
| Keywords | 100 bytes. That's 100 plain letters, and fewer in many other scripts [apple-version-info] | None |
| Screenshots | Up to 10. The first one to three show up in search results [apple-product-page] | 2 to 8 for phones, 3 to 8 for foldables, at least 4 for tablets [play-preview-assets] |
| Wide picture | None | "Feature graphic", 1024 x 500 pixels, required [play-preview-assets] |
| Video | Up to 30 seconds [apple-product-page] | Optional |
| Not allowed | Prices in the name, other platforms, screens that don't show the app in use [apple-review] 2.3 | "#1", "Best", prices, unnamed praise, emoji, all capitals [play-listing] |

- **Should.** Say what people can do with the app in the first line. Few read further.
- **Should.** Show the real app in the screenshots, one benefit each, with real-looking content. Words take up a fifth of the picture at most [play-preview-assets].
- **Should.** On Google Play, add at least four phone screenshots of 1080 x 1920 pixels or more. With fewer, the app can't appear in the recommendations that show pictures. Give each one a description for screen readers, up to 140 characters [play-preview-assets].
- **Must.** Own the rights to everything in the pictures, and show made-up people instead of real ones [apple-review] 2.3.9.
- **Must.** From April 2027, Apple wants screenshots for iPhone Duo too: 1398 x 2034 and 2007 x 2853 pixels [apple-screenshots].

## Why apps get rejected

Before you submit, check these [apple-review]:

- [ ] It crashes, a link is dead, or it still says "lorem ipsum" (2.1)
- [ ] The reviewers can't sign in: no test account, or the server was off (2.1)
- [ ] It's a website in a frame, or a copy of another app (4.2, 4.3)
- [ ] Digital things are sold outside the store's payment (3.1.1)
- [ ] The privacy policy is missing in the app, or the form doesn't match what the app does (5.1.1)
- [ ] A permission has a vague reason (5.1.1)
- [ ] The account can't be deleted (5.1.1(v))
- [ ] People can post things, but not report or block (1.2)

If it's rejected, read the exact clause, fix it, and answer politely. If you think they're wrong, say why. It's a conversation with people.

## Keys and version numbers

- **Must.** Let Google keep the app's signing key (Play App Signing). If you lose the upload key, it can be replaced. If you keep the signing key yourself and lose it, you can never update the app again [android-signing].
- **Must.** Store keys, certificates and passwords in a password manager, not in the repository.
- **Must.** Raise the version code with every upload. Google never accepts the same one twice [android-versioning].
- **Should.** Give people a version they can read, such as 1.4.0, and show it under "About" in the settings ([chapter 21](21-settings-and-detail-pages.md)).

## Release slowly

| | Apple | Google Play |
|---|---|---|
| How | Phased release over 7 days: 1, 2, 5, 10, 20, 50, 100% [apple-phased] | You choose the percentage and raise it by hand. Only for updates, not for the first release [play-staged] |
| Stop | Pause for up to 30 days in total [apple-phased] | Halt at any time [play-staged] |
| Go back | Not possible. Send a new version | Not possible. People keep what they have [play-staged] |

- **Should.** Look at the crash rate at each step. Go on only if it's no worse than before.
- **Should.** Put risky features behind a switch on your server, so that you can turn them off without an update.

## "Please update"

Old versions stay on phones for years. One day, one of them will be dangerous or stop working with your server.

- **Must.** In the first version already, ask your server for two numbers: the lowest version that still works, and the latest one [firebase-min-version].
- **Must.** Compare them as numbers. As text, "1.10.0" comes before "1.2.0" [firebase-min-version].
- **Must.** If the numbers can't be loaded, let people in.
- **Should.** Block only for a real danger. In all other cases, show a line that people can close.
- **Should.** Try it on a small group first. A wrong number locks everybody out [firebase-min-version].
- On Android, the store can show the update inside your app [android-updates].

## Watching

| Look at | Alarm |
|---|---|
| Crashes and freezes ([chapter 14](14-performance.md)) | Worse than the version before |
| Time to the first screen | Growing from version to version |
| Reviews and mail | The same complaint three times |
| The one task the app is for | Fewer people finish it |

- **Should.** Measure little, without names, and ask first ([chapter 16](16-security-and-privacy.md)). Five numbers you act on beat fifty you don't.
- **Should.** Answer reviews, most of all the bad ones, with facts and without excuses.
- How many come back? Published averages are around 25% on the next day, and 4 to 7% after a month [uxcam-retention], [adjust-retention]. They come from companies that sell such statistics, and each counts differently. Compare with yourself instead.

## Every year

Apps need care even if you add nothing.

| When | What |
|---|---|
| January to April | Move to Apple's new minimum SDK. It usually takes effect in April [apple-upcoming] |
| June to September | Try the beta versions of the new iPhone and Android systems |
| By the end of August | Raise the Android target API level [play-target] |
| September | The new iPhone system arrives. Test on the first day |
| Twice a year | Update libraries, renew certificates, read the privacy forms again |

The current dates are in [deadlines.md](../reference/deadlines.md).

## When it ends

- **Should.** Tell people some months ahead, in the app.
- **Must.** Let them take their data with them.
- **Must.** End subscriptions first, then the servers.
- **Must.** Delete personal data, and say when it's done.

## Common mistakes

- The first upload on the day it should go live.
- Releasing to 100% at once "because it's a small change".
- A key that exists only on one laptop.
- Nobody reads the reviews.

<!-- links: written by tools/check.py --fix -->
[adjust-retention]: https://www.adjust.com/blog/what-makes-a-good-retention-rate/
[android-signing]: https://developer.android.com/studio/publish/app-signing
[android-updates]: https://developer.android.com/guide/playcore/in-app-updates
[android-versioning]: https://developer.android.com/studio/publish/versioning
[apple-phased]: https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases/
[apple-product-page]: https://developer.apple.com/app-store/product-page/
[apple-review]: https://developer.apple.com/app-store/review/guidelines/
[apple-screenshots]: https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/
[apple-upcoming]: https://developer.apple.com/support/upcoming-requirements/
[apple-version-info]: https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/
[firebase-min-version]: https://firebase.google.com/docs/remote-config/use-cases/minimum-version
[play-listing]: https://support.google.com/googleplay/android-developer/answer/13393723
[play-preview-assets]: https://support.google.com/googleplay/android-developer/answer/9866151
[play-staged]: https://support.google.com/googleplay/android-developer/answer/6346149
[play-target]: https://support.google.com/googleplay/android-developer/answer/11926878
[play-testers]: https://support.google.com/googleplay/android-developer/answer/14151465
[play-verify]: https://support.google.com/android-developer-console/answer/16561738
[uxcam-retention]: https://uxcam.com/blog/mobile-app-retention-benchmarks/
