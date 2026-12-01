# Spec: Unit Testing Suite (FastAPI + Svelte 4)

## 1. Goal & Scope
- Goal: Establish reliable, fast unit test coverage for existing FastAPI endpoints/services and Svelte 4 components/stores/utilities without modifying production behavior.
- Rules:
  - Do NOT alter production application logic
  - When genuine bug is uncovered by a test - ask before changing production files.
  - All tests must run offline with zero external network or live database dependencies.

## 2. Backend Unit Tests (`FastAPI` + `pytest`)
- Framework & Tools: `pytest`, `httpx` (`AsyncClient` or `TestClient`), `unittest.mock`.
- Directory Structure (when writing test cases, write only under `tests/` folder):
  - view (outer layer, API endpoints) - `./views/`
  - domain (business logic) - `./domain/`
  - helpers (utility functions) - `./helpers/`
  - tests (unit tests) - `./tests/`
  - schemas (data validation and serialization) - `./schemas.py`
- Required Test Cases per Endpoint / Service:
  - Happy Path: Valid payload/params return expected `200`/`201` status and exact JSON schema.
  - Validation Errors: Missing or invalid fields return `422 Unprocessable Entity`.
  - Edge / Error Cases: Missing resources return `404`; unauthorized requests return `401`/`403` (if auth exists).
  - Business Logic: Pure helper/service functions tested directly with boundary inputs (empty lists, nulls, max lengths).

## 3. Frontend Unit Tests (`Svelte 4` + `Vitest`)
- Framework & Tools: `vitest`, `vi.fn()` / `vi.spyOn()`.
- Directory Structure: Co-locate tests next to source files (`Component.svelte` -> `Component.test.ts`, `store.ts` -> `store.test.ts`)
- Isolation & Mocking:
  - Mock `fetch` or API client modules (`vi.mock('$lib/api')`) so components never hit a real backend.
  - Call `cleanup()` (or rely on Testing Library auto-cleanup) between tests to prevent DOM leakage.
- Required Test Cases per Component / Store:
  - Initial Render: Component mounts without errors and displays expected default text/elements.
  - Props & Reactive States: Passing different props or updating Svelte writable/derived stores updates the rendered DOM (`$: ` reactive statements).
  - User Interactions: Clicking buttons, typing in inputs, and submitting forms trigger expected callbacks/API calls (`fireEvent` / `userEvent`).
  - Async States: Loading indicator appears while API promise is pending; error message renders when API rejects; empty state renders on `[]`.

## 5. Acceptance Criteria (Definition of Done)
- [ ] Backend test suite passes cleanly (`APP_TYPE=fastapi poetry run python -m pytest . -vv` exits with code `0`).
- [ ] Frontend test suite passes cleanly (`yarn test` exits with code `0`).
- [ ] Frontend linting andtypecheck passes with zero errors (`yarn format && yarn check && yarn lint`).
- [ ] Zero real network calls or live database writes occur when running tests.
