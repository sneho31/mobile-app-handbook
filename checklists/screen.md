# Checklist: one screen

Go through this for every new or changed screen, on a real phone.

## Purpose

- [ ] It has one main job, and you can say it in a sentence
- [ ] The title names the place, not the app
- [ ] The main action is easy to see and to reach
- [ ] Nothing is said twice, and there's only one picture of the same thing ([chapter 21](../guide/21-settings-and-detail-pages.md))
- [ ] The main button makes sense in every state, also for something that isn't available yet

## States

- [ ] First load, without a flash of "Nothing here"
- [ ] Normal content
- [ ] Empty, with a next step
- [ ] Error, with the reason and a way on
- [ ] Offline
- [ ] Refreshing: the old content stays
- [ ] No permission
- [ ] One item, and 10,000 items
- [ ] Very long names, missing pictures, large numbers

## Layout

- [ ] Smallest phone, and a wide window
- [ ] Landscape
- [ ] A tall header folds and opens completely, and is folded in landscape and with the keyboard open ([chapter 3](../guide/03-navigation.md#a-tall-header-that-folds))
- [ ] Nothing under the camera, the bars or the rounded corners
- [ ] With the keyboard open, the field and the button are visible
- [ ] Largest text size: nothing cut off
- [ ] Light and dark
- [ ] Everything that floats or rises over the page stays clear on the busiest picture
- [ ] Longer language, and right to left

## Touch

- [ ] Targets of at least 44 pt or 48 dp, with some room between them
- [ ] Every tap shows something within a tenth of a second
- [ ] Tapping twice quickly does no harm
- [ ] Destructive actions sit apart and can be undone
- [ ] Every gesture has a visible alternative
- [ ] With a keyboard: Tab reaches everything, Esc closes

## Moving around

- [ ] Back goes where people expect, by button and by swipe
- [ ] Coming back keeps the scroll position and the filter
- [ ] It opens correctly from a link or a notification, and Back still makes sense
- [ ] After the system has ended the app, it comes back as it was

## Words

- [ ] Buttons say what happens
- [ ] Errors say what to do
- [ ] The same thing has the same name as elsewhere
- [ ] No text in the code

## For everybody

- [ ] The screen reader can finish the main task
- [ ] Contrast of 4.5:1 for text, 3:1 for icons
- [ ] Color isn't the only sign
- [ ] Works with reduced motion

## Speed

- [ ] Shows stored content at once
- [ ] Scrolls without a stutter on a slow phone, in a release build
- [ ] No request to the network that could be saved
