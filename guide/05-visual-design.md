# 5. Type, color and look

## The short version

- Use the system's text styles and let text grow with the person's setting.
- Name colors by their job ("surface", "danger"), never by their value. Every color has a light and a dark version.
- Text needs a contrast of 4.5:1. Color is never the only signal.
- Start from standard components. Add character with one accent color, good icons and real content.

## Text

- **Should.** Use the built-in text styles. They follow the person's text size, and they already have sensible line heights [hig-typography], [android-m3].
- **Should.** Stick to the defaults for reading text: 17 pt on iPhone, 16 sp on Android.
- **Should.** Go no smaller than 11 pt on iPhone [hig-typography]. On Android, keep body text at 12 sp or more [android-accessibility-design].
- **Must.** Set text sizes in sp on Android, not dp. Text in dp ignores the person's setting [android-accessibility-design].
- **Should.** Avoid Ultralight, Thin and Light weights at normal sizes [hig-typography].
- **Consider.** One typeface for everything, with two or three weights. The system font is a good choice and costs nothing to load.

The styles you'll use most, as size and line height:

| Job | iPhone | Android |
|---|---|---|
| Screen title, large | Large Title 34/41 | Headline medium 28/36 |
| Section title | Title 3 20/25, or Headline 17/22 semibold | Title large 22/28 or medium 16/24 |
| Reading text | Body 17/22 | Body large 16/24 |
| Supporting text | Subhead 15/20 or Footnote 13/18 | Body medium 14/20 or small 12/16 |
| Button and tab labels | Body or the component's own style | Label large 14/20 or medium 12/16 |

**The test:** set the largest text size, including the accessibility sizes. Nothing may be cut off, overlap or need sideways scrolling. Rows grow taller, and side-by-side items move below each other. Apple asks for text that can grow to at least 200% [hig-accessibility].

## Color

Give each color a job. These cover most apps:

| Role | For |
|---|---|
| Background, surface | The page, and the areas that sit on it |
| Text, secondary text | Content, and details |
| Accent, text on accent | What people can tap, and the label on it |
| Line, outline | Thin separators, and borders that people need to see |
| Danger, success, warning | Status, always together with an icon or words |

A ready-made set with checked contrast is in [design-tokens.json](../templates/design-tokens.json). It uses the open format for design tokens, so other tools can read it [design-tokens].

- **Must.** Text reaches 4.5:1 against its background. Large or bold text needs 3:1, and so do icons and other graphics people need to understand [hig-accessibility], [android-core-quality].
- **Should.** Aim for 7:1 where text is small [hig-dark-mode].
- **Should.** Use the accent color for things people can tap, and sparingly. When everything has it, nothing stands out [hig-branding].
- **Must.** Never let color alone carry meaning [hig-accessibility]. About 1 in 12 men has some form of color blindness [nei-color]. Add a word, an icon or a shape.
- **Should.** Don't write system color values into your code. They change between versions and settings [hig-color].
- **Consider.** On Android 12 and later, take the color scheme from the person's wallpaper, with your own scheme as the fallback [android-themes]. Skip it if your brand color matters.

Check a pair of colors with `python tools/contrast.py "#1A1C1E" "#FFFFFF"`.

## Light and dark

- **Should.** Support both from the first screen on. Adding dark mode later means touching every screen again.
- **Should.** Follow the phone's setting by default. In a survey of 115 people, about a third used dark, a third light and a third switched between them [nng-dark-mode-users].
- An extra switch inside the app is where the platforms disagree: Apple advises against it [hig-dark-mode], and Android offers it as a normal setting with "system default" as the recommended choice [android-themes]. **Consider** leaving it out at first. Add System / Light / Dark if people read in your app for a long time.
- **Should.** Don't just invert. Use dim backgrounds and brighter text, and darken images with a white background a little [hig-dark-mode].
- **Should.** Test dark mode together with increased contrast and reduced transparency [hig-dark-mode].

What dark mode doesn't do: it isn't easier to read. People with normal eyesight read better in light mode, most of all with small text [study-piepenbrock-2013], [nng-dark-mode]. It saves little battery at normal brightness: 3 to 9% of the phone's power at 30 to 50% brightness, and 39 to 47% only at full brightness, on OLED screens [study-dash-2021], [purdue-dark-mode].

## Icons and pictures

- **Should.** Put a visible label next to an icon. Very few icons are understood by everyone [nng-icons].
- The five-second rule: if you can't think of an icon for something within five seconds, a picture won't explain it. Use a word [nng-icons].
- **Should.** Use the platform's own icon set, one style throughout. A set of your own is fine if every icon is easy to recognize, matches the others and stays clear when it's small. For common actions such as sharing, keep the symbol that people know from that platform [apple-brand-talk].
- **Should.** Don't put text inside images. It can't be enlarged, translated or read aloud. A fifth of shopping apps show image text that's too hard to read [baymard-apps].
- **Should.** Reserve the space for a picture before it loads, so that nothing jumps.
- **Should.** Look at your pictures on several real phones. What's sharp on your computer can be blurred, stretched or cropped there [hig-images].

### The app icon

| | iPhone | Android |
|---|---|---|
| Shape | Square layers, unmasked. The system cuts the corners [hig-app-icons] | Two layers of 108 x 108 dp, with the logo inside the middle 66 dp [android-adaptive-icons] |
| Variants | Default, dark, clear and tinted | Add a one-color layer, so that themed icons work |
| Avoid | Words, photos, copies of interface elements | A logo that touches the outer 18 dp: it may be cut off |

- **Should.** One simple shape that you recognize at the size of a fingernail.

## Each system's current look

**iPhone: Liquid Glass.** Bars and controls float above the content as a translucent layer.

- **Should.** Take it from the standard components, and remove custom backgrounds behind bars [apple-liquid-glass].
- **Should.** Keep it to bars and controls. Content doesn't get glass, and glass never sits on glass [hig-materials].
- **Should.** Test over your real content. Reviewers found text on glass hard to read over busy pictures, and controls smaller and more crowded than before [nng-liquid-glass].

**Android: Material 3 Expressive.** Bolder shapes, sizes and colors.

- Google tested it in 46 studies with over 18,000 people. Key actions were found up to four times faster when they were larger and stood out [google-expressive]. It's Google's own research on its own design.
- The same research shows the limit: designs that dropped labels or replaced a familiar list got worse [google-expressive].

**One app, two systems.** Share the content, structure, colors and icons. Leave these to each platform: navigation bars, back, switches, date pickers, sheets, share menu, text selection and haptics. The full list is in [ios-vs-android.md](../reference/ios-vs-android.md).

## Your own character

- **Should.** Show it through the accent color, the writing, the pictures and one or two special moments.
- **Should.** Don't put the logo on every screen, and don't make the launch screen an advertisement [hig-branding].
- **Should.** A shape from the logo may appear in the interface if it does a job there, such as marking where people are. How to do that in the bottom bar: [chapter 3](03-navigation.md#a-bar-with-character).
- **Should.** Don't redraw standard controls. People know how those work, and homemade ones can make an app look dated [apple-brand-talk].

### Choosing between designs

- **Should.** Compare versions that work, on the app's real screens. A drawing doesn't show what gets annoying at the tenth tap.
- **Should.** Put today's version next to the new ones. Sometimes it wins.
- **Should.** Show each one in light and dark, and over the busiest screen, not only the prettiest.
- **Should.** Try them on a phone, in the hand.
- **Should.** Write down the price of each one, and which you'd take. Three to five are enough.
- **Consider.** A small web page with real screenshots behind working parts. It's quick to make and opens on any phone. Build only the winner into the app.

## Signs of a careless app

A checklist for a look at screenshots, adapted from Expo's list of tells [expo-native-slop]:

- [ ] Every row and section sits in its own rounded card with a shadow
- [ ] Gray outlines around everything
- [ ] The same 16 of padding everywhere, so nothing belongs together
- [ ] Emoji used as icons
- [ ] A large purple gradient with a greeting, and the task below the fold
- [ ] A homemade floating pill instead of the platform's bar, only because others have one ([when it makes sense](03-navigation.md#floating-bars))
- [ ] A homemade title bar that lost the back swipe
- [ ] Items that slide in one after another, on every visit
- [ ] "No items yet" flashing up while the list is still loading
- [ ] iPhone switches on Android, or a floating round button on iPhone
- [ ] White boxes in dark mode
- [ ] A button hidden behind the keyboard

<!-- links: written by tools/check.py --fix -->
[android-accessibility-design]: https://developer.android.com/design/ui/mobile/guides/foundations/accessibility
[android-adaptive-icons]: https://developer.android.com/develop/ui/compose/system/icon_design_adaptive
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[android-m3]: https://developer.android.com/develop/ui/compose/designsystems/material3
[android-themes]: https://developer.android.com/design/ui/mobile/guides/styles/themes
[apple-brand-talk]: https://developer.apple.com/videos/play/wwdc2026/251/
[apple-liquid-glass]: https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass
[baymard-apps]: https://baymard.com/research-articles/mobile-app-ux-trends
[design-tokens]: https://www.designtokens.org/tr/2025.10/format/
[expo-native-slop]: https://github.com/expo/skills/blob/main/plugins/expo/skills/expo-design-system/references/native-slop.md
[google-expressive]: https://design.google/library/expressive-material-design-google-research
[hig-accessibility]: https://developer.apple.com/design/human-interface-guidelines/accessibility
[hig-app-icons]: https://developer.apple.com/design/human-interface-guidelines/app-icons
[hig-branding]: https://developer.apple.com/design/human-interface-guidelines/branding
[hig-color]: https://developer.apple.com/design/human-interface-guidelines/color
[hig-dark-mode]: https://developer.apple.com/design/human-interface-guidelines/dark-mode
[hig-images]: https://developer.apple.com/design/human-interface-guidelines/images
[hig-materials]: https://developer.apple.com/design/human-interface-guidelines/materials
[hig-typography]: https://developer.apple.com/design/human-interface-guidelines/typography
[nei-color]: https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/color-blindness
[nng-dark-mode]: https://www.nngroup.com/articles/dark-mode/
[nng-dark-mode-users]: https://www.nngroup.com/articles/dark-mode-users-issues/
[nng-icons]: https://www.nngroup.com/articles/icon-usability/
[nng-liquid-glass]: https://www.nngroup.com/articles/liquid-glass/
[purdue-dark-mode]: https://www.purdue.edu/newsroom/releases/2021/Q3/dark-mode-may-not-save-your-phones-battery-life-as-much-as-you-think,-but-there-are-a-few-silver-linings.html
[study-dash-2021]: https://doi.org/10.1145/3458864.3467682
[study-piepenbrock-2013]: https://doi.org/10.1080/00140139.2013.790485
