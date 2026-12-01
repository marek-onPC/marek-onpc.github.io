# Project Rules & Context

## Tech Stack & Commands
- Runtime: Node.js 22.14 + TypeScript (strict mode) 5.0.0
- Framework: Svelte 4.2.7
- Tooling: Vite 5.0.0, ESLint 9.0, Prettier 3.1.0
- Test: `yarn test` (run before finishing any task)
- Lint: `yarn format && yarn check && yarn lint`

## Code changes and proposals
- Always write unit tests for new features and ensure they pass before merging.
- Always write typed code and ensure type checks pass before merging.

## File paths and structure
- components (UI components) - `./src/components/`
- lib, utils, storage (utility functions) - `./src/lib/`
- views, routes (pages, layouts, and route handlers) - `./src/routes/`
- tests must be located in the same directory as the code they are testing, with a `.test.ts` suffix (e.g., `./src/routes/example.test.ts` for `./src/routes/example.ts`).
