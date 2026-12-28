# 1. What a good app is, and how to get there

## The short version

- Do one job well, and let people reach it within the first minute.
- Phones are used in short bursts, with one hand, on a bad connection, while something else is going on. Design for that, not for your desk.
- Broken features, crashes, hidden costs and privacy surprises do the most damage. Fix those before adding anything.
- Watch five people use it before you build it, then again after.

## What makes a phone different

| On a phone | So the app should |
|---|---|
| Sessions are short. In a 2011 study of 4,100 people, the average one lasted under a minute [study-boehmer-2011] | Open where the person left off, and put the main task first |
| People get interrupted all the time [nng-mobile-ux] | Save without being asked, and restore the exact place |
| The screen shows little at once, so people must remember what they can't see [nng-mobile-ux] | Show what matters now and move the rest one level down |
| Fingers are imprecise and hide what they touch | Use large targets, with an undo |
| Typing is slow and error-prone [nng-input] | Let people pick, scan, paste or reuse instead of type |
| The connection comes and goes | Work from data on the phone and sync later |
| The phone is personal | Ask for little, explain why, keep it on the phone where possible |

## Eight principles

Apple names eight [hig-principles]. In our words:

1. **Purpose.** Know what the app is for. Leave out what doesn't serve it.
2. **Agency.** People are in charge. They can explore, stop, go back and undo.
3. **Responsibility.** Be open about what the app does and look after people's data.
4. **Familiarity.** Use ideas and controls that people already know, and answer every action.
5. **Flexibility.** Fit different people, screens, languages and ways of using a phone.
6. **Simplicity.** Include what's needed and make the order of importance clear. Simple isn't the same as empty.
7. **Craft.** Get the details right, test in real conditions and keep maintaining it.
8. **Delight.** It comes from the whole thing working well. Decoration that slows people down isn't delight.

When two of these pull against each other, purpose and agency win.

## What people complain about

A study of 6,390 low-rated reviews of 20 iPhone apps found that the most common complaints were broken features, missing features and crashes. The complaints that went with the *worst* ratings were about privacy and hidden costs. In 11% of the reviews, people blamed a recent update [study-khalid-2014].

So, in order:

1. The main task works every time.
2. It doesn't crash or freeze.
3. Costs and data use are stated before people commit.
4. Updates don't break what worked.
5. Then add features.

## From idea to release

Each step has something to show for it. Don't start a step before the one above is done.

| Step | What you end up with |
|---|---|
| 1. **Say what it's for.** Who has which problem, and why is a phone the right place to solve it? | [app-brief.md](../templates/app-brief.md), one page |
| 2. **List the three to five tasks that matter.** Everything else waits. | The task list in the brief |
| 3. **Decide the big things.** App or website, which phones, which framework, account or not. | [Chapter 2](02-plan.md) and the brief |
| 4. **Draw the flow.** Paper is fine. One main job per screen. | A screen map |
| 5. **Describe each screen, including its bad days.** Loading, empty, error, offline, no permission, huge text. | One [screen-spec.md](../templates/screen-spec.md) per screen |
| 6. **Make a clickable prototype and watch five people use it.** | Notes in [usability-test.md](../templates/usability-test.md) |
| 7. **Build the thinnest complete path first.** One task, from opening the app to a saved result, on a real phone. | A build you can hold |
| 8. **Add the rest one screen at a time.** Check each with the [screen checklist](../checklists/screen.md). | Reviewed screens |
| 9. **Try to break it.** | The [behavior checklist](../checklists/behavior.md) |
| 10. **Release slowly and watch.** | The [release checklist](../checklists/release.md) |

## Testing with five people

- **Should.** Test small and often: three rounds of five people beat one round of fifteen, because you fix things in between [nng-five-users].
- **Should.** Give people a realistic task and stay quiet. Ask them to think aloud. Don't show them how [nng-testing].
- **Should.** Include somebody who uses large text or a screen reader. They find problems that others don't [nng-testing].
- Five people are enough to *find* problems. They're not enough to *measure* anything: "four of five liked it" is not 80%.
- If the app serves clearly different groups, test three or four people from each [nng-five-users].

## Common mistakes

- Starting with a feature list instead of a task.
- Designing only the perfect screen: fast network, short names, plenty of data.
- Copying a big company's pattern without its reason. It may solve a problem that you don't have.
- Asking people what they want instead of watching what they do.

<!-- links: written by tools/check.py --fix -->
[hig-principles]: https://developer.apple.com/design/human-interface-guidelines/design-principles
[nng-five-users]: https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/
[nng-input]: https://www.nngroup.com/articles/mobile-input-checklist/
[nng-mobile-ux]: https://www.nngroup.com/articles/mobile-ux/
[nng-testing]: https://www.nngroup.com/articles/usability-testing-101/
[study-boehmer-2011]: https://doi.org/10.1145/2037373.2037383
[study-khalid-2014]: https://doi.org/10.1109/ms.2014.50
