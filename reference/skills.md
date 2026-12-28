# Skills for coding assistants

Which ready-made skills for mobile development are worth installing. Read in full on 2026-12-28, unless noted. Install counts are from skills.sh on that day. They show popularity, not quality.

**In short:** choose the framework first, then add two to four of its official skills **to that project**, not to the whole computer. This handbook covers the rest.

## Worth it, once the framework is chosen

| Skill | For | Why | Look out for |
|---|---|---|---|
| **flutter/agent-plugins**: architecture, responsive layout, widget tests, integration tests, localization | Flutter | Official, short and sound. 25 skills, 44,000 to 52,000 installs for the main ones | Written in April 2026, before `material_ui` became a package of its own. The plugin version also adds a local server for Dart tools |
| **expo/skills**: native UI, router, app stores | Expo | Official and current. Its list of careless-looking designs is excellent. 25 skills, 36,000 to 50,000 installs | The plugin version adds a remote server. Several skills download and run Expo's newest tool each time. Leave out `expo-data-fetching`, which pushes itself forward |
| **android/skills**: edge to edge, adaptive layout, test setup | Kotlin and Compose | From Google, updated in December 2026. 46 skills | `android-cli` downloads and runs an installer. `play-policy-insights` starts helpers and scripts of its own: use it only before a release |
| **callstack** react-native-best-practices | A React Native app that's slow | Measure, fix, measure again. The best of the speed guides. 37,000 installs | Not needed before something is slow |
| **petrkindlmann/qa-skills** mobile-testing | Choosing a test tool | A fair comparison of Appium, Detox, Maestro and Patrol | Only once there's something to test |
| **tovimx** maestro | Expo with Maestro | Practical | Its setup notes assume a Mac |

To install one, type this yourself in a terminal, inside the project's folder (PowerShell). It then lets you choose the skills and asks before it installs. When a coding assistant runs the same command, the tool notices and installs without asking [skills-cli]. So the assistant has to ask you first.

```powershell
$env:DISABLE_TELEMETRY = '1'
npx skills add flutter/agent-plugins
```

## Not needed

| Skill | Why not |
|---|---|
| vercel-react-native-skills | Solid, and the most popular at 324,000 installs. But it repeats what Expo's and Callstack's cover. Use one, not all three |
| ehmo platform-design-skills | Thorough, but dated: no iOS 26 or 27, no foldables. Recommends a "More" tab, which Apple advises against |
| wondelai ios-hig-design | Good, but this handbook covers it, and iOS 27 is missing |
| wshobson mobile-android-design, mobile-ios-design | Too thin to help |
| ceorkm mobile-app-ui-design | Taste, not knowledge: glows, blur and emoji as icons. Goes against the platforms' own advice, and advertises a second skill |
| ui-ux-pro-max | Mostly for websites. 248 scripts and wide permissions. Only skimmed |
| SwiftUI skills (twostraws, avdlee) | Need a Mac. Not read |

## Before you install any skill

A skill is a set of instructions that your assistant will follow, sometimes with programs that run on your computer. So read it first:

- [ ] Every `SKILL.md`, every script, and settings that run something by themselves (hooks)
- [ ] Does it download or start anything? From where, and in a fixed version?
- [ ] Does it send data anywhere?
- [ ] Is it newer than the last big change of the framework?
- [ ] Does another installed skill already do the job? Two that disagree are worse than none
- [ ] Is there a license?

<!-- links: written by tools/check.py --fix -->
[skills-cli]: https://github.com/vercel-labs/skills
