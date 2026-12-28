# 10. First run, accounts and permissions

## The short version

- The first screen is already useful. No tour, no forced sign-in, no row of permission questions.
- Ask for a thing at the moment it's needed, and say why.
- "No" is a normal answer. The app keeps working.
- People can leave as easily as they came: delete the account, take their data along.

## The first minute

1. **The launch screen looks like the first screen**, without text, logo or advertising [hig-launching]. It's gone as soon as the app can draw.
2. **Something useful appears.** Sample content, popular items, or an empty screen with one clear thing to do.
3. **Questions come only if the first screen needs the answer.** Everything else gets a sensible default that people can change later [hig-onboarding].
4. **Help appears where it's needed**: one or two sentences next to the thing itself [hig-help].

**Skip the tour.** In a test with 70 people, a tutorial didn't help. Those who read it finished 91% of the tasks, those who skipped it 94%. The readers even found the tasks harder [nng-tutorials]. If your app needs explaining, fix the screen first. And don't advertise features to people who have just installed the app: that belongs on the store page [nng-onboarding].

If you really need an introduction:

- **Should.** Keep it to a few screens that people can skip and find again later [hig-onboarding].
- **Should.** Let people do something instead of reading about it [hig-onboarding].
- **Should.** Explain your app, not how a phone works [hig-onboarding].
- **Should.** Don't ask about taste, such as a color scheme. People can't know yet [nng-onboarding].

**Must.** If the app has to download more before it works, say how much and ask first [apple-review] 4.2.3.

## Accounts

- **Must.** Don't demand an account if the app isn't built around one [apple-review] 5.1.1(v).
- **Should.** Let people look around first. Ask them to sign in when they want something that needs it: saving, syncing, buying [hig-accounts], [nng-login-walls].
- **Should.** Say what they get from an account, in one sentence, right there [hig-accounts].
- **Should.** Keep what a guest has made when they create an account.
- **Should.** Bring people back to what they were doing after signing in.
- **Should.** Keep them signed in. Ask again only before something sensitive.

### Ways to sign in

- **Should.** Offer a passkey first. In figures from the industry group behind it, 93% of sign-ins with a passkey succeed, against 78% of the older kind with a second step such as a code [fido-index]. Put the other ways behind "Other options" [android-passkeys-design]. On iPhone, a saved passkey can show up right in the name field, like a saved password [apple-passkeys].
- **Should.** Suggest creating a passkey when people sign up, after they sign in with a password, when they recover an account, and in the settings [android-passkeys-design].
- **Must.** Send people to Google, Apple and others through the system browser or the provider's own kit, never through a web view inside your app [rfc8252], [google-oauth].
- **Must.** If you offer sign-in with Google, Facebook or similar on iPhone, also offer a private option of equal standing. It takes only name and email, lets people hide their email address, and doesn't track them. Sign in with Apple does all that. Apps that use only their own accounts are exempt [apple-review] 4.8.
- **Should.** Name the method on the button: "Sign in with Face ID" [hig-accounts].
- **Consider.** Android's Restore Credentials: people are signed in on a new phone without doing anything [android-restore-credentials].

### Leaving

- **Must.** Let people delete their account inside the app, easy to find, without calling or writing to anyone [apple-deletion], [play-deletion].
- **Must.** Google Play also wants a web page for it, for people who no longer have the app [play-deletion].
- **Must.** Delete the data too, not just the login. Say what you have to keep, why, and how long it takes [apple-deletion].
- **Should.** Offer an export in a common format before deleting.
- **Should.** Explain what happens to a running subscription [hig-accounts].

## Permissions

Access that comes as a surprise bothers people. In a field study with 36 people, at least 80% would have stopped at least one access that their apps made, and over a third of all of them [study-wijesekera-2015].

First check whether you need one at all:

| Instead of asking for | Use |
|---|---|
| All photos | The system's photo picker, which needs no permission [android-fewer-permissions], [apple-review] 5.1.1(iii) |
| All contacts | The contact picker [android-fewer-permissions] |
| All files | The system's file picker |
| The camera, for one picture | The system camera [android-fewer-permissions] |
| Exact location, always | The location button, approximate location, or only while using the app [hig-privacy], [android-fewer-permissions] |
| Reading text messages | Code autofill ([chapter 7](07-forms-and-input.md)) |
| Notifications, at launch | Ask after the first event that's worth one ([chapter 13](13-notifications-and-system-surfaces.md)) |

Then:

- **Must.** Ask when people use the feature, not when the app starts [hig-privacy], [android-permissions].
- **Must.** On iPhone, write the exact use into the system's question: "Your location shows shops near you", not "for a better experience" [hig-privacy].
- **Should.** Give the reason in terms of what people get. In one study, people said yes 12% more often when there was a reason, even a poor one. In one app, the best reason worked 81% better than the worst [study-tan-2014], [nng-permissions].
- **Must.** Take no for an answer. Everything that doesn't need the permission keeps working [apple-review] 5.1.1, [android-permissions].
- **Should.** Explain in the feature's place what's missing, with a button to the phone's settings. Don't ask on every start. You couldn't anyway: iPhone shows its question once, and Android stops after the second no [android-permissions].

### Your own explanation before the system's question

Here the two platforms want opposite things:

| | iPhone | Android |
|---|---|---|
| Buttons on your screen | Exactly one, which leads to the system's question. Don't call it "Allow" [hig-privacy] | Always a way to say no [android-permissions] |
| A close or "Not now" button | Not allowed [hig-privacy] | Required [android-permissions] |
| If people decline there | Not possible, by design | Don't show the system's question [android-notification-design] |

**Must.** Never offer a reward, show a picture of the system's question, or point at the answer you want. Apple rejects apps for it [hig-privacy].

### Following people around

**Must.** If you combine data about people with data from other companies for advertising, iPhone apps need Apple's tracking permission first [apple-tracking]. The simple way out: don't do it.

## Asking for a rating

- **Should.** Ask after people have finished something several times. Not at the first start, not in the middle of a task, not after an error [hig-ratings].
- **Should.** Leave at least a week or two between requests [hig-ratings].
- **Must.** Use the system's prompt. Apple doesn't allow homemade ones [apple-review] 5.6.1. Google Play adds: no question of your own before it, and no button that opens it, because the prompt may not appear [android-review-prompt].
- **Must.** Never make a feature depend on a rating [apple-review] 3.2.2(x), and never pay for one.

## Common mistakes

- Five permission questions before the first screen.
- "Create an account to continue", with no hint what comes after.
- A tour that explains the tab bar.
- Sending people to the start screen after they sign in.

<!-- links: written by tools/check.py --fix -->
[android-fewer-permissions]: https://developer.android.com/privacy-and-security/minimize-permission-requests
[android-notification-design]: https://developer.android.com/design/ui/mobile/guides/home-screen/notifications
[android-passkeys-design]: https://developer.android.com/design/ui/mobile/guides/patterns/passkeys
[android-permissions]: https://developer.android.com/training/permissions/requesting
[android-restore-credentials]: https://developer.android.com/identity/sign-in/restore-credentials
[android-review-prompt]: https://developer.android.com/guide/playcore/in-app-review
[apple-deletion]: https://developer.apple.com/support/offering-account-deletion-in-your-app/
[apple-passkeys]: https://developer.apple.com/documentation/authenticationservices/supporting-passkeys
[apple-review]: https://developer.apple.com/app-store/review/guidelines/
[apple-tracking]: https://developer.apple.com/app-store/user-privacy-and-data-use/
[fido-index]: https://fidoalliance.org/passkey-index-2026/
[google-oauth]: https://developers.google.com/identity/protocols/oauth2/policies
[hig-accounts]: https://developer.apple.com/design/human-interface-guidelines/managing-accounts
[hig-help]: https://developer.apple.com/design/human-interface-guidelines/offering-help
[hig-launching]: https://developer.apple.com/design/human-interface-guidelines/launching
[hig-onboarding]: https://developer.apple.com/design/human-interface-guidelines/onboarding
[hig-privacy]: https://developer.apple.com/design/human-interface-guidelines/privacy
[hig-ratings]: https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews
[nng-login-walls]: https://www.nngroup.com/articles/login-walls/
[nng-onboarding]: https://www.nngroup.com/articles/mobile-app-onboarding/
[nng-permissions]: https://www.nngroup.com/articles/permission-requests/
[nng-tutorials]: https://www.nngroup.com/articles/mobile-tutorials/
[play-deletion]: https://support.google.com/googleplay/android-developer/answer/13327111
[rfc8252]: https://www.rfc-editor.org/rfc/rfc8252
[study-tan-2014]: https://doi.org/10.1145/2556288.2557400
[study-wijesekera-2015]: https://doi.org/10.5281/zenodo.3264701
