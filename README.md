# Mobile app handbook

How a good app for iPhone and Android looks and behaves, and how to build, test and release one. Made to be reused: open it at the start of every new app, and add to it whenever an app teaches us something.

It rests on about 300 sources: Apple's and Google's own guidelines, the store rules, usability studies, academic papers, and security and accessibility standards. Claims link to where they come from.

## Start here

| You want to | Open |
|---|---|
| Start a new app | [checklists/new-app.md](checklists/new-app.md), then [templates/app-brief.md](templates/app-brief.md) |
| Design or build a screen | [templates/screen-spec.md](templates/screen-spec.md) before, [checklists/screen.md](checklists/screen.md) after |
| Find out how something should behave | The [guide](#the-guide) below |
| Try to break the app | [checklists/behavior.md](checklists/behavior.md) |
| Release it | [checklists/release.md](checklists/release.md) and [reference/deadlines.md](reference/deadlines.md) |
| Look up a size or a limit | [reference/numbers.md](reference/numbers.md) |
| Choose a framework, or arrange the code | [reference/frameworks.md](reference/frameworks.md) |

## Ten rules

If you read nothing else:

1. **Do one job well.** People reach it within the first minute, without a tour or an account.
2. **React to every tap** within a tenth of a second, and show a sign for every longer wait.
3. **Never lose anything.** What people typed survives a call, a crash and an update, and they come back to the exact place.
4. **Work without a connection**, or say plainly what doesn't.
5. **Use the platform's own** navigation, back gesture and controls.
6. **Fit every window, text size and language**, in light and dark.
7. **Make targets large**, and offer something visible for everything a gesture does.
8. **Ask only when the reason is obvious**, for permissions, data, money and ratings. Take no for an answer.
9. **Undo beats "Are you sure?"**, and errors say what to do next.
10. **Measure on a slow, real phone.** Crashes, hidden costs and privacy surprises cost the most trust.

## The guide

Each chapter opens with the short version. The rest is detail for when you need it.

| | Chapter | About |
|---|---|---|
| 1 | [What a good app is](guide/01-principles.md) | Principles, what people complain about, the way from idea to release |
| 2 | [Decide before you build](guide/02-plan.md) | App or website, accounts, which phones, what it costs |
| 3 | [Finding your way around](guide/03-navigation.md) | Tabs, back, sheets, search, links |
| 4 | [Layout, screens and fingers](guide/04-layout-and-touch.md) | Window sizes, foldables, safe areas, targets |
| 5 | [Type, color and look](guide/05-visual-design.md) | Text sizes, contrast, dark mode, icons, signs of a careless app |
| 6 | [Buttons, lists and other parts](guide/06-components.md) | Which part for which job |
| 7 | [Forms and typing](guide/07-forms-and-input.md) | Keyboards, autofill, checking, errors |
| 8 | [Motion, vibration and sound](guide/08-motion-haptics-sound.md) | How long, when, and when not |
| 9 | [Words and languages](guide/09-writing-and-languages.md) | Buttons, errors, translation, right to left |
| 10 | [First run, accounts and permissions](guide/10-first-run-accounts-permissions.md) | The first minute, signing in, asking, ratings |
| 11 | [How the app behaves](guide/11-behavior.md) | Waiting, every state of a screen, coming back, undo |
| 12 | [Working offline and syncing](guide/12-offline-and-sync.md) | Local data, conflicts, sync without a server |
| 13 | [Notifications, widgets and more](guide/13-notifications-and-system-surfaces.md) | What's worth a notification, live status, shortcuts |
| 14 | [Speed, battery and size](guide/14-performance.md) | Limits, starting fast, smooth lists |
| 15 | [An app for everybody](guide/15-accessibility.md) | Screen readers, large text, the ten-minute test, the law |
| 16 | [Security and privacy](guide/16-security-and-privacy.md) | Secrets, sign-in, what the stores want to know |
| 17 | [Features that use AI](guide/17-ai-features.md) | When, how, and the store rules |
| 18 | [Money](guide/18-money.md) | What goes through the store, fees, the page where people buy |
| 19 | [Testing](guide/19-testing.md) | Which tests, which phones |
| 20 | [Release, and what comes after](guide/20-release-and-after.md) | Timeline, rejections, slow release, "Please update" |
| 21 | [Settings and detail pages](guide/21-settings-and-detail-pages.md) | Two screens that fill up by themselves, and how to keep them calm |

## Everything else

| Folder | What's in it |
|---|---|
| [checklists/](checklists/) | [New app](checklists/new-app.md), [screen](checklists/screen.md), [behavior](checklists/behavior.md), [accessibility](checklists/accessibility.md), [release](checklists/release.md) |
| [templates/](templates/) | [App brief](templates/app-brief.md), [screen spec](templates/screen-spec.md) with [an example](templates/screen-spec-example.md), [data inventory](templates/data-inventory.md), [privacy policy](templates/privacy-policy.md), [store listing](templates/store-listing.md), [usability test](templates/usability-test.md), [colors and sizes](templates/design-tokens.json) |
| [reference/](reference/) | [Numbers](reference/numbers.md), [deadlines](reference/deadlines.md), [iPhone and Android compared](reference/ios-vs-android.md), [frameworks](reference/frameworks.md), [skills for coding assistants](reference/skills.md), [all sources](reference/sources.md) |
| [tools/](tools/) | `check.py` checks links, sources and dates. `contrast.py` checks colors |

## How to read a rule

- **Must**: a store, an operating system or a law enforces it, or people lose data or are shut out without it.
- **Should**: the normal way, from the platforms' guidelines, studies or solid practice. Do it unless you have a reason not to.
- **Consider**: a judgment call.

Names in square brackets, like [hig-tab-bars], lead to the source. [sources.md](reference/sources.md) says what kind of source each one is, and when it was last checked. A rule without a name in brackets is our own judgment.

Where sources disagree, the text says so.

## Using it in a project

**By hand:** copy the checklists and templates you need into the project, and fill them in there. Don't edit them here for one app.

**With a coding assistant that knows skills:** the repository is one. Clone it into the assistant's skills folder, under the name `mobile-app-handbook`. [SKILL.md](SKILL.md) tells the assistant which page to open for which task.

**With any other assistant:** point it to [SKILL.md](SKILL.md).

## Keeping it current

```
python tools/check.py            links, sources, deadlines within the next 120 days
python tools/check.py --links    also opens every web address
python tools/contrast.py         contrast of the color set
```

Good moments: before each release, in April and August when the stores raise their minimums, and in September when new systems come out. How to change something is in [AGENTS.md](AGENTS.md), and what has changed is in [CHANGELOG.md](CHANGELOG.md).

This handbook isn't legal advice, and it isn't a tutorial for any framework.

## License

- **The handbook**, meaning everything outside [tools/](tools/): [CC BY 4.0](LICENSE). Share it, change it and use it in paid work too, as long as you name sneho31, link to this repository and the license, and say what you changed.
- **The scripts** in [tools/](tools/): [MIT](tools/LICENSE).

The pages we link to belong to their owners.

<!-- links: written by tools/check.py --fix -->
[hig-tab-bars]: https://developer.apple.com/design/human-interface-guidelines/tab-bars
