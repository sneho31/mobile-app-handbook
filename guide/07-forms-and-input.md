# 7. Forms and typing

## The short version

- Ask for less. Every field you remove is an improvement.
- Let the phone fill things in: saved passwords, addresses, codes, the camera.
- One column, labels above the fields, the right keyboard for each.
- Check a field when people leave it. Never throw away what they typed.

## Before you add a field

Ask these, in this order:

1. Do we need it to finish *this* task? If not, leave it out.
2. Can we know it already, from the system or an earlier answer?
3. Can people pick instead of type [hig-entering-data]?
4. Can the camera or the clipboard do it?
5. Is there a good default for most people [nng-input]?

## Layout

- **Should.** One column. Labels sit above the field and stay visible while typing. Text inside the field isn't a label, because it disappears [baymard-labels].
- **Should.** Say what's required *before* people type, such as the rules for a password [nng-forms].
- **Should.** Mark what's optional, and keep those few [nng-forms].
- **Should.** Group related fields. In a longer form, show how far along people are [nng-forms].
- **Should.** One field for a full name, one for a phone number. Don't split them [baymard-fields].
- **Should.** Make a field about as long as its answer: short for a postal code, wide for a street [hig-text-fields].
- **Must.** Keep the current field and the button to continue visible above the keyboard.

## The right keyboard, and autofill

Keys on the number keyboard are about five times as large as the number keys on the letter keyboard [baymard-keyboards].

| Field | Keyboard | Autocorrect, capitals | iPhone content type | Android content type |
|---|---|---|---|---|
| Email | Email | Both off | `emailAddress`, or `username` to sign in | `EmailAddress`, plus `Username` to sign in |
| Password, existing | Password | Both off | `password` | `Password` |
| Password, new | Password | Both off | `newPassword` | `NewPassword` |
| Code from a message | Number | Both off | `oneTimeCode` | `SmsOtpCode` |
| Phone | Phone | Both off | `telephoneNumber` | `PhoneNumber` |
| Full name | Text | Correct off, capitals for words | `name` | `PersonFullName` |
| Street address | Text | Correct off, capitals for words | `fullStreetAddress` | `AddressStreet` |
| Postal code | Text or number, by country | Correct off | `postalCode` | `PostalCode` |
| Amount | Decimal | Off | | |

Sources: [apple-content-types], [android-content-types], [baymard-keyboards]

- **Should.** Set the content type on every field that has one. It makes saved passwords, addresses and codes appear above the keyboard [android-autofill].
- **Should.** Turn off autocorrect for names, addresses and email [baymard-keyboards].
- **Should.** Label the return key for what it does: Next, Search, Done [hig-keyboards]. Next jumps to the next field.
- **Should.** Show a small button inside the field that clears it [hig-text-fields].
- **Must.** Allow pasting and password managers in every field [w3c-mobile].
- **Should.** Never fill in a password yourself [hig-entering-data]. Offer a button to show it.

## Be generous

- **Should.** Accept any way of writing a phone number, card number or date, and tidy it up yourself. In a test on computers, 89% of people ignored the example shown for a phone number [baymard-fields].
- **Should.** Trim spaces at both ends. Phones add one after autofill.
- **Should.** Accept a decimal comma where people use one.
- **Should.** Don't ask for the same thing twice in one task [w3c-mobile].

## Checking

| Moment | What to do |
|---|---|
| While typing for the first time | Nothing. An error before people are done is annoying [baymard-validation] |
| When leaving the field | Check it, and show the error under the field [baymard-validation] |
| While fixing an error | Check on every key, and remove the error as soon as it's right [baymard-validation] |
| When sending | Check everything again. Go to the first error and put the cursor there |

About a third of the sites Baymard tested check nothing until the form is sent [baymard-validation].

- **Should.** Write the error next to its field, in plain words, with the way to fix it. Don't rely on red alone [nng-errors].
- **Must.** Keep everything people typed when sending fails.
- **Must.** Check again on the server. The app's check is a courtesy, not protection.

## Sending

- **Should.** Show progress in the button, and ignore a second tap.
- **Must.** Give each payment or order a unique key, so that a retry can't create it twice ([chapter 12](12-offline-and-sync.md)).
- **Should.** Save longer forms as a draft while people type.

## Codes by text message

- **Should.** Let the phone read the code and fill it in.
- **Must.** On Android, use the SMS Retriever or the User Consent API. Once your app targets Android 17, reading the message yourself no longer works: messages with a code reach the app three hours late [android-17], [android-sms-retriever].
- **Should.** Keep the entry screen open when people switch to their messages and come back.

## Common mistakes

- A wheel to pick a birth year, starting at this year.
- "Invalid input".
- Emptying the form after an error.
- Asking for a password twice instead of offering to show it.
- A form that can't be filled in with one hand because the button hides behind the keyboard.

<!-- links: written by tools/check.py --fix -->
[android-17]: https://developer.android.com/about/versions/17/behavior-changes-17
[android-autofill]: https://developer.android.com/develop/ui/compose/text/autofill
[android-content-types]: https://developer.android.com/reference/kotlin/androidx/compose/ui/autofill/ContentType
[android-sms-retriever]: https://developers.google.com/identity/sms-retriever/overview
[apple-content-types]: https://developer.apple.com/documentation/uikit/uitextcontenttype
[baymard-fields]: https://baymard.com/blog/input-fields
[baymard-keyboards]: https://baymard.com/blog/mobile-touch-keyboards
[baymard-labels]: https://baymard.com/blog/mobile-form-usability-label-position
[baymard-validation]: https://baymard.com/blog/inline-form-validation
[hig-entering-data]: https://developer.apple.com/design/human-interface-guidelines/entering-data
[hig-keyboards]: https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards
[hig-text-fields]: https://developer.apple.com/design/human-interface-guidelines/text-fields
[nng-errors]: https://www.nngroup.com/articles/error-message-guidelines/
[nng-forms]: https://www.nngroup.com/articles/4-principles-reduce-cognitive-load/
[nng-input]: https://www.nngroup.com/articles/mobile-input-checklist/
[w3c-mobile]: https://www.w3.org/TR/wcag2mobile-22/
