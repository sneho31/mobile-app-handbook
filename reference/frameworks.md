# Which framework?

Versions checked on 2026-12-28. This page ages faster than the rest: look at the version lines again before you start a project.

## The short answer

| Your situation | Take |
|---|---|
| Both platforms, and you know Dart or start from zero | **Flutter** |
| Both platforms, and you know React and TypeScript | **React Native with Expo** |
| Android only, or an Android app already exists | **Kotlin with Compose** |
| iPhone only, or deep use of Apple's own features | **Swift with SwiftUI**. You need a Mac |
| An existing Kotlin app that should also run on iPhone | **Kotlin Multiplatform** |

All of these can produce an excellent app, and all can produce a bad one. What you already know counts for more than any table of features. The rules in this handbook are the same for each.

## Side by side

| | Flutter | React Native with Expo | Kotlin Multiplatform | Native, twice |
|---|---|---|---|---|
| Language | Dart | TypeScript | Kotlin, some Swift | Kotlin and Swift |
| Draws its own controls? | Yes. They imitate the platform's | No, uses the platform's | Compose draws its own. Or share only the logic and build the screens natively | No |
| New system looks, such as Liquid Glass | Arrive later, or need extra work | Mostly by themselves | Native screens: at once | At once |
| One look on every phone | Easy | Possible | Easy with Compose | Double work |
| iPhone build without a Mac | Through a service [flutter-delivery], [github-runners] | Through Expo's own service [expo-build] | Through a service [github-runners] | Through a service [github-runners] |
| Also for the web and computers | Both | Web, others through extensions | Both, the web partly in beta [kotlin-platforms] | No |
| Current version | 3.50 with Dart 3.14, November 2026 [flutter-release] | React Native 0.89, December 2026 [react-native-release]. Expo SDK 58 uses 0.88 [expo-versions] | Compose Multiplatform 1.13 [compose-release] | |
| Runs from | Android 7, iOS 15 [flutter-platforms] | Expo SDK 58: Android 7, iOS 16.4 [expo-versions] | | |

## Good to know

**Flutter**

- The two design libraries now come as packages of their own, `material_ui` and `cupertino_ui` [flutter-release]. Older tutorials import them differently.
- Flutter adapts scrolling, text editing and back gestures to the platform, but not everything. Go through the list in the documentation [flutter-adapt].

**React Native**

- Start with Expo. The React Native team itself recommends a framework for new apps, and names Expo [react-native-setup].
- The old architecture is being removed step by step [react-native-release]. Check that the libraries you want work with the new one.

**Kotlin Multiplatform**

- Google supports it for sharing logic between Android and iPhone [android-kotlin-multiplatform].
- Compose Multiplatform is stable on Android, iPhone and computers [kotlin-platforms].

## How to arrange the code

Google and the Flutter team recommend the same shape, and it works in every framework [android-architecture], [flutter-architecture]:

```
Screen  <-->  State holder  <-->  Repository  <-->  Database, network, files
draws         decides             owns the data     fetch and store
```

- **Should.** Keep at least two layers apart: what people see, and the data. A screen only draws what it's given and passes on what people do.
- **Should.** Give each kind of data one owner, the repository. Only the owner changes it. Everybody else reads [android-architecture].
- **Should.** Let it flow in one direction: data goes to the screen, and actions go back to the owner [android-architecture].
- **Should.** Describe a screen as one state: loading, empty, content or error [android-architecture-tips]. Then it can't show two of them at once.
- **Must.** Keep nothing that matters only in a screen. The system may remove it at any time [android-architecture].
- **Should.** Hand each part what it needs from outside: the database, the network, the clock. A test can then hand it a replacement [android-architecture-tips].
- **Should.** Keep the app's own rules free of framework code. They can be tested in milliseconds, and they survive a change of framework.
- **Consider.** Folders by feature ("lists", "search"), plus one for what several features share.
- **Consider.** A third layer between the two, once the same rule turns up on several screens. Small apps don't need it [flutter-architecture].

## Parts for the jobs in this handbook

Common choices, not the only ones. On 28 December 2026 every package here existed, and none was marked as abandoned. Before you add one, look at when it was last updated and whether it fits your version.

| Job | Flutter | Expo | Android | iPhone |
|---|---|---|---|---|
| Moving between screens, links | `go_router` | Expo Router | Navigation for Compose | `NavigationStack` |
| Database | `drift` | `expo-sqlite` | Room | SwiftData |
| Settings | `shared_preferences` | `@react-native-async-storage/async-storage` | DataStore | `UserDefaults` |
| Secrets | `flutter_secure_storage` | `expo-secure-store` | Keystore | Keychain |
| Work in the background | `workmanager` | `expo-background-task` | WorkManager | `BGTaskScheduler`, background `URLSession` |
| Restoring the screen | Flutter's restoration classes | Your own storage | `SavedStateHandle` | `SceneStorage` |
| Notifications | `flutter_local_notifications`, `firebase_messaging` | `expo-notifications` | `NotificationCompat` | UserNotifications |
| Sign-in through the browser | `flutter_appauth` | `expo-auth-session` | Credential Manager, Custom Tabs | `ASWebAuthenticationSession` |
| Languages | `flutter_localizations` with `intl` | `expo-localization` and a translation library | Resources | String Catalogs |
| Whole-app tests | `integration_test`, Maestro | Maestro | Compose tests, Maestro | XCUITest, Maestro |

## Questions before you decide

- [ ] Is there one feature that everything depends on, such as Bluetooth, a camera effect or background location? Build that first, as a test, in a day
- [ ] Which libraries do you need, and does somebody maintain them?
- [ ] Who will look after the app in two years?
- [ ] Do you have a phone of each kind to test on?

<!-- links: written by tools/check.py --fix -->
[android-architecture]: https://developer.android.com/topic/architecture
[android-architecture-tips]: https://developer.android.com/topic/architecture/recommendations
[android-kotlin-multiplatform]: https://developer.android.com/kotlin/multiplatform
[compose-release]: https://blog.jetbrains.com/kotlin/2026/12/compose-multiplatform-1-13-0/
[expo-build]: https://docs.expo.dev/build/introduction/
[expo-versions]: https://docs.expo.dev/versions/latest/
[flutter-adapt]: https://docs.flutter.dev/platform-integration/platform-adaptations
[flutter-architecture]: https://docs.flutter.dev/app-architecture/recommendations
[flutter-delivery]: https://docs.flutter.dev/deployment/cd
[flutter-platforms]: https://docs.flutter.dev/reference/supported-platforms
[flutter-release]: https://flutter.dev/blog/whats-new-in-flutter-3-50
[github-runners]: https://docs.github.com/en/actions/reference/runners/github-hosted-runners
[kotlin-platforms]: https://kotlinlang.org/docs/multiplatform/supported-platforms.html
[react-native-release]: https://reactnative.dev/blog/2026/12/09/react-native-0.89
[react-native-setup]: https://reactnative.dev/docs/environment-setup
