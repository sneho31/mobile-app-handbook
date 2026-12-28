# Checklist: accessibility

Reasons and sources are in [chapter 15](../guide/15-accessibility.md). The numbers in brackets are WCAG 2.2 criteria.

## With the screen reader on

VoiceOver: Settings > Accessibility. TalkBack: Settings > Accessibility. Learn the basics first: swipe right for the next item, double-tap to activate, three fingers (VoiceOver) or two fingers (TalkBack) to scroll.

- [ ] Every button, field and picture that matters has a name (1.1.1, 4.1.2)
- [ ] The name begins with the visible label (2.5.3)
- [ ] Decoration is skipped
- [ ] The order makes sense (1.3.2)
- [ ] Headings are marked (1.3.1)
- [ ] Things that belong together are read together
- [ ] Selected, expanded, checked and switched off are announced (4.1.2)
- [ ] Each screen has its own title (2.4.2)
- [ ] New messages, results and errors are announced (4.1.3)
- [ ] When a sheet opens, the reader is inside it. When it closes, it's back where it was (2.4.3)
- [ ] Swipe actions are offered as actions
- [ ] The app's main task can be finished with your eyes closed

## Seeing

- [ ] Text at 200% and at the largest setting: all there, nothing overlaps (1.4.4)
- [ ] Contrast of text 4.5:1, large text 3:1 (1.4.3)
- [ ] Contrast of icons, field outlines and focus 3:1 (1.4.11)
- [ ] Understandable in grayscale (1.4.1)
- [ ] No words inside pictures (1.4.5)
- [ ] Bold text, increased contrast and reduced transparency work

## Hearing

- [ ] Videos have captions (1.2.2)
- [ ] No information by sound alone
- [ ] Sound longer than three seconds can be stopped (1.4.2)

## Moving

- [ ] Targets of 44 pt or 48 dp (WCAG asks for 24 at least, 2.5.8)
- [ ] A tap as an alternative to every swipe, pinch and drag (2.5.1, 2.5.7)
- [ ] Shaking or tilting isn't the only way (2.5.4)
- [ ] Actions happen when the finger lifts (2.5.2)
- [ ] A keyboard reaches everything, and it's visible where you are (2.1.1, 2.4.7)
- [ ] No trap that a keyboard can't leave (2.1.2)
- [ ] Portrait and landscape both work (1.3.4)

## Understanding

- [ ] No time limit, or it can be extended (2.2.1)
- [ ] Nothing flashes more than three times a second (2.3.1)
- [ ] What moves by itself can be paused (2.2.2)
- [ ] Reduced motion is respected
- [ ] Every field has a label that stays (3.3.2)
- [ ] Errors name the field and the fix (3.3.1, 3.3.3)
- [ ] Payments and contracts can be checked before sending (3.3.4)
- [ ] Nothing is asked twice in one task (3.3.7)
- [ ] Signing in needs no puzzle and no memory: pasting and password managers work (3.3.8)

## Automatic checks

- [ ] Accessibility Scanner (Android) finds nothing serious
- [ ] Accessibility Inspector (Xcode) finds nothing serious
- [ ] A few checks run with the automatic tests

## The best test

- [ ] Somebody who uses a screen reader or large text every day has tried it
