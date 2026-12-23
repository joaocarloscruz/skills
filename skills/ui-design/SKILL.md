---
name: ui-design
description: Decide how a screen should look, read and behave before or while building it - hierarchy, layout, type, color, states, copy. Use for new pages, redesigns, or when a UI looks generic.
---

# UI design

Left alone, a model designs the average of everything it has seen: a centered hero, three cards, a purple gradient, rounded everything. The way out is specifics about this product and this user.

## Decide first

1. **Who, doing what, in what situation.** "An on-call engineer at 3 am finding which deploy broke checkout" makes decisions. "Modern and clean" doesn't.
2. **The one thing this screen is for.** It gets the strongest position, and everything else gets quieter.
3. **What exists.** Read the tokens, components and neighboring screens. On an established product, matching them is the design.
4. **For something new, one idea from the subject's own world:** its materials, documents, instruments, vocabulary. Spend the boldness there and keep the rest plain. If the page would work for another company with the logo swapped, it isn't done.

Read `references/product-ui.md` for tools people use every day. Read `references/marketing-ui.md` for pages that have to persuade.

## Rules that hold up

- Order by size, weight, position and space before boxes and color. Most cards can lose their border.
- Few sizes, clearly different. Two weights. Body lines of 45 to 75 characters.
- Space inside a group is smaller than the space between groups.
- One accent color, for what you want pressed. Gray text still has to pass contrast.
- Numbers in tables line up: right-aligned, with tabular figures.
- Motion shows where something came from or went, in 100 to 300 ms, and respects reduced motion.

## Every state

Empty (say what goes here and how to start), loading, partial, error (say what happened and what to do), no permission, and too much: a 60-character name, 10,000 rows, German. Design with real content. Lorem ipsum hides every problem.

## Words

Buttons say what happens: "Delete project", not "Confirm". Use the same word for a thing everywhere. Errors don't blame or apologize, they say how to fix it.

## Look at it

Render it and take screenshots at 375 px and at 1440 px, in each theme. Squint: what's first? Is that the one thing? Then remove something. For a new direction, build two or three that really differ and compare them side by side.

**Reply:** the direction in two sentences, the screenshots, what you rejected, and product questions left open.
