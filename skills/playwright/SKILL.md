---
name: playwright
description: Drive or test a web app in a real browser with Playwright - reliable waits, locators, traces, flaky tests. Use when writing browser tests, checking a local app works, or fixing a flaky end-to-end test.
---

# Playwright

Most flakiness is a test that checks before the app is ready. Wait for the thing you're claiming.

## Waiting

- `await expect(locator).toHaveText('Saved')` retries until it's true. `expect(await locator.textContent()).toBe('Saved')` looks once. This is the most common bug in browser tests.
- Never `waitForTimeout`. Avoid `networkidle`: analytics and polling keep the network busy, and a quiet network doesn't mean the page rendered.
- Start waiting before the click that causes it: `const res = page.waitForResponse(...); await click(); await res`.
- A server-rendered button can be clicked before hydration, and nothing happens. Wait for a sign that it's interactive.

## Finding things

`getByRole` with a name, then `getByLabel`, then `getByText`, then a test ID. Look at the page before choosing, and don't guess selectors from the source. If a locator matches several, narrow it by its container. `.first()` hides the question.

## Proving

- "Saved" on screen proves the message. If persistence is the claim, reload and look again.
- Listen for `console` errors, `pageerror` and failed requests on every run.
- A screenshot says nothing about the keyboard. Press the keys.
- After writing a test, break the feature and watch it fail.

## Isolation

Each test makes its own data and passes alone and in any order. Log in once in a setup project and reuse `storageState`. Fake third parties with `page.route`, never your own API in an end-to-end test. Fix the clock with `page.clock` when dates matter.

Let `webServer` in the config start and stop the app. Set `reuseExistingServer: !process.env.CI`. If you start a server yourself, stop that process by its ID, never by port or name.

## When one is flaky

1. Get the rate: `--repeat-each=50`, then again with `--workers=1`. If it only fails in parallel, tests share data.
2. Open the trace of a failing run (`--trace on`) and find the step that acted too soon.
3. Fix the wait, the shared data or the app. A real user hits that race too, so check whether it's a product bug.

Passing on retry is still flaky. Don't add retries, longer timeouts or `force: true` to get it green.

Sources: [assertions](https://playwright.dev/docs/test-assertions), [locators](https://playwright.dev/docs/locators), [web server](https://playwright.dev/docs/test-webserver), [auth](https://playwright.dev/docs/auth).
