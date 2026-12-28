# 18. Money

## The short version

- The price, the period and the way out are clear *before* the tap.
- Digital things are paid through the store. Physical things and real services aren't.
- Restoring, canceling and refunds work as easily as buying.
- Hidden costs are among the complaints that hurt ratings most [study-khalid-2014].

## Which way to earn?

| Way | Fits | Watch out |
|---|---|---|
| Free, no income | Small tools, learning, public service | You pay for servers and the store account |
| Paid once, in the app | A tool that's finished and useful | Needs a trial, or people won't risk it |
| Subscription | Something with running costs or steady new content | People ask every month whether it's worth it |
| Free, with a paid extra | Many users, few who need more | The free part has to be good on its own |
| Advertising | Many users, long sessions | Costs trust, speed and privacy. Brings little with few users |

- **Should.** Charge for what costs you something or saves people something. Don't take away what used to be free.

## What has to go through the store?

| People buy | How to charge |
|---|---|
| Features, content, coins, removal of ads, a subscription | The store's own payment [apple-review] 3.1.1, [play-payments] |
| Goods, food, tickets, rides, services in the real world | Apple Pay, Google Pay or card. The store's payment isn't allowed here [apple-review] 3.1.3(e) |
| A live lesson or consultation, one to one | Your choice [apple-review] 3.1.3(d) |
| Something they already bought on your website | They may use it in the app. On Apple it also has to be on sale inside the app [apple-review] 3.1.3(b) |

Rules about linking to your own shop differ by country and keep changing. In the US, iPhone apps may link out. In other countries it takes a special permission from Apple, if it's possible at all [apple-review] 3.1.1(a).

## What the stores keep

**Apple** [apple-subscriptions], [apple-small-business]

| | Share |
|---|---|
| Normal | 30% |
| Small Business Program, up to 1 million USD a year. You have to apply | 15% |
| Subscriptions after a person's first year | 15% |

**Google Play** is moving to a new model, country by country [play-fees], [play-fees-rollout]

| | New model | Old model |
|---|---|---|
| Subscriptions | 10%, plus 5% if Google handles the payment | 15% |
| Other purchases | 20% (25% for people who installed before the change), plus 5% | 30% |
| The first 1 million USD a year | 10%, plus 5% | 15% |

The new model started in the European Economic Area, the UK and the US by 30 June 2026. Australia followed by 30 September, Japan and Korea by 31 December. The rest of the world gets it by 30 September 2027 [play-fees-rollout].

## The page where people buy

Both stores check this page closely [apple-subscriptions], [play-subscriptions].

- [ ] What people get, in plain words
- [ ] The full amount that will be charged, as the largest price on the page. "Only 2.50 a month" goes below "30 a year"
- [ ] How long the period is, and that it renews by itself
- [ ] For a trial: how long, what it costs afterwards, and the date of the first charge
- [ ] How to cancel
- [ ] Links to the terms and the privacy policy
- [ ] A close button that's easy to see
- [ ] "Restore purchases"
- [ ] Price and text in the person's language and currency, taken from the store and never typed in by hand

**Must.** Don't call something "Free trial" if it turns into a paid subscription without saying so in the same place [play-subscriptions].

## Behavior

- **Must.** Let people restore what they bought, on a new phone and after reinstalling [apple-review] 3.1.1.
- **Must.** Make a subscription work on all of the person's devices [apple-review] 3.1.2(a).
- **Must.** Offer an easy way to cancel online, found in the app's settings [play-subscriptions].
- **Must.** Check purchases on your server, or with the store's signed receipt. A check in the app alone can be bypassed.
- **Should.** Keep paid features working offline for a few days, based on the last check.
- **Should.** Plan for payments that are waiting, for example for a parent's approval, and for a card that fails. Tell people, give them time, and don't lock them out the same minute.
- **Should.** After a cancellation, keep everything working until the paid period ends. After that, people can still see and export what they made.
- **Must.** Show the odds of random items before people buy them [apple-review] 3.1.1.
- **Must.** Don't charge for what the phone itself can do, such as notifications or the camera [apple-review] 4.10.
- **Should.** Count money in whole cents, never in decimal fractions. For a computer, 0.1 + 0.2 isn't exactly 0.3.

## When to ask

- **Should.** After people have got something out of the app, at the point where the paid part helps them. Not on the first screen [hig-onboarding].
- **Should.** Ask rarely. After a "no", leave it alone for a while.

## Advertising

- **Must.** No ads in widgets, notifications or keyboards [apple-review] 2.5.18.
- **Must.** People can close each ad, and nobody taps one by accident. Keep them away from buttons.
- **Must.** In apps for children, use only approved ad networks and no advertising ID [play-families].
- **Should.** Remember what an ad library brings along: more data to declare, slower start, more crashes that count as yours.

## Common mistakes

- A close button that appears after five seconds, in light gray.
- The yearly price shown only per week.
- "Restore purchases" missing. Apple rejects the app.
- Testing the purchase only when it succeeds.

<!-- links: written by tools/check.py --fix -->
[apple-review]: https://developer.apple.com/app-store/review/guidelines/
[apple-small-business]: https://developer.apple.com/app-store/small-business-program/
[apple-subscriptions]: https://developer.apple.com/app-store/subscriptions/
[hig-onboarding]: https://developer.apple.com/design/human-interface-guidelines/onboarding
[play-families]: https://support.google.com/googleplay/android-developer/answer/9893335
[play-fees]: https://support.google.com/googleplay/android-developer/answer/112622
[play-fees-rollout]: https://android-developers.googleblog.com/2026/03/a-new-era-for-choice-and-openness.html
[play-payments]: https://support.google.com/googleplay/android-developer/answer/9858738
[play-subscriptions]: https://support.google.com/googleplay/android-developer/answer/9900533
[study-khalid-2014]: https://doi.org/10.1109/ms.2014.50
