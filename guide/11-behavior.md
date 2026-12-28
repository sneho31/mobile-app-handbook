# 11. How the app behaves

This is the chapter that separates a good app from a nice picture of one.

## The short version

- Every tap gets an answer within a tenth of a second.
- Every screen has a plan for loading, empty, error, offline, no permission and too much.
- The system can end the app at any moment. People find everything as they left it.
- Undo beats "Are you sure?".

## Waiting

| It takes | People | Show |
|---|---|---|
| Up to 0.1 s | Feel it happened at once | The result, or a pressed state |
| Up to 1 s | Notice, but stay with it | Nothing extra. A flash of a spinner is worse |
| 2 to 10 s | Start to wonder | A spinner, with words that say what's happening |
| Over 10 s | Do something else | Progress in percent or steps, a way to cancel, and the freedom to leave |

Sources: [nng-response-times], [nng-progress]. An older experiment on the web points the same way: people put up with about two seconds, and with more when something showed that work was going on [study-nah-2004].

- **Should.** Show what you already have, and refresh it quietly behind it.
- **Should.** Show something on Android after two seconds at the latest [android-core-quality].
- **Should.** Keep the indicator moving, in the same place, and honest: 90% in five seconds and the rest in five minutes feels like cheating [hig-progress].
- **Should.** Say what's loading. "Loading" alone adds nothing [hig-progress].
- **Consider.** Gray placeholder shapes for the first load of a whole screen that takes under ten seconds, and only if they match the real layout [nng-skeletons]. Don't expect wonders: a study found no significant advantage over a spinner [study-skeletons-2018].
- **Should.** For anything long, let people go on or leave the app, and tell them when it's done [hig-loading], [hig-multitasking].

## Every state of a screen

Plan all of these before you build. The [screen template](../templates/screen-spec.md) has a line for each.

| State | What people see |
|---|---|
| **First load** | A sign that something is coming. Never "Nothing here" |
| **Content** | The normal case |
| **Refreshing** | The old content stays, with a small sign |
| **Empty, first time** | What belongs here, and one button to add it [nng-empty-states] |
| **Empty, nothing found** | What was searched, and how to widen it |
| **Empty, all done** | A short, friendly line |
| **Failed, nothing to show** | What happened, and "Try again" |
| **Failed, old content there** | The old content, its age, and a quiet note |
| **Offline** | Everything that's stored, and a word on what has to wait |
| **No permission** | What the feature would do, and a way to the settings |
| **Signed out** | Sign in, then straight back here |
| **Too much** | 10,000 items, a name with 200 letters, a number with 9 digits |

The classic bug: "Nothing here yet" flashes up while the list is still loading. Loading and empty are two different states, in the code too.

## Leaving and coming back

An app gets interrupted by calls, messages, other apps, a folded phone, an empty battery or an update. And when the phone needs memory, the system quietly ends apps in the background. That's normal, not an exception [apple-terminations].

- **Must.** Save what people type while they type. Not when they press Save, and not when the app closes: there may be no chance.
- **Must.** After the system ended the app, bring back the same screen, scroll position, open item, typed text, filter and playback position [android-core-quality], [hig-launching].

| What happened | What people expect |
|---|---|
| Rotated, folded, resized, language or dark mode changed | Everything exactly as before |
| Away for an hour, the system ended the app | Everything as before [android-state] |
| Swiped the app away, or restarted the phone | A clean start is fine, with all data and drafts safe [android-state] |
| Installed an update | Everything saved is still there |

How to do it:

| Keep it in | Survives | For |
|---|---|---|
| Memory (a view model) | Rotation | Loaded data |
| Saved state (`SavedStateHandle`, `SceneStorage`, or your framework's version) | The system ending the app | Small things: an ID, a position, a filter |
| Local storage | Everything | Everything people made, drafts included |

Sources: [android-state], [apple-state]

- **Should.** Finish what people started, such as an upload, even if they leave. Use the system's background services for that [hig-multitasking], [apple-background], [android-background].
- **Should.** Pause what needs their eyes or hands, such as a game or a video, and continue at the same point [hig-multitasking].

## Doing and undoing

| Action | Treatment |
|---|---|
| Change something small | Do it. No question, no message |
| Archive, or delete one item | Do it, and offer Undo |
| Delete many, or for good | Ask once, with the number, and name the button after the action |
| Send money or a message | A clear button with the amount or the person on it |
| Leave with unsaved changes | Keep a draft. Ask only if you can't |

- **Should.** Confirm only what's serious and can't be undone. People stop reading questions that come too often [nng-confirmations].
- **Should.** With Undo, say what will come back, show it when it does, and allow several steps [hig-undo].
- **Consider.** A trash that keeps deleted things for 30 days.

### Show the result before the server agrees?

- **Yes** for things that rarely fail and are easy to reverse: like, mark as read, rename, reorder. If it fails after all, put it back and say so.
- **No** for payments, bookings and anything that can't be taken back. Wait for the real answer.

## When something fails

- **Should.** Try again by yourself first, quietly, a few times ([chapter 12](12-offline-and-sync.md)).
- **Should.** Show the problem where it happened. A failed picture doesn't need a full-screen error.
- **Should.** Say what happened and what to do [nng-errors]. Examples are in [chapter 9](09-writing-and-languages.md).
- **Must.** Keep what people typed.
- **Must.** Never fail silently. If something wasn't saved, people must know.

## Gestures

| Gesture | People expect |
|---|---|
| Tap | Open or activate |
| Long press | More actions for this item |
| Swipe from the edge | Back |
| Swipe on a row | Actions such as delete or archive |
| Pull down at the top | Refresh |
| Pinch, double tap | Zoom |
| Drag | Move, after a long press |

- **Should.** Don't give a familiar gesture a new meaning, and don't invent new ones for important things [hig-gestures].
- **Must.** Offer a visible way for everything that a gesture does [w3c-mobile], [hig-accessibility].
- **Must.** Stay away from the edges. The system uses them.

## Changes on the screen

- **Should.** Nothing moves under a finger that's about to tap. Hold new items back behind "3 new" until people ask for them, or keep the scroll position steady.
- **Should.** Don't let a message disappear by itself if people need to read it or act on it [hig-accessibility].
- **Should.** Update by yourself when people come back. Pulling to refresh is an extra [hig-progress].

## Settings

- **Should.** Good defaults first. Every setting is a decision you hand over to people [hig-settings].
- **Should.** Put an option where it's used, such as sorting above the list, and only the rest under Settings [hig-settings].
- **Should.** Changes take effect at once.
- **Should.** From about 15 settings, split them into groups on their own screens [android-settings].

## Common mistakes

- Testing only by opening the app fresh. Test by coming back.
- One spinner for the whole screen when only one part is loading.
- Buttons that can be tapped twice.
- An error message that hides the text people just wrote.

**Next:** try to break it with the [behavior checklist](../checklists/behavior.md).

<!-- links: written by tools/check.py --fix -->
[android-background]: https://developer.android.com/develop/background-work/background-tasks
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[android-settings]: https://developer.android.com/design/ui/mobile/guides/patterns/settings
[android-state]: https://developer.android.com/topic/libraries/architecture/saving-states
[apple-background]: https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app
[apple-state]: https://developer.apple.com/documentation/swiftui/restoring-your-app-s-state-with-swiftui
[apple-terminations]: https://developer.apple.com/documentation/xcode/reduce-terminations-in-your-app
[hig-accessibility]: https://developer.apple.com/design/human-interface-guidelines/accessibility
[hig-gestures]: https://developer.apple.com/design/human-interface-guidelines/gestures
[hig-launching]: https://developer.apple.com/design/human-interface-guidelines/launching
[hig-loading]: https://developer.apple.com/design/human-interface-guidelines/loading
[hig-multitasking]: https://developer.apple.com/design/human-interface-guidelines/multitasking
[hig-progress]: https://developer.apple.com/design/human-interface-guidelines/progress-indicators
[hig-settings]: https://developer.apple.com/design/human-interface-guidelines/settings
[hig-undo]: https://developer.apple.com/design/human-interface-guidelines/undo-and-redo
[nng-confirmations]: https://www.nngroup.com/articles/confirmation-dialog/
[nng-empty-states]: https://www.nngroup.com/articles/empty-state-interface-design/
[nng-errors]: https://www.nngroup.com/articles/error-message-guidelines/
[nng-progress]: https://www.nngroup.com/articles/progress-indicators/
[nng-response-times]: https://www.nngroup.com/articles/response-times-3-important-limits/
[nng-skeletons]: https://www.nngroup.com/articles/skeleton-screens/
[study-nah-2004]: https://doi.org/10.1080/01449290410001669914
[study-skeletons-2018]: https://doi.org/10.1145/3232078.3232086
[w3c-mobile]: https://www.w3.org/TR/wcag2mobile-22/
