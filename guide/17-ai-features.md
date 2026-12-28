# 17. Features that use AI

## The short version

- Start from a task, not from the technology. If a simple rule does the job, use the rule.
- Say where AI is used, and never pass off its output as a person's.
- People see it, change it, undo it and can switch it off. Nothing final happens by itself.
- The app is still good without it.

## Is it the right tool?

| Good fit | Bad fit |
|---|---|
| A draft that people will check | A fact that has to be right |
| Sorting, tagging, summing up what's already there | Anything a normal search or filter does |
| Turning a photo or speech into text | Decisions about people |
| Ideas to choose from | Advice on health, money or law without a safeguard |

## How it should behave

From Apple's guidance [hig-ai], unless noted:

- **Must.** Label it. People know when they talk to a machine and which text came from one.
- **Should.** Let people start it. Don't fill the screen with suggestions nobody asked for.
- **Should.** Make it easy to dismiss, change, undo or try again.
- **Must.** No irreversible or destructive action without a person saying yes.
- **Should.** Say what it can't do, right where people type.
- **Should.** Don't present answers as facts unless they rest on data you've checked. Show the source.
- **Should.** Say what's happening while people wait: "Reading 3 pages", not "Thinking". Show text as it arrives, with a Stop button.
- **Should.** Offer a way to report a bad answer.
- **Should.** Provide the same result without AI, even if it takes longer.

## Data

- **Should.** Run it on the phone where that works. It's private, works offline and costs nothing per use [hig-ai].
- **Must.** Before you send personal data to an AI service, say so and get a yes. Apple requires it [apple-review] 5.1.2(i).
- **Should.** Send as little as possible. Leave out names, addresses and everything the task doesn't need [hig-ai].
- **Must.** Know what the service does with it: is it stored, for how long, used for training? Put the answer in your data inventory and policy.
- **Should.** Let people say no and still use the app [hig-ai].

## Store rules

- **Must.** On Google Play, apps that create content with AI need a way to report offensive results without leaving the app [play-ai].
- **Must.** On Apple's store, apps in which people create and share such content need a filter, a report button, a way to block people and a contact address [apple-review] 1.2.

## Under the hood

- **Must.** Keep the service's key on your server, never in the app ([chapter 16](16-security-and-privacy.md)).
- **Must.** Treat text from outside as data. A web page, an email or a shared note can contain instructions meant for the AI. Give it no power to send, buy or delete on its own.
- **Should.** Set limits per person and per day. One script can run up a large bill overnight.
- **Should.** Plan for slow, busy, offline, refused and nonsense answers. Each has its own text and a way on.
- **Should.** Collect 30 to 50 real examples with good answers, and run them again after every change to the prompt or the model.

## Common mistakes

- A chat box where a button would do.
- A sparkle icon instead of a word that says what it does.
- Text that appears in people's documents before they've agreed.
- No way to switch it off.

<!-- links: written by tools/check.py --fix -->
[apple-review]: https://developer.apple.com/app-store/review/guidelines/
[hig-ai]: https://developer.apple.com/design/human-interface-guidelines/generative-ai
[play-ai]: https://support.google.com/googleplay/android-developer/answer/13985936
