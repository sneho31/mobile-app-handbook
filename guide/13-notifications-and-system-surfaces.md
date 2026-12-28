# 13. Notifications, widgets and other places outside the app

## The short version

- Send a notification only if people would thank you for it.
- Ask after the first moment that's worth one, never at the first start.
- Tapping one leads to exactly the thing it's about.
- Widgets, live status and shortcuts show what the app is for. They're not advertising space.

## Is it worth a notification?

A phone gets a lot of them: 63.5 a day in one small study from 2014 [study-pielot-2014]. Yours competes with messages from people's families. But none at all isn't the answer either. 30 people who switched them off for a day felt less distracted and more productive, but also less connected, and some worried about answering too late [study-pielot-2017].

| Send | Don't send |
|---|---|
| A person did something that concerns them | "We miss you!" |
| Something they asked to be told about | Requests for a rating |
| Something that needs action now | Holiday greetings |
| A long task they started has finished | "Synced successfully" |
| | A problem that the app can solve by itself |
| | Advertising for another product |

The right column is Google's list of misuse [android-notification-design].

- **Must.** The app works without notifications. You can't make them a condition [apple-review] 4.5.4.
- **Must.** Advertising needs a separate, clear yes, and a way to stop it inside the app [apple-review] 4.5.4, [hig-notifications].
- **Must.** Nothing private in the text. It shows on the lock screen [apple-review] 4.5.4.

## Asking

- On both systems, notifications are off until people agree. On Android this applies since version 13 [android-notification-permission].
- **Should.** Ask when the use is obvious: "Tell me when it ships", right after the order [android-notification-permission].
- **Should.** Say what kind of messages will come. Otherwise people have to guess, and say no [nng-push].
- **Consider.** On iPhone, provisional permission: notifications arrive quietly, without a question. People then decide with a real example in front of them [apple-ask-notifications].

## Doing it well

- **Should.** Put the news in the first words. "Anna: See you at 8" beats "New message".
- **Should.** Lead to the exact place, with a sensible way back ([chapter 3](03-navigation.md)).
- **Should.** Offer the obvious action right there: Reply, Mark as done, Snooze. Android shows up to three [android-notification-design].
- **Should.** Group several into one [android-notification-design]. If more than five would arrive together, send one summary instead [nng-push].
- **Must.** Remove a notification once it's dealt with, on the other devices too.
- **Should.** Let people choose by kind. On Android, each kind is a channel, and people can switch off one without losing the rest [android-notification-design]. On iPhone, add a settings screen of your own [hig-notifications].
- **Consider.** A daily summary for things that can wait. In a field experiment with 237 people, those who got their notifications in three batches a day were in a better mood and less stressed. Those who got none at all became more anxious [study-fitz-2019].

### How loud?

| Level on iPhone | Use for |
|---|---|
| Passive | Nice to know. No sound |
| Active | The normal case |
| Time Sensitive | Happening now or within the hour, such as a delivery. Never marketing |
| Critical | Health and safety. Needs Apple's approval |

[hig-notifications]

On Android, choose the importance per channel. Overstating it is the quickest way to be switched off.

## Live status

For something that people started and that's going on right now: a ride, a timer, a match, a delivery.

- iPhone: Live Activities, on the lock screen and at the top of the display [hig-live-activities]. Android: Live Updates [android-live-updates].
- **Should.** Only for things with a clear start and end, up to eight hours on iPhone [hig-live-activities].
- **Should.** Show the one or two facts that matter. No advertising, nothing private [hig-live-activities].
- **Should.** End it when it's over. If people dismiss it, don't bring it back [android-live-updates].
- **Should.** Let people turn it off in the app [hig-live-activities].

## Widgets

- **Should.** One idea, close to what the app is for, with content that changes during the day [hig-widgets].
- **Should.** Lead to the exact place in the app, not to the start screen [hig-widgets].
- **Should.** Show useful content from the start, not "Open the app to set up".
- **Must.** Leave out advertising [apple-review] 2.5.18.
- **Should.** Keep pictures small. For apps that target Android 17, an oversized widget is refused by the system [android-17].

## Shortcuts, voice and assistants

- **Should.** Offer your three or four most common actions as App Shortcuts (iPhone) or app shortcuts (Android). Short names, at most one thing to fill in [hig-app-shortcuts].
- **Consider.** Let the phone's own search find what people keep in your app. They get to a note or a list without opening the app first [hig-searching].
- **Consider.** Android's App Functions let assistants use parts of your app. At the end of 2026 it's still an experimental preview, so don't build on it yet [android-app-functions].

## Sharing

- **Should.** Use the system's share sheet for sending [hig-sharing], [android-core-quality].
- **Consider.** Receiving too. If people save links or pictures in your app, let them do it from the share sheet of any other app.

## Common mistakes

- Asking for permission on the first screen, and never again after "no".
- One single channel called "General".
- A notification that opens the start screen.
- Ten notifications for ten messages in one chat.

<!-- links: written by tools/check.py --fix -->
[android-17]: https://developer.android.com/about/versions/17/behavior-changes-17
[android-app-functions]: https://developer.android.com/ai/appfunctions
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[android-live-updates]: https://developer.android.com/develop/ui/views/notifications/live-update
[android-notification-design]: https://developer.android.com/design/ui/mobile/guides/home-screen/notifications
[android-notification-permission]: https://developer.android.com/develop/ui/views/notifications/notification-permission
[apple-ask-notifications]: https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications
[apple-review]: https://developer.apple.com/app-store/review/guidelines/
[hig-app-shortcuts]: https://developer.apple.com/design/human-interface-guidelines/app-shortcuts
[hig-live-activities]: https://developer.apple.com/design/human-interface-guidelines/live-activities
[hig-notifications]: https://developer.apple.com/design/human-interface-guidelines/managing-notifications
[hig-searching]: https://developer.apple.com/design/human-interface-guidelines/searching
[hig-sharing]: https://developer.apple.com/design/human-interface-guidelines/activity-views
[hig-widgets]: https://developer.apple.com/design/human-interface-guidelines/widgets
[nng-push]: https://www.nngroup.com/articles/push-notification/
[study-fitz-2019]: https://doi.org/10.1016/j.chb.2019.07.016
[study-pielot-2014]: https://doi.org/10.1145/2628363.2628364
[study-pielot-2017]: https://doi.org/10.1145/3098279.3098526
