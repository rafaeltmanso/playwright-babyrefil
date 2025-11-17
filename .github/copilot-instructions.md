<!-- .github/copilot-instructions.md - Guidance for AI coding agents working on this repo -->

# Playwright Pytest — Agent Instructions

This repository contains a small Playwright + pytest E2E test boilerplate (Python). The goal of these instructions is to help an automated coding agent be productive quickly by highlighting the repository's structure, conventions, and concrete examples.

Key facts (quick):
- Tests live under `playwright/e2e/` and are annotated with `@pytest.mark.e2e`.
- Shared fixtures/config are expected in `playwright/conftest.py` (not present in this snapshot) and `pytest.ini` sets `pythonpath = .`.
- Test data constants are in `Support/test_data.py` and flows/helpers are in `playwright/e2e/flows.py`.
- The README (`Readme.md`) contains recommended commands for installing deps and running tests; prefer those commands when adding or documenting workflows.

What to do when editing tests or helpers:
- Follow existing test style: synchronous Playwright API (`from playwright.sync_api import expect`) and use `page.get_by_role` / `page.get_by_text` selectors as in `playwright/e2e/flows.py`.
- Reuse helpers in `playwright/e2e/flows.py` when implementing new scenarios. Example: use `go_to_plan_selection(page)` then `select_essential_plan(page)` rather than duplicating navigation steps.
- Put stable test data in `Support/test_data.py` (add new constants there rather than hardcoding in tests).
- Mark E2E tests with `@pytest.mark.e2e` so they can be filtered with `pytest -m e2e`.

Project-specific conventions and patterns:
- Synchronous Playwright API (not async). Use `page` fixture in tests and the `expect` helper from `playwright.sync_api`.
- Prefer semantic selectors by role and visible text: `get_by_role(...).click()` / `get_by_text(...)` for assertions.
- Flow helpers accept `page: Page` and are kept in `playwright/e2e/flows.py` — add new cross-test helpers there.
- Test data is centralized in `Support/test_data.py` (BASE_URL, card numbers, CEP, etc.). Update this file for environment-independent values.

Build / test / debug commands (concrete):
- Install dependencies: `pip install -r requirements.txt`
- Install browsers for Playwright: `playwright install`
- Run all tests: `pytest`
- Run only E2E tests: `pytest -m e2e`
- Run headed (visual) mode: `pytest --headed` or set `HEADLESS=false` / `PWDEBUG=1` for inspector
- Run a single test function: `pytest playwright/e2e/test_navigation.py::test_ct007_back_button_navigation`

Files to reference when changing behavior or adding features:
- `Readme.md` — contains recommended commands and environment hints.
- `pytest.ini` — sets `pythonpath = .` and test markers; update markers if you add categories.
- `playwright/e2e/flows.py` — shared navigation and page-interaction helpers.
- `Support/test_data.py` — central test constants and URLs.
- `playwright/e2e/*.py` — test suite examples: follow naming and marker conventions.

Integration points and external dependencies:
- This project expects Playwright (browsers) to be installed locally via `playwright install`.
- No CI config is present in the snapshot; if you add CI, ensure `playwright install` runs before tests and consider `--headed` vs headless behavior.

Common pitfalls to avoid (based on repo):
- Do not switch to async Playwright APIs without updating fixtures and imports; tests currently use sync API.
- Avoid hard-coding BASE_URL in tests — use `Support/test_data.py`.
- Don't change test selectors to brittle XPaths unless necessary; prefer role/text selectors already used.

If you touch test configuration:
- Update `pytest.ini` if you add new markers or change `testpaths`.
- If adding fixtures, create or update `playwright/conftest.py` (currently expected but not present in this snapshot).

Example edits an agent might make (concrete):
- Add a new helper in `playwright/e2e/flows.py` that performs a full subscription flow using existing helpers and `Support/test_data.py` values.
- Add a new E2E test file `playwright/e2e/test_subscription_flow.py` with `@pytest.mark.e2e` that uses `go_to_personal_data_with_essential_plan(page)` and `fill_valid_card(page, holder_name='QA Bot')`.

When unsure, prefer minimal, local changes and run tests (`pytest -q`) to validate.

Questions for the repo owner / next steps:
- Where is `playwright/conftest.py` in the canonical repo? If missing, should the agent create a minimal one that provides `page` fixture and browser options?
- Should we add CI config (GitHub Actions) to run `playwright install` and `pytest -m e2e` on pushes/PRs?

---
If this file is outdated or you want additional detail (fixtures, CI snippets, or a conftest template), tell me which area to expand.
