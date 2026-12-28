# 9. Words and languages

## The short version

- Short, plain words. The most important one first.
- Buttons say what happens. Errors say what to do.
- One word for one thing, everywhere.
- Keep all text in language files from the first day, and leave room: translations get longer.

## Writing in the app

- **Should.** Cut every word that doesn't help. In a study with 276 people, simple texts were understood just as well on a phone as on a computer, but difficult ones took longer to read [nng-reading].
- **Should.** Speak to the reader as "you". Avoid "we": it's unclear who that is, and "We couldn't load" is longer than "Can't load" [hig-writing].
- **Should.** Write "tap", not "click" [hig-writing].
- **Should.** Choose one name for each thing and keep a word list. If it's "list" on one screen, it's never "collection" on the next.
- **Should.** Capitalize the way the platform does: title style on iPhone buttons, as in "Save List" [hig-buttons], and sentence style on Android, as in "Save list" [google-writing].
- **Should.** No jokes, "Oops" or exclamation marks when something went wrong [hig-writing].
- **Should.** Use words that include everybody, and be careful with humor and idioms. They don't travel [hig-inclusion].

| Instead of | Write |
|---|---|
| OK | Delete photo |
| Are you sure? | Delete 12 photos? |
| Loading... | Loading your lists |
| Submit | Send order |
| An error has occurred | Can't save. The phone is full. Free some space and try again |
| Invalid email | Add the part after the @, like name@example.com |
| No results | Nothing found for "blue lamp". Check the spelling or remove a filter |
| Session expired | Sign in again to continue. Your draft is saved |
| Please wait | Uploading, 3 of 12 |

## Errors

Every error message answers two questions: **what happened** and **what can I do now** [nng-errors].

- **Should.** Be exact. "The file is larger than 25 MB" beats "Upload failed".
- **Should.** Don't blame people, and don't show codes without words [nng-errors]. A code in small print is fine for support.
- **Should.** Offer the fix as a button: Try again, Open settings, Free up space.
- **Must.** Say whether their work is safe.

## Ready for other languages

- **Must.** Keep no text in the code. Even with one language, this pays off with the first correction.
- **Must.** Translate whole sentences with placeholders. Never glue pieces together: word order differs.
- **Must.** Use the plural rules of your framework. Many languages have more than two forms.
- **Must.** Format dates, times, numbers and money with the system's functions, by the person's region.
- **Should.** Give translators a note and a screenshot. "Open" can be an action or a state.
- **Consider.** Let people pick the app's language apart from the phone's. Both systems offer this in their settings.

How much longer translations from English get [w3c-text-size]:

| English length | Room to plan for |
|---|---|
| Up to 10 characters | 200 to 300% |
| 11 to 20 | 180 to 200% |
| 21 to 30 | 160 to 180% |
| 31 to 50 | 140 to 160% |
| 51 to 70 | 151 to 170% |
| Over 70 | 130% |

- **Must.** Don't fix the width of buttons or the height of rows. Some scripts, such as Arabic, Bengali and Thai, are also taller than Latin letters.
- **Should.** Test with fake translations: Android's "English (XA)" makes everything longer, and "AR (XB)" turns the layout around [android-pseudolocales]. Text that stays normal isn't in your language files yet.

## Right to left

For Arabic, Hebrew, Persian and Urdu, the whole layout is mirrored.

| Mirror | Don't mirror |
|---|---|
| Layout, back arrows, the order of steps, progress bars, sliders | Numbers, phone numbers, logos, photos, pictures of real objects such as a clock |

[hig-rtl]

- **Must.** Use "start" and "end" in the layout, never "left" and "right".
- **Should.** Test it even if you don't offer such a language yet. Android can force it in the developer options [android-dev-options].

## The store page is text too

- **Should.** Translate the store listing and the screenshots. It's often the first thing people read ([chapter 20](20-release-and-after.md)).

## Common mistakes

- "Oops! Something went wrong", and nothing else.
- Three names for the same thing.
- Sentences glued together: `"You have " + n + " lists"`.
- Words inside pictures. Nobody can translate them, enlarge them or have them read aloud.
- Flags for languages. A flag stands for a country, and many languages are at home in several.
- A button that fits the English word exactly, and no other.
- Texts written by developers in the last hour, and never read by anybody else.

<!-- links: written by tools/check.py --fix -->
[android-dev-options]: https://developer.android.com/studio/debug/dev-options
[android-pseudolocales]: https://developer.android.com/guide/topics/resources/pseudolocales
[google-writing]: https://m1.material.io/style/writing.html
[hig-buttons]: https://developer.apple.com/design/human-interface-guidelines/buttons
[hig-inclusion]: https://developer.apple.com/design/human-interface-guidelines/inclusion
[hig-rtl]: https://developer.apple.com/design/human-interface-guidelines/right-to-left
[hig-writing]: https://developer.apple.com/design/human-interface-guidelines/writing
[nng-errors]: https://www.nngroup.com/articles/error-message-guidelines/
[nng-reading]: https://www.nngroup.com/articles/mobile-content/
[w3c-text-size]: https://www.w3.org/International/articles/article-text-size
