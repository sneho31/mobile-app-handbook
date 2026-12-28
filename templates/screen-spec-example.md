# Example: a screen spec, filled in

This is [screen-spec.md](screen-spec.md) for a made-up app that keeps lists of books. It shows how short the answers can be, and that the bad days take up most of the page.

---

# Screen: My lists

**Job:** People come here to open one of their lists, or to start a new one.
**Comes from:** the Lists tab, the widget, a link
**Leads to:** one list, new list
**Address for links:** `/lists`

## What's on it, most important first

1. The lists: name, number of books, last change
2. New list
3. Search and sorting

**Main action:** open a list
**Other actions:** new list, rename, delete, sort

## States

| State | What people see | Words |
|---|---|---|
| First load | The stored lists, at once. On the very first start, a spinner after one second | "Loading your lists" |
| Normal | One row per list, last changed first | "12 books, changed yesterday" |
| Refreshing | The rows stay, with a thin line under the title | |
| Empty, first time | One sentence and one button | "Keep the books you want to read in a list." Button: "New list" |
| Empty, nothing found | What was searched | Nothing found for "dune". Button: "Clear search" |
| Error, nothing to show | The reason, and a way on | "Can't load your lists. Check the connection." Button: "Try again" |
| Error, old content there | The rows, and a quiet line above them | "No connection. Last updated 2 hours ago" |
| Offline | Everything works, changes wait | "3 changes will sync later" |
| No permission | Doesn't apply here | |
| Signed out | The lists on this phone stay, with a line on top | "Sign in to see your lists on all your devices" |
| Very much, very long | 500 lists scroll smoothly. A name takes up to two lines | |

## Behavior

| Question | Answer |
|---|---|
| Where does the data come from, and how old may it be? | The database on the phone. Sync starts when the screen opens, at most every five minutes |
| What's kept when the system ends the app? | Scroll position, search text, sorting, and the name being typed for a new list |
| What happens on Back with unsaved changes? | A half-typed name waits as a draft for the next "New list" |
| What can be undone, and for how long? | Deleting a list: Undo right away, then 30 days in the trash |
| What's shown right away, before the server answers? | Every change. If the server refuses one, the row says so |
| Which gestures, and what's the visible alternative? | Swipe a row to delete. The same is in the row's "..." menu |

## Sizes

| Window | Change |
|---|---|
| Under 600 | One column, bottom bar |
| 600 to 839 | Two columns, rail at the side |
| 840 and more | Lists on the left, the open list on the right |
| Largest text | Number and date move below the name |

## For the screen reader

**Title:** "My lists"
**Order:** title, search, sorting, lists, new list
**Names for icon buttons:** "Sort lists", "More actions for Summer books"
**Announced when it changes:** "3 lists found", "Summer books deleted"

## Differences between iPhone and Android

"New List" is a button in the top bar on iPhone, and a floating button with the text "New list" on Android.

## Open questions

- Can two people share a list? Not in the first version.
