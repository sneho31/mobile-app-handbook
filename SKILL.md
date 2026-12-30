---
name: mobile-app-handbook
description: How mobile apps for iPhone and Android should look and behave, with sources, checklists and templates. Use when planning, designing, building, reviewing, testing or releasing a mobile app in any framework (Flutter, React Native, Expo, Kotlin, Swift), for questions about screens, navigation, forms, touch targets, offline use and sync, notifications, permissions, sign-in, accessibility, performance, privacy, payments, store rules and store deadlines.
---

# Mobile app handbook

Open only what the task needs: usually this page and one or two others. Each chapter starts with its short version. Read on only if you need the detail.

## Which page

| Task | Read |
|---|---|
| Start a new app, decide what to build | [guide/02-plan.md](guide/02-plan.md), [checklists/new-app.md](checklists/new-app.md), [templates/app-brief.md](templates/app-brief.md) |
| Choose a framework or a library, arrange the code | [reference/frameworks.md](reference/frameworks.md) |
| Plan a screen | [templates/screen-spec.md](templates/screen-spec.md), [an example](templates/screen-spec-example.md), [guide/11-behavior.md](guide/11-behavior.md) |
| Tabs, a bar with character, floating bars, a tall header that folds, back, sheets, search, deep links | [guide/03-navigation.md](guide/03-navigation.md) |
| Layout, tablets, foldables, safe areas, target sizes, keyboard and mouse | [guide/04-layout-and-touch.md](guide/04-layout-and-touch.md) |
| Text sizes, colors, dark mode, icons | [guide/05-visual-design.md](guide/05-visual-design.md), [templates/design-tokens.json](templates/design-tokens.json) |
| Buttons, lists, menus, dialogs, charts | [guide/06-components.md](guide/06-components.md) |
| The settings, a page about one thing (film, product, recipe), a page that feels too full, scores and logos of other services | [guide/21-settings-and-detail-pages.md](guide/21-settings-and-detail-pages.md) |
| Forms, keyboards, autofill, error messages | [guide/07-forms-and-input.md](guide/07-forms-and-input.md) |
| Animation, vibration, sound | [guide/08-motion-haptics-sound.md](guide/08-motion-haptics-sound.md) |
| Wording, translation, right to left | [guide/09-writing-and-languages.md](guide/09-writing-and-languages.md) |
| First start, sign-in, permissions, ratings | [guide/10-first-run-accounts-permissions.md](guide/10-first-run-accounts-permissions.md) |
| Loading, empty and error states, restoring, undo, gestures | [guide/11-behavior.md](guide/11-behavior.md) |
| Local database, sync, conflicts, retries, backups | [guide/12-offline-and-sync.md](guide/12-offline-and-sync.md) |
| Notifications, widgets, live status, sharing | [guide/13-notifications-and-system-surfaces.md](guide/13-notifications-and-system-surfaces.md) |
| Slow, large, drains the battery | [guide/14-performance.md](guide/14-performance.md) |
| Screen readers, large text, accessibility law | [guide/15-accessibility.md](guide/15-accessibility.md), [checklists/accessibility.md](checklists/accessibility.md) |
| Secrets, tokens, privacy forms, policy, posts by users | [guide/16-security-and-privacy.md](guide/16-security-and-privacy.md), [templates/data-inventory.md](templates/data-inventory.md) |
| A feature that uses AI | [guide/17-ai-features.md](guide/17-ai-features.md) |
| Purchases, subscriptions, ads, store fees | [guide/18-money.md](guide/18-money.md) |
| Tests, test phones, builds on a server | [guide/19-testing.md](guide/19-testing.md) |
| Review a finished screen | [checklists/screen.md](checklists/screen.md) |
| Try to break the app | [checklists/behavior.md](checklists/behavior.md) |
| Release, rejection, rollout, forced update | [guide/20-release-and-after.md](guide/20-release-and-after.md), [checklists/release.md](checklists/release.md) |
| A date, a store minimum, a law | [reference/deadlines.md](reference/deadlines.md) |
| A size or limit | [reference/numbers.md](reference/numbers.md) |
| iPhone and Android do it differently | [reference/ios-vs-android.md](reference/ios-vs-android.md) |
| Where a claim comes from | [reference/sources.md](reference/sources.md) |

## Never skip these

Check them for every screen and every change, whatever the task:

1. Typed text, drafts and changes survive Back, a rotation, a lost connection, and the system ending the app.
2. Loading, empty, error, offline and "no permission" each have their own look. "Empty" never shows while loading.
3. A failed request keeps the input and offers a way on. A retry never does something twice.
4. Back works by button and by gesture, and closes a sheet before it leaves the screen.
5. Targets are at least 48 x 48. Every gesture has a visible alternative.
6. Text follows the phone's text size, up to 200%, without being cut off.
7. Every control has a name for the screen reader. Contrast is 4.5:1 for text and 3:1 for icons.
8. Light and dark both work. Colors and sizes come from tokens, and text from language files.
9. Layout follows the window, not the device or its orientation. Nothing sits under bars, cameras or the keyboard.
10. No secrets in the app or the repository. Tokens go into the Keychain or Keystore.
11. No database upgrade that can delete data. Every upgrade has a test.
12. Permissions are asked for when they're needed, and the app works after a no.

## How to work with it

- **Must** means a store, the system or the law enforces it, or people lose data or are shut out without it. Don't trade it away without telling the owner. **Should** is the normal way. **Consider** is a judgment call.
- The project's own design and rules win over a Should or a Consider.
- Copy checklists and templates into the project and fill them in there. Leave the originals alone.
- Dates and version numbers get old. If "Last full check" in [reference/deadlines.md](reference/deadlines.md) is more than three months ago, open the linked page before you rely on a date.
- Say which rule you broke and why, if you had to break one.
- Something here is wrong or missing? Read [AGENTS.md](AGENTS.md) and fix it here, not only in the app.
