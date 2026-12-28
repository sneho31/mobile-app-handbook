# 6. Buttons, lists and other parts

## The short version

- Use the platform's own controls. People know them already, and accessibility comes built in.
- One highlighted button per screen, named after what it does.
- Destructive actions look different, sit apart from the others and can be undone.
- Everything a gesture does can also be done with something visible.

## Which part for which job

| People want to | Use | Not |
|---|---|---|
| Turn something on or off | A switch that acts at once [nng-toggles] | A switch that needs "Save" |
| Choose one of a few | A list or segmented control that shows them all | A menu that hides them |
| Choose one of several | A menu that opens in place [hig-pickers] | A separate screen |
| Choose from a long list | A picker in a logical order, or a list with search [hig-pickers] | Endless scrolling through a wheel |
| Choose several | A list with checkmarks | A row of switches |
| Act on one item | Its own screen, or a menu behind a visible button | A gesture only |
| Decide how to continue | An action sheet [hig-action-sheets] | An alert |
| Confirm something serious | An alert with verbs on the buttons [hig-alerts] | "OK" and "Cancel" |
| Learn that it worked | A visible change on the screen | An alert |
| Share | The system's share sheet [hig-sharing], [android-core-quality] | Your own row of logos |

## Buttons

- **Should.** Highlight one button per screen: the most likely next step [hig-buttons].
- **Should.** Never highlight the destructive one, even if it's the most likely choice. People tap the bright button before they read [hig-buttons].
- **Should.** Start the label with a verb and name the result: "Save list", not "OK" [hig-buttons].
- **Should.** Make buttons that belong together the same size, and show the preferred one by its style [hig-buttons].
- **Should.** Give every custom button a pressed state. Without it, the app seems dead [hig-buttons].
- **Should.** When the action takes time, show progress inside the button [hig-buttons] and ignore a second tap.
- **Consider.** Keep the button active when something is missing, and point to the missing field on tap. A gray button doesn't say what's wrong.

## Lists and cards

- **Should.** Use a list for things people scan and compare, and cards for a mix of things people browse [nng-cards], [hig-lists].
- **Should.** Keep rows short. If a name has to be cut, cut where it hurts least: often in the middle [hig-lists].
- **Should.** Show which row was tapped. Next to a detail pane, keep it highlighted [hig-lists].
- **Should.** Load more by itself only where people browse without a goal. If they look for something or need the end of the page, use a "Load more" button [nng-infinite-scroll].
- **Should.** Come back to the same row after opening one.

**Swipe actions** are handy and invisible. So:

- **Should.** Use them for one or two actions, the same ones everywhere in the app [nng-swipe].
- **Should.** Offer the same actions in a visible place too [nng-swipe].
- **Should.** Let people undo a delete.

## Menus

- **Should.** Keep the menu behind a long press short and relevant: about three groups at most, one level of submenus, destructive items last [hig-context-menus].
- **Should.** Offer everything in it somewhere visible as well [hig-context-menus].
- **Should.** Leave out what doesn't apply there. In ordinary menus, dim it instead, so that people learn it exists [hig-context-menus].

## Alerts and messages

- **Should.** Interrupt only for something serious that people can act on. Not when the app starts, not for success, not for anything that can be undone [hig-alerts].
- **Should.** Let the title say what happened. Use one or two words per button, verbs first, and call the way out "Cancel" [hig-alerts].
- **Should.** Prefer undo over asking. People stop reading a question that comes too often [nng-confirmations].
- **Should.** When you do ask, name the thing and the result: "Delete 12 photos? They're removed from all your devices." Buttons: "Delete photos" and "Cancel" [nng-confirmations].
- **Consider.** For the few actions that destroy a lot, ask people to type a word [nng-confirmations].
- **Should.** Use a short message at the bottom of the screen only for small news, best with an Undo button. Never put an error there that people have to act on: it disappears.

## Switches and pickers

- **Should.** Make a switch take effect immediately. Label it with what is on when it's on: "Download over Wi-Fi only" [nng-toggles].
- **Should.** Open pickers in place, near the field, with values in an order people can predict [hig-pickers].
- **Should.** Use the system's date picker for dates that are near, and a typed field for birth dates.

## Scrolling

- **Should.** Don't put a scroll area inside another one that scrolls the same way [hig-scroll-views].
- **Should.** Let the next item peek in, so that people see there's more [hig-scroll-views].
- **Should.** Go easy on tall rows that scroll sideways. They catch the finger that wants to scroll down, and over half of shopping apps have this problem [baymard-apps].
- **Should.** Refresh by yourself as well. Pulling down to refresh is an extra [hig-progress].

## Pictures and video

- **Should.** Let people zoom into pictures that matter. Eight in ten shopping apps get this wrong [baymard-apps].
- **Should.** Use the system's video player, keep the original shape of the picture, and continue where people stopped [hig-video].
- **Should.** Don't start sound by yourself ([chapter 8](08-motion-haptics-sound.md)).

## Charts

- **Should.** Use a chart when it has something to say, and a list or table when people look up single values [hig-charts].
- **Should.** Use common types, keep it simple, and put the message in a sentence above it [hig-charts].
- **Should.** Give each chart a text summary for people who can't see it [hig-charts].

## If you must build your own control

Then you owe people everything that the system gives for free:

- [ ] At least 44 x 44 pt or 48 x 48 dp
- [ ] Normal, pressed, focused, selected and disabled states
- [ ] A name, a role and a value for screen readers
- [ ] Works with a keyboard, with large text, in dark mode and from right to left
- [ ] Reacts when the finger lifts, and can be canceled by sliding away [w3c-mobile]

That's a lot of work for one control. Restyle the standard one instead.

## Common mistakes

- Two or three highlighted buttons on one screen, so none of them stands out.
- A switch that only counts after "Save".
- Deleting that works by swiping, and in no other way.
- "Saved!" in an alert that has to be tapped away.
- An error in a small message that's gone before anybody has read it.
- A gray button, and not a word about what's missing.
- A date picker of your own that a screen reader can't use.

<!-- links: written by tools/check.py --fix -->
[android-core-quality]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[baymard-apps]: https://baymard.com/research-articles/mobile-app-ux-trends
[hig-action-sheets]: https://developer.apple.com/design/human-interface-guidelines/action-sheets
[hig-alerts]: https://developer.apple.com/design/human-interface-guidelines/alerts
[hig-buttons]: https://developer.apple.com/design/human-interface-guidelines/buttons
[hig-charts]: https://developer.apple.com/design/human-interface-guidelines/charting-data
[hig-context-menus]: https://developer.apple.com/design/human-interface-guidelines/context-menus
[hig-lists]: https://developer.apple.com/design/human-interface-guidelines/lists-and-tables
[hig-pickers]: https://developer.apple.com/design/human-interface-guidelines/pickers
[hig-progress]: https://developer.apple.com/design/human-interface-guidelines/progress-indicators
[hig-scroll-views]: https://developer.apple.com/design/human-interface-guidelines/scroll-views
[hig-sharing]: https://developer.apple.com/design/human-interface-guidelines/activity-views
[hig-video]: https://developer.apple.com/design/human-interface-guidelines/playing-video
[nng-cards]: https://www.nngroup.com/articles/cards-component/
[nng-confirmations]: https://www.nngroup.com/articles/confirmation-dialog/
[nng-infinite-scroll]: https://www.nngroup.com/articles/infinite-scrolling-tips/
[nng-swipe]: https://www.nngroup.com/articles/contextual-swipe/
[nng-toggles]: https://www.nngroup.com/articles/toggle-switch-guidelines/
[w3c-mobile]: https://www.w3.org/TR/wcag2mobile-22/
