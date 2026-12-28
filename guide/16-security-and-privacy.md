# 16. Security and privacy

## The short version

- Collect nothing you don't need. What you don't have can't leak.
- Anyone can open your app and read what's inside. Never put a secret in it.
- The server decides what's allowed. The app only asks.
- Say honestly what you do with data: in the app, in the policy, and in both stores' forms. All three have to match.

## Secrets

- **Must.** Keep passwords, tokens and keys in the Keychain (iPhone) or protected by the Keystore (Android). Never in settings, files or logs [owasp-masvs], [hig-privacy].
- **Must.** Put no API keys for paid or powerful services into the app or the repository. Let your own server make the call [google-api-keys].
- **Should.** If a key has to be in the app, such as one for maps, restrict it to your app and to that one service, and watch the usage [google-api-keys].
- **Must.** Keep the signing keys and store passwords out of the repository, with a backup in a password manager ([chapter 20](20-release-and-after.md)).

## Signing in

- **Must.** Use OAuth through the system browser, with PKCE. The app has no client secret, because it can't keep one [rfc8252].
- **Must.** Never ask for someone's password for another service [rfc9700].
- **Should.** Use short-lived access tokens, and replace the refresh token each time it's used [rfc9700].
- **Must.** Put no tokens in web addresses [rfc9700].
- **Should.** Ask for the smallest access, at the moment it's needed [google-oauth].
- **Should.** Ask again, by face, fingerprint or code, before something sensitive: money, a new password, an export [owasp-masvs], [android-security].

## Connections

- **Must.** Encrypt everything (HTTPS), without exceptions [android-core-quality], [owasp-masvs].
- **Must.** Never switch off certificate checks, not even "just for testing". Such code finds its way into releases.
- **Consider.** Pinning your own server's certificate, for apps with a high risk [owasp-masvs]. Plan for the day the certificate changes, or you lock everybody out.

## Whatever comes from outside

Links, files, scanned codes, shared text, push messages and server answers are all outside input.

- **Must.** Check it before you use it [owasp-masvs].
- **Must.** A link never deletes, pays or reveals anything by itself. Open the screen and let the person decide [apple-universal-links].
- **Must.** On Android, declare for each part of the app whether others may start it, and open up only what you must [android-core-quality].
- **Must.** Show only your own pages in a web view with access to app functions. Open everything else in the browser [owasp-masvs].

## On the screen and in the background

- **Should.** Hide sensitive screens in the app switcher, and mask them in notifications.
- **Must.** Write no names, addresses, tokens or messages into logs [android-core-quality].
- **Must.** Use no permanent hardware numbers to recognize a phone [android-core-quality].
- **Should.** Mark copied passwords and codes as sensitive, so that the system doesn't show them.

## The standard, in plain words

OWASP's MASVS is the common checklist for app security. Its groups [owasp-masvs]:

| Group | Asks |
|---|---|
| Storage | Is sensitive data stored safely, and does none leak through backups, logs or screenshots? |
| Cryptography | Do you use current methods from the platform, not your own? |
| Sign-in | Is it done right, and are sensitive actions protected twice? |
| Network | Is all traffic encrypted? |
| Platform | Are web views, links and other apps kept at a distance? |
| Code | Is everything up to date, input checked, and can you make people update? |
| Resilience | For apps at risk: is it hard to modify? This part is optional |
| Privacy | Do you take little, explain it, and let people decide? |

## Privacy, step by step

1. **Fill in the [data inventory](../templates/data-inventory.md).** One row for each piece of data: what, why, where, how long, who else sees it. Include what your libraries collect.
2. **Cross things out.** Every row you remove saves work in all the steps below.
3. **Write the [privacy policy](../templates/privacy-policy.md) from it.**
4. **Fill in the stores' forms from it.**
5. **Do it again** whenever you add a library or a feature.

### What the stores want

| | Apple | Google Play |
|---|---|---|
| Privacy policy | A link in the store *and* in the app [apple-review] 5.1.1(i) | The same, even if you collect nothing. A public page, not a PDF [play-user-data] |
| Data form | Privacy labels [apple-privacy-details] | Data safety form [play-data-safety] |
| What counts as "collected" | It leaves the phone, and is kept longer than needed to answer the request [apple-privacy-details] | It leaves the phone. Not if it's end-to-end encrypted [play-data-safety] |
| Libraries inside your app | Count as yours [apple-privacy-details] | Count as yours [play-data-safety] |
| Consent | Needed even for anonymous usage data [apple-review] 5.1.1(ii) | A clear notice and a yes in the app, before collecting something people don't expect [play-user-data] |
| Deleting the account | In the app [apple-deletion] | In the app and on the web [play-deletion] |

Also:

- **Must.** Say so and ask before you send personal data to another company's AI service [apple-review] 5.1.2(i).
- **Must.** On iPhone, name an approved reason for certain system functions, also for those that your libraries use [apple-required-reasons].
- **Must.** Get a yes before you record someone, and show clearly that recording is on. This includes recording the screen or what people tap [apple-review] 2.5.14.
- **Must.** Follow the special rules for children: no advertising IDs and only approved ad networks on Google Play [play-families], and in the US the updated children's privacy rule since 22 April 2026 [us-coppa].
- **Must.** Check the age rules that some countries and US states now have. They change often: see [deadlines.md](../reference/deadlines.md). Both stores can tell an app which age group a person belongs to [apple-age], [android-age-signals]. On Google Play, you may use that only to show fitting content and to follow the law, never for advertising or statistics [android-age-signals].

### If people can post something

Comments, pictures, names, messages: as soon as others can see it, both stores want this [apple-review] 1.2, [play-ugc]:

- **Must.** Terms that people accept before they post, and that say what isn't allowed.
- **Must.** A way to report a post or a person, inside the app, and somebody who acts on reports.
- **Must.** A way to block a person.
- **Must.** A filter that keeps the worst out.
- **Must.** An address where people reach you.

For a small app, leaving this out saves more work than almost anything else.

### Be fair

A study of 200 popular apps in Japan found nearly four manipulative designs per app on average [study-dark-patterns-2023]. Not in yours:

- "No" is as easy to find and as large as "Yes".
- Nothing is ticked in advance.
- Canceling takes as many steps as signing up.
- No guilt: "No, I don't want to save money."

Privacy laws such as the GDPR ask for more than the stores do. If you keep personal data on a server, get advice for the countries you serve.

## Common mistakes

- An analytics library that nobody remembers adding.
- "We take your privacy seriously" and nothing concrete after it.
- Hiding a paid feature with a check inside the app only.
- A test server's address with a password, still in the release.

<!-- links: written by tools/check.py --fix -->
[android-age-signals]: https://developer.android.com/google/play/age-signals/overview
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[android-security]: https://developer.android.com/privacy-and-security/security-best-practices
[apple-age]: https://developer.apple.com/support/age-assurance/
[apple-deletion]: https://developer.apple.com/support/offering-account-deletion-in-your-app/
[apple-privacy-details]: https://developer.apple.com/app-store/app-privacy-details/
[apple-required-reasons]: https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api
[apple-review]: https://developer.apple.com/app-store/review/guidelines/
[apple-universal-links]: https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app
[google-api-keys]: https://docs.cloud.google.com/docs/authentication/api-keys-best-practices
[google-oauth]: https://developers.google.com/identity/protocols/oauth2/policies
[hig-privacy]: https://developer.apple.com/design/human-interface-guidelines/privacy
[owasp-masvs]: https://mas.owasp.org/MASVS/
[play-data-safety]: https://support.google.com/googleplay/android-developer/answer/10787469
[play-deletion]: https://support.google.com/googleplay/android-developer/answer/13327111
[play-families]: https://support.google.com/googleplay/android-developer/answer/9893335
[play-ugc]: https://support.google.com/googleplay/android-developer/answer/9876937
[play-user-data]: https://support.google.com/googleplay/android-developer/answer/10144311
[rfc8252]: https://www.rfc-editor.org/rfc/rfc8252
[rfc9700]: https://www.rfc-editor.org/rfc/rfc9700
[study-dark-patterns-2023]: https://doi.org/10.1145/3544548.3580942
[us-coppa]: https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule
