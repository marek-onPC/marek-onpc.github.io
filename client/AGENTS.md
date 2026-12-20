# Project Rules & Context

## Priciples

- Follow the DRY priciple (Don't Repeat Yourself) to avoid code duplication and improve maintainability.
- Follow the KISS principle (Keep It Simple, Stupid) to keep the codebase
- Working code only, verify before committing. Avoid committing broken code or code that doesn't work as intended.
- If interpretation is needed, ask for clarification before proceeding. Avoid making assumptions that may lead to incorrect implementations.
- Touch only what task/prompt requires. Avoid making unrelated changes to the codebase to maintain focus and minimize potential issues.
- Keep communication direct and concise. Avoid unnecessary verbosity or ambiguity in messages to ensure clear understanding.
- Do not use emojis in code comments, commit messages, or documentation. Avoid using emojis to maintain a professional and clear communication style.

## Code changes and proposals

- When proposing code changes that touches multiple files, walk though those changes file by file, ask for acceptance for each file before proceeding to the next one. Avoid making large, sweeping changes without review to maintain code quality and minimize potential issues.
- Focus on the task at hand, avoid introducing unrelated changes or features. This helps maintain clarity and ensures that the codebase remains organized and manageable.

## Workflow & Documentation

- Before starting a new feature, read `ROADMAP.md` for current phase priorities.
- Check `SPEC.md` for exact API contracts and acceptance criteria before writing code.
- Never commit secrets or modify `.env` files.
- Always write unit tests for new features and ensure they pass before merging.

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
