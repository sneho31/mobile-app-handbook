# 12. Working offline and syncing

## The short version

- Screens read from a database on the phone, never straight from the network.
- A change is saved on the phone first and sent afterwards.
- Decide what happens when two devices change the same thing, *before* you build sync.
- Never delete the only copy.

## How far should offline go?

| Level | What works without a connection | Fits |
|---|---|---|
| 0 | Nothing. The app says so plainly | Live video, payments |
| 1 | Reading what was loaded before, with its age | News, shops, timetables |
| 2 | Reading and changing. Changes go out later | Notes, tasks, lists, messages |
| 3 | Everything. The phone holds the real data, sync is an extra | Personal tools, diaries, collections |

- **Should.** Reach level 1 with every app. Trains, elevators and full networks are part of life.
- **Consider.** Level 3 for personal apps. It's fast, private and keeps working if your server goes away. The idea is called local-first [local-first].

## The pattern

```
Screen  <---- reads ----  Database on the phone  <---- writes ----  Sync  <--->  Server
   |                              ^
   +------- saves changes --------+
```

1. The screen watches the database. When data changes, the screen updates by itself.
2. A change goes into the database, and into a list of things to send, in one step.
3. Sync works through that list when there's a connection, and brings new data in.
4. The screen doesn't know about the network at all.

This is how Google recommends it for Android [android-offline], and it works the same in every framework.

Not every change is equal [android-offline]:

| Kind of change | Example | What to do |
|---|---|---|
| Needs an answer now | Payment, booking | Only online. Say so if there's no connection |
| Nobody waits for it | Usage statistics | Put it in a queue, send it when convenient |
| The person's own data | A note, a rating | Save it on the phone at once, sync later |

## Sync without tears

- **Must.** Create IDs on the phone (UUIDs), so that new things work before the server has seen them.
- **Must.** Give each change its own key, and let the server ignore a key it has seen. Otherwise a retry creates everything twice [stripe-idempotency].
- **Must.** Set a time limit on every request [aws-retries].
- **Should.** Wait longer after each failure, with a maximum and a random part, so that not all phones come back at the same second [aws-retries].
- **Must.** Try again only if that can help: no connection, timeout, server trouble. Not when the server says the request is wrong or not allowed [android-offline].
- **Should.** Retry in one place only. Three layers with three tries each make 27 requests [aws-retries].
- **Should.** Ask for what changed since last time, not for everything.
- **Must.** Send deletions as well ("this was deleted"). Otherwise deleted things come back from the other device.
- **Should.** Don't trust the phone's clock to decide which change is newer. Use a version number.
- **Should.** Store moments in UTC and show them in local time. Store birthdays and other plain dates as dates without a time, or they move by a day when people travel.
- **Should.** Leave the timing to the system: WorkManager on Android, background tasks and background transfers on iPhone [android-background], [apple-background].
- **Should.** Show the status in quiet words: "Saved on this phone", "Synced", "Waiting for a connection".

## When two devices disagree

| Rule | Good for | The catch |
|---|---|---|
| The last change wins | Settings, one person with several devices | A change can vanish without a word |
| Merge field by field | Records with separate fields | Two changes to the same field still clash |
| Keep both | Notes, documents | People have to clean up |
| Ask | Rare and important cases | Annoying if it's common |
| Data types that merge themselves (CRDTs) | Several people writing at once | A lot more work |

"The last change wins" is the common choice for mobile apps [android-offline]. Fine, but write it down, and don't use it for long texts.

## Sync without your own server

For a personal app, the person's own cloud can do the job. You then run no server, keep no data and need no accounts of your own.

**Google Drive** has a hidden folder for each app [google-drive-app-data]:

- Only your app can see it, and the permission for it (`drive.appdata`) isn't classed as sensitive.
- It can't be shared with other people.
- It's deleted when people remove your app from their Drive. So it's a meeting point, not the only copy.

**iCloud** (CloudKit) offers the same on Apple devices, but not on Android.

Tips for both:

- **Should.** Store many small files, or a list of changes, not one big file. Two phones that write the same big file overwrite each other.
- **Must.** Write a new file completely, then switch over to it. A half-written file is worse than none.
- **Must.** Put a format version in every file. An old app that meets a newer version stops and asks for an update. It doesn't guess.
- **Should.** Keep the last few versions.

## Where to keep what

| What | Where |
|---|---|
| Settings | Key-value storage: DataStore, UserDefaults |
| Lists and records | A database: SQLite, through Room, Drift, SwiftData or similar |
| Passwords and tokens | Keychain or Keystore only ([chapter 16](16-security-and-privacy.md)) |
| Files you can get again | The cache folder. The system may empty it at any time [apple-backup] |
| Files people made | The app's documents, with a way to share or export them |

## Not losing anything

- **Must.** Test the database upgrade from *every* released version, not just the last one [android-room-migration].
- **Must.** Never switch on the option that recreates the database when an upgrade fails. It deletes everything people have [android-room-migration].
- **Should.** Know what the phone backs up. Android saves up to 25 MB for each app, and if you go over it, backs up nothing at all [android-backup]. iPhone backups leave out the cache folder [apple-backup].
- **Must.** Keep passwords and tokens out of the backup [android-backup].
- **Should.** Offer an export in a common format, such as JSON or CSV, and an import that reads it.
- **Should.** Handle a full phone. Say that nothing was saved, and what to do.

## Try it

Switch to airplane mode while saving. End the app in the middle of a sync. Change the same thing on two phones. Set the clock back a day. The [behavior checklist](../checklists/behavior.md) has all of them.

## Common mistakes

- A screen that waits for the network, although the data is on the phone.
- "No connection" on an empty screen, where there was a list a minute ago.
- A second try that creates everything twice.
- Deleted things that come back.
- One big file that two phones write at the same time.
- The only copy in the cache folder, which the system may empty.
- Sync that has failed for weeks without telling anybody.

<!-- links: written by tools/check.py --fix -->
[android-background]: https://developer.android.com/develop/background-work/background-tasks
[android-backup]: https://developer.android.com/identity/data/autobackup
[android-offline]: https://developer.android.com/topic/architecture/data-layer/offline-first
[android-room-migration]: https://developer.android.com/training/data-storage/room/migrating-db-versions
[apple-background]: https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app
[apple-backup]: https://developer.apple.com/documentation/foundation/optimizing-your-app-s-data-for-icloud-backup
[aws-retries]: https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/
[google-drive-app-data]: https://developers.google.com/workspace/drive/api/guides/appdata
[local-first]: https://www.inkandswitch.com/essay/local-first/
[stripe-idempotency]: https://docs.stripe.com/api/idempotent_requests
