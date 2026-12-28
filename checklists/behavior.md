# Checklist: try to break it

Half an hour on a real phone before every release, with the release build. The reasons are in [chapter 11](../guide/11-behavior.md) and [chapter 12](../guide/12-offline-and-sync.md).

`PKG` stands for the app's ID, such as `com.example.app`. The `adb` commands need a phone in developer mode, connected by cable. The `xcrun` commands need a Mac and the iPhone simulator.

## 1. End the app at a bad moment

The most important test, and the one most apps fail.

- [ ] Type half a sentence, go to the home screen, end the app, come back. The sentence is there, on the same screen, at the same position
- [ ] The same while a sheet is open, while a filter is set, and while a video is paused
- [ ] The same during saving. Nothing is lost, and nothing is saved twice

| How | Command or setting |
|---|---|
| Android: end it the way the system does. Go to the home screen first | `adb shell am kill PKG` [android-adb] |
| Android: rebuild each screen when you leave it | Developer options > Don't keep activities [android-dev-options] |
| iPhone: end it from Xcode with the stop button while it's in the background, then open it from the home screen | |

Swiping the app away isn't the same test. The system then takes it as "start fresh".

## 2. No connection, bad connection

- [ ] Start in airplane mode. Stored content appears, and the app says what doesn't work
- [ ] Switch to airplane mode while saving, while uploading and while signing in
- [ ] Make three changes offline, then go online. All three arrive, once each, in the right order
- [ ] Very slow connection: the app stays usable, and nothing waits forever
- [ ] Connected to Wi-Fi that has no internet
- [ ] The server answers with an error, with nothing, or with nonsense

| How | Where |
|---|---|
| Slow network, Android emulator | The emulator's settings for cellular: signal and network type |
| Slow network, iPhone | Settings > Developer > Network Link Conditioner |
| Any phone | Walk into an elevator |

## 3. Two devices

- [ ] Change the same thing on both while both are offline, then connect them. The result is what you decided, and nobody loses a long text
- [ ] Delete on one, change on the other
- [ ] End the app in the middle of a sync, then open it again. Nothing is missing, and nothing is there twice
- [ ] One device has the old app version, the other the new one
- [ ] Set one phone's clock a day back

## 4. Interruptions

- [ ] A phone call, an alarm, a message
- [ ] Rotate, fold and unfold, split the screen, in the middle of a form
- [ ] Switch to dark mode, another language or a larger text size while the app is open
- [ ] Plug in and unplug headphones while something plays
- [ ] Connect a Bluetooth keyboard in the middle of typing, then switch it off
- [ ] Lock the phone during an upload

| How | Command |
|---|---|
| Try another window size, then set it back | `adb shell wm size 1080x1920` and `adb shell wm size reset` [aosp-wm] |
| Try another density | `adb shell wm density 480`, then `reset` [aosp-wm] |
| iPhone simulator, dark mode | `xcrun simctl ui booted appearance dark` [apple-simulator] |
| iPhone simulator, largest text | `xcrun simctl ui booted content_size accessibility-extra-extra-extra-large` [node-simctl] |

Google's page about `adb` lists `am display-size` and `am display-density` for the first two. Current Android versions don't have them any more.

## 5. Hasty fingers

- [ ] Tap every important button twice, quickly
- [ ] Tap Back while something is loading
- [ ] Open and close the same screen ten times
- [ ] Press two things at once

## 6. Too much, too little

- [ ] No entries, one entry, 10,000 entries
- [ ] A name with 200 letters, with emoji, in Arabic
- [ ] No picture, a huge picture, a broken picture
- [ ] The phone is full: saving says so, and nothing breaks
- [ ] A number that's zero, negative or very large

## 7. Saying no

- [ ] Refuse each permission. The rest of the app works
- [ ] Take a permission away in the phone's settings while the app is in the background
- [ ] Choose "only selected photos" and "approximate location"
- [ ] Cancel a payment, a sign-in and a share

| How | Command |
|---|---|
| Forbid notifications | `adb shell pm revoke PKG android.permission.POST_NOTIFICATIONS` [android-notification-permission] |
| Allow them again | `adb shell pm grant PKG android.permission.POST_NOTIFICATIONS` [android-notification-permission] |
| iPhone simulator, ask for everything again | `xcrun simctl privacy booted reset all PKG` [apple-simulator] |

## 8. Links and notifications

- [ ] Open a link while the app is closed, in the background, and open with unsaved text
- [ ] Open a link to something that was deleted, or that needs signing in
- [ ] A link with rubbish in it does no harm
- [ ] Tap a notification that's three days old

| How | Command |
|---|---|
| Android | `adb shell am start -a android.intent.action.VIEW -d "https://example.com/item/1" PKG` [android-deep-links] |
| iPhone simulator | `xcrun simctl openurl booted "https://example.com/item/1"` [node-simctl] |
| iPhone simulator, push from a file | `xcrun simctl push booted PKG message.json` [apple-simulator] |

## 9. A sleeping phone

- [ ] Sync and reminders still work, a bit later, when the phone has been lying around

| How | Command [android-doze] |
|---|---|
| Pretend it isn't charging | `adb shell dumpsys battery unplug` |
| Deep sleep on, off | `adb shell dumpsys deviceidle force-idle`, then `unforce` |
| App unused for days | `adb shell am set-inactive PKG true`, then `false` |
| **Back to normal. Don't forget this one** | `adb shell dumpsys battery reset` |

## 10. Updating

- [ ] Install the oldest version still in use, add real data, then update. Everything is there
- [ ] Update with a draft and with changes that haven't been sent
- [ ] Set the minimum version higher than yours: the update page appears. Make the check unreachable: people get in

## 11. Money, if there is any

- [ ] Buy, restore on a second phone, cancel, let it run out
- [ ] A payment that waits for approval, and a card that fails
- [ ] Lose the connection right after paying

## 12. Native code on Android

- [ ] The app starts on a system with 16 KB memory pages. `adb shell getconf PAGE_SIZE` shows `16384` there [android-page-size]

<!-- links: written by tools/check.py --fix -->
[android-adb]: https://developer.android.com/tools/adb
[android-deep-links]: https://developer.android.com/training/app-links/create-deeplinks
[android-dev-options]: https://developer.android.com/studio/debug/dev-options
[android-doze]: https://developer.android.com/training/monitoring-device-state/doze-standby
[android-notification-permission]: https://developer.android.com/develop/ui/views/notifications/notification-permission
[android-page-size]: https://developer.android.com/guide/practices/page-sizes
[aosp-wm]: https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/wm/WindowManagerShellCommand.java
[apple-simulator]: https://developer.apple.com/documentation/xcode-release-notes/xcode-11_4-release-notes
[node-simctl]: https://github.com/appium/node-simctl
