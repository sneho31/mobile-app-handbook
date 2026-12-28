# Changing this handbook

Read this before you edit anything. To *use* the handbook, go to [SKILL.md](SKILL.md) or [README.md](README.md).

## Where things go

Every fact that can change has one home. Other pages link to it.

| What | Home |
|---|---|
| A date, a deadline, a law that starts | [reference/deadlines.md](reference/deadlines.md) |
| A framework version, a package | [reference/frameworks.md](reference/frameworks.md) |
| Store fees | [guide/18-money.md](guide/18-money.md) |
| Shares of system versions | [guide/02-plan.md](guide/02-plan.md) |
| Limits of Google Play for crashes and memory | [guide/14-performance.md](guide/14-performance.md) |
| How something should look or behave | The chapter in [guide/](guide/) |
| A web address | [reference/sources.md](reference/sources.md), and nowhere else |
| Something you do step by step | [checklists/](checklists/) |
| Something you fill in for each app | [templates/](templates/) |

[reference/numbers.md](reference/numbers.md) repeats stable numbers on purpose, for quick lookup. If you change a number, search for the old one and change it everywhere.

## Sources

- A claim about a platform, a store, a law or a study needs a source. Our own judgment doesn't, but then it can't sound like a fact.
- Open the page before you cite it. Search results and memory don't count.
- Add a row to [reference/sources.md](reference/sources.md) with today's date, then write its name in square brackets after the claim. A clause number goes behind it: [apple-review] 4.2.
- Prefer the original over an article about it. Mark figures from a company with something to sell as `industry`.
- Say what a study really showed: how many people, when, and what it didn't show.
- In your own words, always. Don't copy text.
- Checked an old source again, and it still holds? Update its date.

## Writing

- Plain, short sentences, American spelling. If a 15-year-old wouldn't understand a word, replace or explain it.
- Rules begin with **Must**, **Should** or **Consider**. What they mean is in the [README](README.md#how-to-read-a-rule).
- A chapter opens with "The short version" and ends with common mistakes.
- Each page can be read on its own, and stays under 32,000 characters.
- Nothing about a particular app or person. What an app taught us goes in as a general rule.

## Before you commit

```
python tools/check.py --fix      rewrites the link lists, then checks everything
python tools/check.py --links    if you added or changed a source
python tools/contrast.py         if you changed a color
```

- Zero errors. Read the warnings.
- Add a line to [CHANGELOG.md](CHANGELOG.md) if a rule changed.
- Commit messages say what changed, in one line. No co-author lines, and no notes about the tools you used.

<!-- links: written by tools/check.py --fix -->
[apple-review]: https://developer.apple.com/app-store/review/guidelines/
