# Checklist: release

Copy this for each release. Lines marked **first** matter only for the first one. The dates behind the technical rules are in [deadlines.md](../reference/deadlines.md).

## The app

- [ ] The [behavior checklist](behavior.md) is done, on the release build
- [ ] The [accessibility checklist](accessibility.md) is done for new screens
- [ ] An update from the oldest version still in use keeps all data
- [ ] No test server, test account or debug menu is left in the build
- [ ] Logs contain no personal data
- [ ] The version number is raised, and visible in the settings
- [ ] Crash reports arrive, and they're readable: symbol or mapping files are uploaded
- [ ] The licenses of the open-source parts are shown in the app
- [ ] If people can post: reporting, blocking and the terms work ([chapter 16](../guide/16-security-and-privacy.md))
- [ ] **First:** the check for a minimum version works ([chapter 20](../guide/20-release-and-after.md))
- [ ] **First:** restoring data from a phone backup works

## Speed

- [ ] Start time on the slow phone is no worse than before
- [ ] The longest list scrolls without a stutter
- [ ] The download is no larger than expected

## Security

- [ ] No keys or passwords in the code, the build or the repository's history
- [ ] Tokens are in the Keychain or Keystore
- [ ] Everything uses HTTPS, and certificate checks are on
- [ ] Libraries are up to date, without known holes
- [ ] Links from outside are checked, and none does harm by itself

## Privacy

- [ ] The [data inventory](../templates/data-inventory.md) is up to date, including new libraries
- [ ] The privacy policy, both stores' forms and the inventory say the same
- [ ] The policy opens from the store page and from inside the app
- [ ] Deleting the account works, in the app and on the web

## iPhone

- [ ] Built with the SDK that Apple asks for at the moment
- [ ] A launch screen is set in `Info.plist`. Without it, builds with the iOS 27 SDK are refused [apple-launch-screen]
- [ ] Every permission has a specific reason
- [ ] Reasons for restricted system functions are declared, for libraries too [apple-required-reasons]
- [ ] The privacy labels are filled in
- [ ] The age questions are answered, including the two from November 2026 [apple-asc-notes]
- [ ] Runs on iPad, at least in the iPhone size [apple-review] 2.4.1
- [ ] Looks right on iPhone Duo, open and closed
- [ ] Third-party sign-in: an equal private option is there, or an exemption applies [apple-review] 4.8
- [ ] The trader status for the European Union is set [apple-upcoming]
- [ ] Notes for the reviewers: a test account, and how to reach anything hidden

## Android

- [ ] The target API level is the one Google Play asks for [play-target]
- [ ] An App Bundle, signed with the upload key
- [ ] Code shrinking (R8) is on, and the app was tested with it
- [ ] Native libraries support 16 KB pages [android-page-size]
- [ ] The Data safety form is filled in [play-data-safety]
- [ ] Declarations for sensitive permissions and foreground services are in place [play-foreground]
- [ ] The pre-launch report shows nothing serious [play-prelaunch]
- [ ] **First**, for a new personal account: the test with 12 people for 14 days is done [play-testers]
- [ ] Package name and signing key are registered with a verified developer account [android-verification]

## The store page

- [ ] The [store listing](../templates/store-listing.md) is filled in, in every language
- [ ] The screenshots show this version
- [ ] "What's new" says something people care about
- [ ] The support address works, and somebody reads the mail

## Going live

- [ ] Phased release on Apple, 5 to 10% on Google Play
- [ ] Not on a Friday, and not before a holiday
- [ ] Somebody looks at crashes and reviews after 2, 24 and 48 hours
- [ ] You know how to stop it, and who does
- [ ] The release is tagged in the repository

## Afterwards

- [ ] Raise to 100% once the numbers are as good as before
- [ ] Write down what went wrong, and add a line to the right checklist

<!-- links: written by tools/check.py --fix -->
[android-page-size]: https://developer.android.com/guide/practices/page-sizes
[android-verification]: https://developer.android.com/developer-verification
[apple-asc-notes]: https://developer.apple.com/help/app-store-connect/release-notes/
[apple-launch-screen]: https://developer.apple.com/documentation/technotes/tn3208-preparing-your-apps-launch-screen-to-meet-app-store-requirements
[apple-required-reasons]: https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api
[apple-review]: https://developer.apple.com/app-store/review/guidelines/
[apple-upcoming]: https://developer.apple.com/support/upcoming-requirements/
[play-data-safety]: https://support.google.com/googleplay/android-developer/answer/10787469
[play-foreground]: https://support.google.com/googleplay/android-developer/answer/13392821
[play-prelaunch]: https://support.google.com/googleplay/android-developer/answer/9842757
[play-target]: https://support.google.com/googleplay/android-developer/answer/11926878
[play-testers]: https://support.google.com/googleplay/android-developer/answer/14151465
