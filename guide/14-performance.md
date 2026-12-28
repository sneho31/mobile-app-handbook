# 14. Speed, battery and size

## The short version

- Measure on a slow, real phone, with the release build. Your own new phone hides every problem.
- Crashes and freezes come first. They cost ratings, and Google Play shows such apps less often.
- The main thread draws. Everything else happens elsewhere.
- Do less: start with what the first screen needs, show only the rows in view, ask the network rarely.

## The numbers

| What | Aim for | Trouble starts at |
|---|---|---|
| First frame after tapping the icon | 0.4 s on iPhone, 0.1 s of which the system uses itself [apple-launch-talk] | 5 s on Android [play-vitals] |
| Coming back, partly or fully in memory | Instant | 2 s or 1 s on Android [play-vitals] |
| Answer to a tap | Under 0.1 s [apple-responsiveness] | 5 s: Android reports "not responding" [android-anr] |
| One frame | 16 ms, or 8 ms on fast displays | 700 ms counts as a frozen frame on Android [android-render] |
| Pauses while scrolling, iPhone | Up to 10 ms per second [apple-hitches] | Over 25 ms per second [apple-hitches] |
| People who see a crash on a day | Far below 1% | 1.09%, or 8% on one phone model [android-vitals] |
| People who see a freeze on a day | Far below 0.5% | 0.47%, or 8% on one phone model [android-vitals] |

The last two are Google Play's limits. Apps beyond them are shown less often, and may get a warning on their store page [android-vitals]. What's normal? One vendor's figures for 2026: half of all apps have 99.95% of sessions without a crash [luciq-benchmarks].

**From 15 February 2027, Google Play also looks at memory** [android-vitals]:

| Phone's memory | Limit in the foreground | In the background |
|---|---|---|
| 4 GB | 2 GB | 1 GB |
| 6 GB | 2.25 GB | 1.25 GB |
| 8 GB | 2.25 GB | 1.5 GB |
| 12 GB | 3.25 GB | 1.75 GB |

Pictures alone may take 200 MB in the background. Games have limits of their own.

## Start fast

- **Should.** Before the first frame, do only what that frame needs. Start analytics, ads, updates and everything else afterwards [android-startup].
- **Should.** Draw the first screen from what's stored on the phone. Never wait for the network.
- **Should.** Load few libraries at the start. On iPhone, the system has to find and load each one before your first line of code runs [apple-launch-time].
- **Should.** Don't stretch the splash screen. On Android, keep its animation under one second [android-splash].
- **Should.** On Android, switch on R8 and ship a Baseline Profile. The profile makes code run about 30% faster from the first launch [android-baseline]. Flutter and React Native have their own release settings: use them.

## Stay in memory

Coming back to an app that's still in memory is much faster than starting it again. When the phone needs memory, it ends apps in the background first.

- **Should.** Let go of pictures and caches when the app moves to the background. An app that holds little there is ended less often [apple-terminations].
- **Must.** Expect it to happen anyway, and restore everything ([chapter 11](11-behavior.md)).

## Scroll smoothly

- **Should.** Build only the rows on the screen, with a lazy list.
- **Should.** Give each row a stable ID, so that a change to one doesn't redraw all.
- **Should.** Load pictures in the size they're shown. A full camera photo in a small square wastes most of the memory it takes.
- **Should.** Do no work inside a row: no sorting, no date formatting, no reading files.
- **Should.** Go easy on blur, large shadows and transparency, most of all in rows.

## Stay responsive

- **Must.** Keep files, databases, the network, large JSON and picture work off the main thread. Apple's advice for the main thread is under 5 ms of work per frame [apple-responsiveness].
- **Should.** Show a pressed state at once, even if the result takes longer.
- **Should.** Find freezes with Android's strict mode and the hang detection in Xcode's Instruments.

## Battery and data

People can see in the settings which app drains the battery. Some then use it less or remove it [apple-battery].

- **Should.** Leave the timing of background work to the system, and tell it what the work needs: Wi-Fi, charging, idle [android-battery], [apple-background].
- **Should.** Bundle network requests. Each one wakes the radio, and it stays awake for a while afterwards [android-network].
- **Should.** Don't ask the server every minute. Ask when the app opens, or let the server send a push.
- **Should.** Use the coarsest location that does the job, and stop when nobody's looking.
- **Must.** Stop the camera, sensors, animations and screen wake locks when the app isn't visible.
- **Must.** Expect the system to put your app to sleep on an idle Android phone. Work then runs only now and then [android-doze]. Don't ask to be excepted unless that's the core of your app.
- **Should.** Respect low-power mode and data saver.

## Size

- **Should.** Stay small. Above 200 MB, Google Play warns people who are on mobile data [play-size]. Apple also has a limit for downloads without Wi-Fi [apple-app-size].
- **Should.** Upload an App Bundle on Android, so that each phone gets only its part [android-size].
- **Should.** Use WebP or AVIF for photos and vectors for icons, and remove what nobody uses.
- **Should.** Ask of each library: how large is it, and could twenty lines of our own do the job?

## How to work on it

1. **Measure first.** Note the number, the phone and the build.
2. **Find the one biggest cause.** It's rarely the one you suspect.
3. **Change one thing.**
4. **Measure again**, on the same phone. Keep the change only if the number moved.

| For | Tools |
|---|---|
| Android | Android Studio profiler, Macrobenchmark, Android vitals in the Play Console |
| iPhone | Instruments, the Organizer in Xcode, MetricKit for real users [apple-metrickit] |
| Flutter | DevTools with a profile build [flutter-performance] |
| React Native | React Native DevTools, plus the tools of each platform |

**Phones to measure on:** the oldest one you support, and a common Android phone with 4 GB that's three or four years old.

## Common mistakes

- Measuring a debug build. It can be many times slower.
- Loading the full list "because it's only 500 items".
- A picture library without a limit on its cache.
- Making things faster that nobody waits for.

<!-- links: written by tools/check.py --fix -->
[android-anr]: https://developer.android.com/topic/performance/vitals/anr
[android-baseline]: https://developer.android.com/topic/performance/baselineprofiles/overview
[android-battery]: https://developer.android.com/develop/background-work/background-tasks/optimize-battery
[android-doze]: https://developer.android.com/training/monitoring-device-state/doze-standby
[android-network]: https://developer.android.com/develop/connectivity/network-ops/network-access-optimization
[android-render]: https://developer.android.com/topic/performance/vitals/render
[android-size]: https://developer.android.com/topic/performance/reduce-apk-size
[android-splash]: https://developer.android.com/develop/ui/views/launch/splash-screen
[android-startup]: https://developer.android.com/topic/performance/vitals/launch-time
[android-vitals]: https://developer.android.com/topic/performance/vitals
[apple-app-size]: https://developer.apple.com/documentation/xcode/reducing-your-app-s-size
[apple-background]: https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app
[apple-battery]: https://developer.apple.com/documentation/xcode/analyzing-your-app-s-battery-use
[apple-hitches]: https://developer.apple.com/documentation/xcode/understanding-hitches-in-your-app
[apple-launch-talk]: https://developer.apple.com/videos/play/wwdc2019/423/
[apple-launch-time]: https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time
[apple-metrickit]: https://developer.apple.com/documentation/metrickit
[apple-responsiveness]: https://developer.apple.com/documentation/xcode/improving-app-responsiveness
[apple-terminations]: https://developer.apple.com/documentation/xcode/reduce-terminations-in-your-app
[flutter-performance]: https://docs.flutter.dev/perf/best-practices
[luciq-benchmarks]: https://www.luciq.ai/mobile-app-performance-benchmarks-2026
[play-size]: https://support.google.com/googleplay/android-developer/answer/9859372
[play-vitals]: https://support.google.com/googleplay/android-developer/answer/9844486
