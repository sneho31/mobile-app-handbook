# 8. Motion, vibration and sound

## The short version

- Motion explains something: where a screen came from, what changed, that a tap arrived. If it explains nothing, leave it out.
- Keep it short, and never make people wait for it.
- Respect the phone's settings for reduced motion, silent mode and vibration.
- Nothing may depend on motion, vibration or sound alone.

## How long

| What moves | Time [nng-animation] |
|---|---|
| Feedback for a tap, a switch, a checkbox | About 100 ms |
| A sheet, dialog or menu | 200 to 300 ms |
| Large movements across the screen | Up to 400 ms |
| Anything over 500 ms | Feels slow. Avoid it |

- **Should.** Start fast and slow down when something enters. Start slowly and speed up when it leaves [nng-animation].
- **Should.** Animate what people see rarely, not what they do fifty times a day [hig-motion].
- **Should.** Don't make people wait for an animation to end. Accept taps while it's running [hig-motion].

## Between screens

- **Should.** Use the system's own transitions. They follow the finger on the way back, and they adapt to reduced motion.
- **Should.** Keep the direction honest: what slid in from the right goes back to the right.
- **Consider.** Let one shared element, such as a cover picture, grow into the next screen. One, not five.

## Reduced motion

Some people get dizzy or sick from motion. Both systems have a setting for it.

- **Must.** Read the setting and react to it [hig-motion], [hig-accessibility].
- **Should.** Replace slides and zooms with a short fade. Switch off parallax, bouncing and moving blur [hig-accessibility].
- **Must.** Never flash more than three times a second [w3c-wcag] 2.3.1.
- **Must.** Let people pause anything that moves by itself for more than five seconds [w3c-mobile].

## Vibration

- **Should.** Use the system's patterns for what they're meant for: success, warning, error, selection [hig-haptics]. People learn what each one means.
- **Should.** Use it sparingly, and always together with something visible [hig-haptics].
- **Should.** Let people turn it off [hig-haptics].
- Good places: a finished payment, a picker that clicks into place, an item picked up for dragging. Bad place: every tap.

## Sound

- **Should.** Silent mode means silent, except for sound that people start on purpose, like a video or an alarm [hig-audio].
- **Should.** Don't stop someone's music for a small effect. Mix with it [hig-audio].
- **Should.** Pause at once when headphones are unplugged [hig-audio].
- **Should.** Pause when a call or another player takes over. After a call, continue by yourself. After people started something else, don't [hig-audio].
- **Must.** On Android, ask for audio focus when you start and give it back when you stop [android-core-quality].
- **Must.** On Android 17, sound works only while the app is visible or while a suitable foreground service runs. Otherwise the request to play does nothing, without an error [android-17-all].
- **Should.** Support the controls on the lock screen and headphones for longer audio, and don't give them another meaning [hig-audio].

## Common mistakes

- List items that appear one by one on every visit.
- A celebration that has to finish before people can go on.
- Animating to hide a slow screen. Fix the screen ([chapter 14](14-performance.md)).
- Testing motion only on a new phone. On an old one it stutters.

<!-- links: written by tools/check.py --fix -->
[android-17-all]: https://developer.android.com/about/versions/17/behavior-changes-all
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[hig-accessibility]: https://developer.apple.com/design/human-interface-guidelines/accessibility
[hig-audio]: https://developer.apple.com/design/human-interface-guidelines/playing-audio
[hig-haptics]: https://developer.apple.com/design/human-interface-guidelines/playing-haptics
[hig-motion]: https://developer.apple.com/design/human-interface-guidelines/motion
[nng-animation]: https://www.nngroup.com/articles/animation-duration/
[w3c-mobile]: https://www.w3.org/TR/wcag2mobile-22/
[w3c-wcag]: https://www.w3.org/TR/WCAG22/
