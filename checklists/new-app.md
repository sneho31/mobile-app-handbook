# Checklist: before the first line of code

Copy this file into your project and tick things off there. Reasons are in the chapters.

## The idea

- [ ] The [app brief](../templates/app-brief.md) fits on one page
- [ ] It names three to five tasks, and one of them is the main one
- [ ] It says what the first version will *not* do
- [ ] A phone app is really the right form, and it's more than a website in a frame ([chapter 2](../guide/02-plan.md))
- [ ] Two or three existing apps for the same job have been tried, and you know what they get wrong

## The big decisions

- [ ] Android, iPhone or both? In which order?
- [ ] The oldest system versions to support
- [ ] The framework, with a reason ([frameworks.md](../reference/frameworks.md))
- [ ] Account or no account? If yes: what for?
- [ ] Where does the data live: on the phone, in the person's own cloud, on your server? ([chapter 12](../guide/12-offline-and-sync.md))
- [ ] What works offline?
- [ ] How does it earn money, or who pays for it? ([chapter 18](../guide/18-money.md))
- [ ] Which languages at the start? The app is ready for more either way

## The look

- [ ] A screen map: every screen, and how to get there and back
- [ ] Main sections in a bottom bar, two to five of them ([chapter 3](../guide/03-navigation.md))
- [ ] Colors, text sizes and spacing chosen by role, light and dark ([design-tokens.json](../templates/design-tokens.json))
- [ ] A [screen spec](../templates/screen-spec.md) for the main screen, with all its states
- [ ] A clickable prototype that five people have tried ([usability-test.md](../templates/usability-test.md))

## Data and rules

- [ ] The [data inventory](../templates/data-inventory.md) is filled in, and shorter than at first
- [ ] Does it concern children, health, money or location? Then the special rules are known
- [ ] Rights are clear: names, logos, pictures, data from other services
- [ ] The dates in [deadlines.md](../reference/deadlines.md) that fall before your release

## Accounts and tools

- [ ] The developer accounts are open, or you know when to open them
- [ ] New personal account on Google Play: 12 testers found ([chapter 20](../guide/20-release-and-after.md))
- [ ] The app's name is free in both stores
- [ ] The app's ID is chosen, such as `com.example.app`. It can never be changed after the release

## Set up on day one, because it's painful later

- [ ] All text in language files
- [ ] Colors and sizes from tokens, never written into screens
- [ ] A local database with numbered versions and a test for each upgrade
- [ ] One place for all network calls, with a time limit and retries
- [ ] Restoring the screen after the system has ended the app
- [ ] The check for a minimum version
- [ ] Crash reports, without personal data
- [ ] Automatic checks and a build at every push
- [ ] A release build that runs on a real, slow phone
