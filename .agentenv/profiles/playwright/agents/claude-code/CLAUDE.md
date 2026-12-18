## Playwright browser testing

- Work from `playwright/` and inspect `package.json` before running scripts.
- Run browser tests with `npx playwright test`; focus a spec with `npx playwright test <spec-path>`.
- The suite checks visible turn progression and the gutter, one-pin, and five-pin spare games.
- When browser binaries are missing, install them with `npx playwright install`. Include the failing spec and report location when a test fails.
