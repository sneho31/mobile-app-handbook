# 19. Testing

## The short version

- Many small, fast tests, a few for whole tasks, and always hands on a real phone before a release.
- Test the version that people will get: the release build.
- Test what goes wrong, not only what goes right.
- Every bug gets a test first, then the fix.

## Which tests, and how many

| Kind | Checks | Runs | How many |
|---|---|---|---|
| **Unit** | One piece of logic: a calculation, a rule, a conflict | At every save, in milliseconds | Most |
| **Component** | One screen or part, with made-up data, in all its states | At every push | Many |
| **Feature** | Several parts together, with a fake server | At every push | Some |
| **Whole app** | A task from start to end | Before merging, or every night | 5 to 10 |
| **Release build** | The most important tasks on the final build, against the real server | Before each release | 3 to 5 |

The layers follow Google's guide [android-test-strategies]. The numbers are our rule of thumb.

**Why the release build matters:** it's made smaller and faster by tools that remove "unused" code, and sometimes they remove too much. Some errors exist only there.

## What to automate first

1. **Anything that can lose data.** Database upgrades from every released version, sync conflicts, restoring drafts, import and export.
2. **Money.** Buying, restoring, a failed payment, the end of a subscription.
3. **Signing in**, including an expired session.
4. **The one task the app is for.**
5. **Every bug that ever came back.**

Not worth it: tests that repeat what the framework guarantees, and tests that break with every change of a color.

- **Should.** Arrange the code so that its parts can be tested alone, with replacements for the database, the network and the clock [android-testing]. How: [frameworks.md](../reference/frameworks.md#how-to-arrange-the-code).

- **Should.** Test what people see and do ("tap Save, see it in the list"), not how the code works inside. Such tests survive a rewrite.
- **Should.** Compare pictures of important screens automatically: light, dark, large text, right to left.

## Tools

| For | Small tests | Whole app |
|---|---|---|
| Flutter | `flutter test`: unit, widget and golden (picture) tests | `integration_test`, which comes with Flutter, or Maestro |
| React Native, Expo | Jest with React Native Testing Library | Maestro, or Detox |
| Android | JUnit, Compose tests, Robolectric | Espresso, Compose tests, Maestro |
| iPhone | Swift Testing, XCTest | XCUITest, Maestro |

**Maestro** is a good start for any framework: a flow is a short text file with steps such as "tap on Save", and it waits for the screen by itself [maestro]. Keep the flows next to the code.

## Which phones

You don't need twenty. You need these:

- [ ] The oldest Android version you support, on a cheap phone
- [ ] A common Android phone with 4 GB, three or four years old
- [ ] The newest Android version
- [ ] The oldest and the newest iPhone system you support, one of them on the smallest screen
- [ ] A foldable or tablet, or a resizable emulator

Emulators and simulators are fine for layout. They don't show real speed, battery, camera, notifications in daily life or how it feels in the hand. If you have no iPhone, use TestFlight with friends or a cloud service with real devices.

## By hand

Before each release, 30 minutes with the [behavior checklist](../checklists/behavior.md): calls, airplane mode, a full phone, large text, ending the app at the worst moment. That's where most bugs hide that no test finds.

## On a server, by itself

| When | What runs |
|---|---|
| Every push | Format, static checks, unit and component tests, a build |
| Every night | Whole-app flows on one Android and one iPhone |
| Before a release | Everything, on the release build |

iPhone builds need a Mac. Without one, a service can do it: GitHub's Mac runners [github-runners], Expo's builds for Expo apps [expo-build], or Codemagic and others for Flutter [flutter-delivery].

- **Should.** Upload each release candidate to Google Play's test track first. Google then opens it on several phones and reports crashes, slow spots and accessibility problems, with pictures [play-prelaunch].

## Real people

- **Should.** Watch five people before the first release, and again after bigger changes ([chapter 1](01-principles.md)).
- **Should.** Give testers three tasks and a place to write, not "tell me what you think".

## When a bug comes in

1. Make it happen on your own phone. Note phone, system version and steps.
2. Write a test that fails because of it.
3. Fix the cause, not the symptom.
4. See the test pass. Then look for the same mistake elsewhere.

## Common mistakes

- Tests that wait a fixed three seconds. Wait for the thing itself.
- A test suite that fails at random. People stop looking at it. Repair or remove the test the same day.
- Only testing a fresh installation. Real people update.
- 90% code coverage and nobody has held the app in their hand.

<!-- links: written by tools/check.py --fix -->
[android-test-strategies]: https://developer.android.com/training/testing/fundamentals/strategies
[android-testing]: https://developer.android.com/training/testing/fundamentals
[expo-build]: https://docs.expo.dev/build/introduction/
[flutter-delivery]: https://docs.flutter.dev/deployment/cd
[github-runners]: https://docs.github.com/en/actions/reference/runners/github-hosted-runners
[maestro]: https://docs.maestro.dev/
[play-prelaunch]: https://support.google.com/googleplay/android-developer/answer/9842757
