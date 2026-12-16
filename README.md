# End-to-End QA Automation Framework

[![QA Automation Tests](https://github.com/Krishna435348/end-to-end-qa-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/Krishna435348/end-to-end-qa-automation/actions/workflows/tests.yml)

## Project Overview

An end-to-end QA automation framework built using Python, Playwright, Pytest, Requests, Postman, and OpenAPI.

This project demonstrates UI automation, REST API testing, schema validation, reusable Page Object Model design, automated test reporting, and Continuous Integration using GitHub Actions.

## Tech Stack

- **Language:** Python
- **UI Automation:** Playwright
- **Test Framework:** Pytest
- **API Testing:** Requests
- **API Test Design:** Postman
- **API Documentation:** OpenAPI 3.0.3
- **Schema Validation:** JSON Schema
- **CI/CD:** GitHub Actions
- **Reporting:** Pytest HTML Reports

## Project Structure

```text
end-to-end-qa-automation/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── api/
│   ├── test_api.py
│   └── test_schema.py
│
├── docs/
│   └── openapi.yaml
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Automated Test Coverage

### UI Automation — Playwright

- Successful login
- Invalid login validation
- Product display verification
- Add product to cart
- Remove product from cart
- Checkout with valid details
- Checkout validation for missing fields
- Complete purchase workflow

**Total: 9 UI tests**

### API Testing — Pytest + Requests

- Retrieve all posts
- Retrieve a single post
- Invalid post response validation
- Response structure validation
- Response data type validation
- Create post
- Response time validation

**Total: 7 API tests**

### API Schema Validation

- Validate a single post response against the OpenAPI schema.
- Validate all post responses against the OpenAPI schema.

**Total: 2 schema tests**

### Postman Testing

A separate Postman collection contains 3 requests and 6 response assertions covering successful retrieval, invalid requests, and post creation.

## Test Execution Results

| Test Category | Passed |
|---|---:|
| UI Automation | 9 |
| API Testing | 7 |
| Schema Validation | 2 |
| **Total Python Tests** | **18** |

GitHub Actions CI workflow successfully executed.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Krishna435348/end-to-end-qa-automation.git
cd end-to-end-qa-automation
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright Chromium:

```bash
python -m playwright install chromium
```

## Run Automated Tests

Run the complete test suite:

```bash
python -m pytest
```

Run only UI tests:

```bash
python -m pytest tests/
```

Run API tests:

```bash
python -m pytest api/
```

Run schema validation tests:

```bash
python -m pytest api/test_schema.py
```

## Test Reports

HTML test reports are configured through Pytest HTML.

After execution, the report is generated at:

```text
reports/report.html
```

GitHub Actions also uploads the HTML report as a workflow artifact.

## Continuous Integration

GitHub Actions automatically runs the automated test suite when code is pushed to the `main` branch or a pull request targets `main`.

The workflow:
1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Installs Playwright Chromium.
5. Executes automated tests.
6. Uploads the HTML test report.

## Applications Under Test

- **UI:** SauceDemo — https://www.saucedemo.com/
- **API:** JSONPlaceholder — https://jsonplaceholder.typicode.com/

## Author

**QA Automation Portfolio Project**

GitHub: https://github.com/Krishna435348