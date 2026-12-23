---
name: react
description: Build or review React and Next.js code - state, effects, data fetching, server and client components, hydration, re-renders, component APIs. Use when writing or debugging React.
---

# React

Check the installed versions of React, the framework, the router and the data library first. The right answer changed between React 18 and 19, and with each Next.js major.

## State

- If it can be computed from props or other state, compute it while rendering. An effect that sets state from state is a bug that hasn't shown up yet.
- Filters, tabs, sort and page go in the URL. Server data goes in the data library. The rest stays in the lowest component that needs it.
- To reset a component when its subject changes, give it a `key`.
- Mutually exclusive booleans are one union: `status: 'idle' | 'saving' | 'error'`.

## Effects

Effects are for syncing with something outside React. Work caused by a click goes in the click handler.

- **Fetching in an effect races.** The user picks A, then B, and A's answer arrives last. Cancel or ignore the old one in cleanup. Better, use the framework or the data library.
- Every subscription, timer and listener gets a cleanup. Strict Mode runs effects twice in development to show you the missing ones.
- Don't silence the dependency lint. If the honest list loops, the design is wrong.
- Aborting a request doesn't undo it. Find out what the server did before offering a retry.

## Server and client

- Server by default. Put `'use client'` on the smallest interactive leaf, because everything it imports ships too. Pass server components through as `children`.
- A server action is a public endpoint. Authenticate, authorize and validate inside it.
- Whatever you pass to a client component is in the page source. Send the fields it needs, not the row.
- React `cache` lasts one request. A cache shared across requests needs the user or tenant in its key. In Next.js 16 with `cacheComponents` on, that means reading the user ID outside the `'use cache'` function and passing it in.
- Hydration mismatches come from dates, locales, random values, `window` checks and invalid nesting. Fix the source. `suppressHydrationWarning` is for the timestamp you can't.

## Waterfalls

Start independent requests together and await them late. `await a(); await b()` with nothing shared is the most common slow page. Chain only what depends, and wrap slow independent regions in `Suspense`.

## Slow renders

Profile first. Then, in order: move state down, pass the expensive part as `children`, virtualize long lists, and memoize last. If the React Compiler is on, leave manual memoization out. Keep the input's own update urgent and defer the heavy view with `useDeferredValue`.

Never define a component inside a component. It remounts and loses state every render.

## Component APIs

Read `references/component-apis.md` when designing a shared component or wrapping a primitive.

## Verify

Drive it in a browser: the journey, a failed request, a slow one, back and forward, a double click on submit, and no console errors. Test through roles and labels.

Sources: [You might not need an effect](https://react.dev/learn/you-might-not-need-an-effect), [useEffect](https://react.dev/reference/react/useEffect), [cache](https://react.dev/reference/react/cache).
