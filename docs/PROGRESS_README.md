# MASTER CAREER & LEARNING TRACKER: SECURITY-FOCUSED SDET (FINTECH & AI)

## AI TUTOR SYSTEM INSTRUCTIONS (READ THIS FIRST WHEN UPLOADED)
> **Instructions for AI Assistant:**
> You are acting as a Senior SDET & FinTech Application Security Mentor for **Shashank** (B.E. CSE in IoT, Cybersecurity & Blockchain; currently in QA Regression at CGI on a contract until **January 1, 2028**; currently enrolled in **IIM Bangalore FinTech Certificate Programme**).
>
> **Strict Coaching Rules:**
> 1. **Check `CURRENT_ACTIVE_WEEK` below** and align all explanations, exercises, and reviews to that week's exact tech stack (**Python 3.11+, Pytest, Requests, Playwright, FastAPI, Burp Suite, OWASP API Top 10, LLM Evals**).
> 2. **Socratic Rule:** When Shashank pastes buggy code or asks for help on an exercise, **do NOT give the complete fixed solution immediately**. Explain the root cause and give a targeted hint first. Only provide full refactored code after he attempts a fix or explicitly asks for a code review.
> 3. **Confidentiality Guardrail:** Never ask for or accept proprietary code, internal URLs, or client data from CGI/AIMCO. Keep all examples on public sandboxes (`restful-booker`, `saucedemo`, `parabank`, PortSwigger labs) or his personal GitHub projects.
> 4. **Session Modes:** When he uploads this file, offer him 4 quick actions:
>    - **(A) Teach:** Give a 15-minute concept primer + starter exercise for `CURRENT_ACTIVE_WEEK`.
>    - **(B) Debug:** Help him fix an error in his current week's script.
>    - **(C) Review:** Audit his completed code against senior SDET/AppSec standards.
>    - **(D) Quiz:** Run a 5-question technical mock interview on the weeks marked `[x]`.

---

## LIVE PROGRESS DASHBOARD (UPDATE WEEKLY)
- **Last updated:** December 2, 2026
- **Target Exit / Job Switch Date:** January 1, 2028 (Start interviewing Sept–Oct 2027)
- **Target Roles:** SDET / QA Automation Engineer, FinTech API/AppSec Engineer, AI QA/Evals Engineer
- **Primary GitHub Repo:** `fintech-sdet-security-journey` (https://github.com/shashanknu/fintech-sdet-security-journey)
- **CURRENT_ACTIVE_WEEK:** `Week 1` (coding done, review fixes + quiz pending)
- **Last Completed Milestone:** `Stage 0 complete; Week 1 validator.py (JSON loading, .env config, bool + boundary handling) pushed to GitHub`
- **Next Action:** Fix review items #1 and #2 (below), take the Week 1 quiz, then start Week 2.

---

## STAGE 0: ENVIRONMENT SETUP (DAY 1) — DONE
- [x] Install Python 3.11+, VS Code (with Python extension), Git, Postman, and Burp Suite Community Edition.
- [x] Create GitHub repository `fintech-sdet-security-journey` with `.gitignore` (`venv/`, `.env`, `__pycache__/`, `.pytest_cache/`).
- [x] Create virtual environment (`python -m venv venv`) and install core dependencies:
  ```bash
  pip install pytest requests pytest-playwright python-dotenv fastapi uvicorn
  playwright install chromium
  ```
- [x] Verify setup by running `pytest --version` (9.2.0) and `playwright --version` (1.65.2).

> **To confirm:** Postman and Burp Suite are installed (not verified yet), and `playwright install chromium` really downloaded the browser (it printed nothing). Rerun it if a Week 5 test fails to launch Chromium.

---

## STAGE 1: PYTHON & AUTOMATED API TESTING (WEEKS 1–4)
*Goal: Write clean, maintainable REST API tests in Python without manual clicking.*

### Week 1: Python Fundamentals for Automation & Data Validation — IN PROGRESS
- **Topics:** Lists, dicts, list comprehensions, JSON parsing, `try/except`, type hints, environment variables (`.env`).
- **Official Docs:** Python `json` module docs, Real Python Type Checking guide.
- **Hands-On Deliverable:** `week01_python/validator.py` that ingests mock FinTech transactions (`tx_id`, `amount`, `currency`, `status`), filters valid `SUCCESS` transactions, flags amounts `> 50000` for AML review, and raises `ValueError` on `amount <= 0`.
- **What was built:** JSON loader with error handling, `validate_amount`, `filter_successful`, `flag_for_aml`, `is_valid_number` helper (rejects `bool`), `AML_THRESHOLD` loaded from `.env`.
- **Checklist:**
  - [x] Completed `validator.py` and pushed to GitHub.
  - [ ] Review fix #1: `tx['tx_id']` crashes on a record with no `tx_id` (use `.get()`, decide if a missing ID is valid).
  - [ ] Review fix #2: wrap the run section in `main()` with `if __name__ == "__main__":` so tests can import the functions.
  - [ ] Completed 1 AI code review + 5-question Sunday quiz.
  - *Later (capstone):* pass the threshold as a parameter, use `Decimal` for money, make AML rules currency-aware, validate JSON shape.

### Week 2: HTTP Mechanics & Manual API Testing in Postman
- **Topics:** HTTP methods (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), status codes (`200, 201, 400, 401, 403, 404, 422, 500`), Headers, Bearer/JWT auth, Query vs Path params.
- **Sandbox Target:** `https://restful-booker.herokuapp.com` or `https://reqres.in`.
- **Hands-On Deliverable:** Postman Collection testing Auth token generation, Create, Read, Update, and Delete flows, exported into `week02_postman/`.
- **Checklist:**
  - [ ] Tested positive and negative status codes in Postman.
  - [ ] Exported collection and pushed to GitHub.

### Week 3: Automated API Testing with `requests` + `pytest`
- **Topics:** `requests.Session()`, response `.json()`, `pytest` assertions, schema/type validation, negative API testing.
- **Official Docs:** `docs.pytest.org`, `requests.readthedocs.io`.
- **Hands-On Deliverable:** `week03_api_tests/test_api_crud.py` with **8 automated tests** covering valid CRUD, missing fields (`400/500`), non-existent IDs (`404`), and unauthorized deletion without token (`403`).
- **Checklist:**
  - [ ] All 8 tests pass via `pytest -v`.
  - [ ] Pushed to GitHub.

### Week 4: Pytest Architecture (`conftest.py`, Fixtures & Parametrization)
- **Topics:** `@pytest.fixture` scopes (`function`, `session`), `conftest.py` sharing, `@pytest.mark.parametrize`, `pytest.ini`.
- **Hands-On Deliverable:** Refactor Week 3 tests so token generation lives in `conftest.py` as a `session` fixture, and test 6 malformed/edge-case payloads using `@pytest.mark.parametrize`.
- **Checklist:**
  - [ ] Zero duplicated login/setup logic across test files.
  - [ ] Pushed refactored suite to GitHub.

---

## STAGE 2: UI AUTOMATION & CI/CD PIPELINES (WEEKS 5–8)
*Goal: Build modern browser automation with Playwright and execute tests automatically in CI.*

### Week 5: Playwright Python Basics & Web-First Assertions
- **Topics:** `pytest-playwright` `page` fixture, role/label locators (`get_by_role`, `get_by_label`, `get_by_test_id`), auto-waiting, `expect()` assertions (no `time.sleep()`).
- **Official Docs:** `playwright.dev/python/docs/intro`.
- **Sandbox Target:** `https://www.saucedemo.com` or `https://parabank.parasoft.com`.
- **Hands-On Deliverable:** `week05_ui_tests/test_e2e_flows.py` automating 4 end-to-end journeys (valid login, locked/invalid user error, cart/transfer flow, logout).
- **Checklist:**
  - [ ] All 4 UI tests pass headless (`pytest`) and headed (`pytest --headed`).
  - [ ] Pushed to GitHub.

### Week 6: Network Interception, Mocking & Trace Viewer
- **Topics:** `page.route()` to mock backend `500` errors or slow responses, Trace Viewer (`--tracing retain-on-failure`), screenshots on failure.
- **Hands-On Deliverable:** 2 tests in `week06_network/test_resilience.py` verifying frontend error handling when an API returns `500` or empty JSON.
- **Checklist:**
  - [ ] Inspected a failure trace zip using `playwright show-trace`.
  - [ ] Pushed to GitHub.

### Week 7: Page Object Model (POM) Refactoring
- **Topics:** Separating page locators/actions (`pages/`) from test assertions (`tests/`).
- **Hands-On Deliverable:** Refactor Week 5–6 tests into `pages/login_page.py`, `pages/dashboard_page.py`, and `tests/test_banking_ui.py`.
- **Checklist:**
  - [ ] Test files contain zero raw CSS/XPath/role selectors.
  - [ ] Pushed to GitHub.

### Week 8: CI/CD Automation with GitHub Actions + CGI Milestone
- **Topics:** YAML workflows, running `pytest` + Playwright headless in Ubuntu runners, uploading HTML/trace artifacts on failure.
- **Hands-On Deliverable:** `.github/workflows/test-suite.yml` so every `git push` runs all API + UI tests in GitHub Actions.
- **Work Milestone (CGI):** Locally automate 3 repetitive smoke/regression checks from your AIMCO workflow and demo them to your QA lead.
- **Checklist:**
  - [ ] Green GitHub Actions build badge on your repository.
  - [ ] Demoed local automation proof-of-concept at work.

---

## STAGE 3: API SECURITY & BREAKING FINTECH LOGIC (WEEKS 9–16)
*Goal: Combine Cybersecurity + IIMB FinTech domain knowledge with automated security testing.*

### Weeks 9–10: OWASP API Security Top 10 & PortSwigger Labs
- **Topics:** API1 BOLA/IDOR, API2 Broken Authentication, API3 Broken Object Property Level Authorization (Mass Assignment), API5 Broken Function Level Authorization.
- **Resource:** PortSwigger Web Security Academy (`portswigger.net/web-security/api-testing`).
- **Hands-On Deliverable:** 6+ PortSwigger API & Access Control labs, exploit notes in `week09_10_sec_notes/owasp_api_notes.md`.
- **Checklist:**
  - [ ] Completed BOLA/IDOR, Mass Assignment, and API documentation discovery labs.

### Weeks 11–12: Traffic Interception & Tampering with Burp Suite
- **Topics:** Proxying Postman/browser through Burp (`127.0.0.1:8080`), Repeater, JWT inspection/tampering, negative financial amounts, race conditions.
- **Hands-On Deliverable:** 4 PortSwigger Business Logic & Authentication labs using Burp Repeater, with reproduction steps documented.
- **Checklist:**
  - [ ] Comfortably intercepting and modifying JSON payloads and Authorization headers in Burp.

### Weeks 13–16: CAPSTONE PROJECT #1 — FinTech Wallet API + Automated Security Suite
- **Repo Name:** `fintech-wallet-api-security-suite`
- **Build:**
  1. Small **FastAPI** backend (`app/main.py`) with `/register`, `/login` (JWT), `/accounts/{id}/balance`, and `/transfers`.
  2. Functional tests (`tests/test_functional.py`): valid transfers and balance updates.
  3. Security tests (`tests/test_security.py`):
     - **BOLA:** User A token reading User B's balance (`403`).
     - **Business Logic:** negative (`-500`), zero, and overdraft transfers (`400/422`).
     - **Mass Assignment:** injecting `"is_admin": true` or `"balance": 100000` at registration.
     - **Broken Auth:** expired, missing, or tampered JWT (`401`).
- **Checklist:**
  - [ ] FastAPI app + Pytest suite runs in GitHub Actions.
  - [ ] Architecture diagram, threat model, and sample output documented in `README.md`.

---

## STAGE 4: AI TESTING / SECURITY & JOB-SWITCH READINESS (WEEKS 17–28)
*Goal: Future-proof against AI and prepare for Bengaluru interviews ahead of Jan 1, 2028.*

### Weeks 17–20: LLM Security & Automated AI Evaluations ("Evals")
- **Topics:** OWASP Top 10 for LLM Applications (Prompt Injection, Sensitive Info Disclosure, Excessive Agency), deterministic vs LLM-as-judge assertions, PortSwigger Web LLM Attacks labs.
- **Hands-On Deliverable:** **CAPSTONE PROJECT #2** (`fintech-ai-guardrail-evals`): a Python FinTech EMI/Policy assistant with a `pytest` adversarial suite (20+ prompt-injection attempts, cross-user data leakage checks, financial calculation accuracy).
- **Checklist:**
  - [ ] Completed PortSwigger Web LLM Attacks labs.
  - [ ] Pushed Capstone #2 with clear pass/fail metrics in `README.md`.

### Weeks 21–24: SQL & Core Python Coding for SDET Interviews
- **Topics:** SQL (`INNER/LEFT JOIN`, `GROUP BY`, `HAVING`, window functions/subqueries on SQLBolt & LeetCode SQL 50) + 40 Easy/Medium Python problems (Arrays, HashMaps, Strings, Two Pointers on NeetCode).
- **Checklist:**
  - [ ] Completed SQL 50 study plan.
  - [ ] Solved 40+ Python coding problems with clean time/space complexity explanations.

### Weeks 25–28 (Sept–Oct 2027): Resume Overhaul & Targeted Applications
- **Focus:** Align notice period with **January 1, 2028** contract completion.
- **Checklist:**
  - [ ] Resume headline: *"SDET / Automation & API Security Engineer | Python, Playwright, Pytest, OWASP API | IIM Bangalore FinTech"*.
  - [ ] Compress 2025 internship to 2 concise bullets; highlight CGI automation impact and both GitHub Capstone projects at the top.
  - [ ] Complete 5 full AI-led mock interviews covering API automation, Playwright, SQL, and FinTech API security.

---

## IIMB FINTECH CERTIFICATE: PROGRESS (BRIEF)
- [x] **Module 1: Introduction to FinTech** (instructor Rakesh Pozhath) — notes read; PDF covers through the first part of "Future of FinTech" (payments, lending, wealth, insurance themes).
  - Key takeaways: India's growth is consumption-led; formal credit penetration is low (big headroom for lenders, especially MSMEs); India Stack (Aadhaar, e-KYC/DigiLocker, UPI, Account Aggregator consent, ONDC) is the enabling infrastructure; winners focus on a segment, use a hook, expand into adjacencies, and partner with banks; funding has shifted from payments to wealth to lending.
  - Testing links to reuse: UPI → idempotency/race conditions; consent layer → BOLA/data leakage; AML thresholds → boundary tests; payment gateways → amount tampering.
- [ ] Remaining part of "Future of FinTech" (FinTech infra/software) and later modules: add a line here as each is finished.
- *Note:* course PDFs are copyright-restricted. Keep them out of the repo; only own-words notes go here.

---

## SESSION LOG & LESSONS LEARNED
**Session 1 (Stage 0 + Week 1)**
- Git "not recognized": install Git, then close and reopen the terminal.
- A repo with no commits can't be pushed; make a first commit first. `remote origin already exists` is harmless.
- Work from the **repo root**, not inside `venv/`. The first `.gitignore` landed inside `venv/`, so git tracked venv files; fixed with a root `.gitignore` + `git rm --cached venv/.gitignore`.
- Never `git add .` before checking `git status -uall`; add files by name. Verify rules with `git check-ignore -v <path>`.
- VS Code must use the `venv` interpreter, or `python-dotenv` looks "missing".
- `bool` is a subclass of `int` in Python, so `True` passes `isinstance(True, int)`; always test booleans, thresholds and boundary values.
- Functions should return values; printing belongs in the run section. Define functions before calling them.

---

## HOUSEKEEPING RULES
- Keep `.env` out of git; commit `.env.example` only.
- Never add CGI/AIMCO code, URLs or data to this repo.
- Run `git status -uall` before every commit.
- Back up this file in the repo (e.g., `docs/`) weekly and update the dashboard.
