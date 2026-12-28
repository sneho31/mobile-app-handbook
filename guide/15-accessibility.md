# 15. An app for everybody

## The short version

- This isn't a special case. In a survey of phones in the Netherlands, half of iPhone users and almost three quarters of Android users had at least one accessibility setting switched on [appt-stats].
- Name every control, let text grow, keep contrast high, make targets large, and offer a tap for every gesture.
- Standard components do most of it for you. Homemade ones do none of it.
- Test with the screen reader and the largest text on every new screen. It takes ten minutes.

## Who it's for

People who are blind, who can't tell red from green, or who need reading glasses. People with a tremor or one free hand. People in sunlight, on a noisy train, with a baby on the arm, or reading a second language. Over a fifth of people in the same survey use larger text [appt-stats].

## What to do

### Seeing

- **Must.** Let text follow the phone's text size, up to at least 200% [hig-accessibility].
- **Must.** Contrast of 4.5:1 for text, and 3:1 for large text, icons and borders that matter [hig-accessibility], [w3c-wcag] 1.4.3, 1.4.11.
- **Must.** Don't use color as the only sign [w3c-wcag] 1.4.1.
- **Should.** Test bold text, increased contrast and reduced transparency.

### Hearing

- **Must.** Captions for videos with speech. Nothing important by sound alone [hig-accessibility].

### Moving

- **Must.** Targets of at least 44 pt or 48 dp ([chapter 4](04-layout-and-touch.md)). The minimum in WCAG 2.2 is far smaller: 24 x 24 [w3c-wcag] 2.5.8.
- **Must.** A single tap as an alternative to every swipe, drag, pinch and shake [w3c-mobile].
- **Must.** Act when the finger lifts, not when it lands, so that people can slide away to cancel [w3c-mobile].
- **Must.** Work with a keyboard and with switch control. Everything can be reached, and it's visible where you are.
- **Must.** Work in portrait and landscape [w3c-wcag] 1.3.4. Some people have their phone fixed in one position, for example on a wheelchair.

### Understanding

- **Should.** Plain words, the same names and places everywhere.
- **Must.** No time limits, or a way to extend them [w3c-mobile].
- **Must.** Allow pasting and password managers when signing in [w3c-mobile].
- **Must.** Let people check, correct or take back anything legal or financial [w3c-mobile].

## Screen readers

VoiceOver on iPhone and TalkBack on Android read out what's under the finger, and people move from one item to the next. Each item needs:

| | Example |
|---|---|
| **A name.** What it is, not what it looks like | "Add to list", not "plus" |
| **A role.** The system adds it for standard controls | "Button" |
| **A state or value** | "Selected", "3 of 5 stars" |

- **Must.** Give every icon button a name. In a study of 10,408 Android apps, over 77% had picture buttons without one [study-chen-2020].
- **Must.** Begin the spoken name with the visible label. Otherwise people who control the phone by voice can't activate it [w3c-mobile].
- **Should.** Leave the role out of the name. "Delete button" is read as "Delete button, button" [android-accessibility-apps].
- **Should.** Give the same kind of button different names in a list: "Remove Dune", "Remove Emma" [android-accessibility-apps].
- **Should.** Describe pictures that tell something, and hide those that only decorate [hig-voiceover].
- **Should.** Mark headings, so that people can jump between them [hig-voiceover].
- **Should.** Group what belongs together. A card with title, year and rating is one stop, not three [hig-voiceover].
- **Must.** Give each screen its own title [w3c-mobile].
- **Must.** Announce what changes without a tap: "3 results", "Saved", an error [hig-voiceover], [w3c-mobile].
- **Should.** Offer swipe actions as custom actions too.

## Ten-minute test

Do this on a real phone for each new screen.

1. Turn on the screen reader and close your eyes. Finish the screen's main task.
2. Set the largest text size. Is anything cut off or covered?
3. Turn on grayscale. Is everything still clear?
4. Turn on reduced motion. Is anything still flying around?
5. Use only a keyboard, or switch control.
6. Hold the phone at arm's length in bright light.

Then run the automatic checks: Accessibility Scanner on Android [android-accessibility-testing], and Accessibility Inspector in Xcode. They find missing names and weak contrast. They can't tell whether a name makes sense.

The full list is in the [accessibility checklist](../checklists/accessibility.md).

## The law

This is a summary, not legal advice.

- **European Union.** Since 28 June 2025, many services for consumers must be accessible: online shops, banking, e-books, passenger transport, phone and video services [eu-accessibility-act]. Companies with fewer than 10 people *and* no more than 2 million euros a year are exempt for services, but not for products they make [ccpc-microenterprises].
- **Which standard?** EN 301 549. The version in force refers to WCAG 2.1. A new one, based on WCAG 2.2, was adopted in August 2026, but didn't have legal effect yet in September 2026 [en301549-status].
- **Elsewhere**, public services and larger companies often have similar duties. WCAG 2.2 at level AA is a safe target everywhere.

W3C has written down what WCAG means for apps. It's still a draft and doesn't bind anyone, but it's the clearest text on the subject [w3c-mobile].

## Common mistakes

- "We'll do accessibility at the end." Then it means rebuilding.
- A screen that works with large text only if you never open the keyboard.
- Pop-ups that the screen reader doesn't notice, so that it keeps reading the page behind.
- A second "accessible version". Make the one version work.

<!-- links: written by tools/check.py --fix -->
[android-accessibility-apps]: https://developer.android.com/guide/topics/ui/accessibility/apps
[android-accessibility-testing]: https://developer.android.com/guide/topics/ui/accessibility/testing
[appt-stats]: https://appt.org/en/stats
[ccpc-microenterprises]: https://www.ccpc.ie/business/enforcement/accessibility/european-accessibility-act-guidelines-for-microenterprises/
[en301549-status]: https://www.sitebrunch.com/en/facts/en-301-549
[eu-accessibility-act]: https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/european-accessibility-act-eaa_en
[hig-accessibility]: https://developer.apple.com/design/human-interface-guidelines/accessibility
[hig-voiceover]: https://developer.apple.com/design/human-interface-guidelines/voiceover
[study-chen-2020]: https://doi.org/10.1145/3377811.3380327
[w3c-mobile]: https://www.w3.org/TR/wcag2mobile-22/
[w3c-wcag]: https://www.w3.org/TR/WCAG22/
