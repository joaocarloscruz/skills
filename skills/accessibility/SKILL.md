---
name: accessibility
description: Check or build web UI against WCAG 2.2 AA - keyboard, focus, screen readers, contrast, zoom, target size. Use for an accessibility review, or when building dialogs, menus, forms or custom controls.
---

# Accessibility

Automated checkers find missing labels and bad contrast. They can't tell whether someone can finish the task. Run one for leads, then do the task yourself.

## Do the task

1. **Unplug the mouse.** Finish the main journey with Tab, Shift+Tab, Enter, Space, arrows and Escape. You can always see where you are, the order makes sense, and nothing traps you.
2. **Dialogs and menus.** Focus moves in, stays in, and returns to what opened it. Escape closes it. The page behind is inert. `<dialog>` with `showModal()` does most of this.
3. **Fail a form on purpose.** The error names the field and the fix, is tied to it with `aria-describedby`, and gets announced or focused. What the user typed is still there.
4. **Read the accessibility tree.** Each control's name matches its visible label, with the right role and state. Say "tree checked", not "screen reader tested", unless you ran one.
5. **Zoom to 400%** on a 1280 px window, which is 320 px wide. Nothing is lost and nothing scrolls sideways, except tables, maps and code.
6. **Turn on reduced motion** and high contrast.

## Numbers people get wrong

| Rule | AA minimum |
|---|---|
| Text contrast (1.4.3) | 4.5:1. 3:1 only from 24 px, or 18.66 px bold. 18 px regular isn't large text |
| Controls, icons, chart parts (1.4.11) | 3:1 against what's next to them |
| Target size (2.5.8) | 24 by 24 px, or enough space around it. 44 px is AAA |
| Focus (2.4.11) | Not completely covered by a sticky header or banner |
| Login (3.3.8) | No memory or puzzle test without another way in. Let people paste and use password managers, and let a code field accept the whole code |

Don't round: 4.49:1 fails. Measure real rendered colors in each theme and state, including placeholder text and text over images. Disabled controls are exempt.

## Building

- Use the native element. A `<button>` already handles focus, Enter and Space, so adding key handlers fires it twice.
- ARIA changes what's announced, not what works. `role="menu"` promises arrow keys. A list of links in a nav isn't a menu.
- Put live regions in the page before the message arrives.
- Color is never the only signal.
- `display: none` hides from everyone, and `aria-hidden` on something focusable makes a silent tab stop.

**Reply:** what blocks someone from finishing first, then the rest. For each: who's affected, the exact state and element, the criterion, and the fix. List the pages and states you tested. A partial review can't claim conformance.

Sources: [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [ARIA patterns](https://www.w3.org/WAI/ARIA/apg/patterns/).
