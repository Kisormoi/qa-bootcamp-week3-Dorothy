# QA Bootcamp: Week 3 Dorothy

This repository contains my week 3 QA Bootcamp exercises . It covers SQL data quality checks , python fundamentals, API testing, pytest and AI feature testing

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | sql-data-check.sql. |
| `python_basics/` | conditional.py, dictionary.py, function.py |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | conftest.py, test_api_get_products.py, test_api.py, test_capstone_api.py, test_capstone_shop_data_data.py, test_cart.py, test_profile_validato.py, test_pytest_basics.py, test_shop_data.py |

## Requirements

- Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).
- pip
- Git

## Project SetUp

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Running the tests
The project uses pytest to run automated tests.

Run all regression tests

pytest tests/test_setup.py -v
```bash
pytest tests/ -v
```
Run a specific test file
```bash
pytest tests/test_setup.py -v
```
Run experimental tests separately

```bash
pytest experiments/ -v
```

The regression tests in tests/ and experimental tests in experiments/ are run separately to keep experimental checks from affecting the main regression suite.

The pytest.ini configuration adds src to the Python path, allowing tests to import application functions directly.

Example:

- from chatbot import ask, all_answers
- from agent import run_agent

## Expected Test Failures

Some tests may be marked as expected failures using @pytest.mark.xfail(strict=True) when they cover known defects.
With strict=True, pytest fails the test suite if a test marked as an expected failure unexpectedly passes. This is useful because it alerts us when a known defect may have been fixed and the test's marker needs reviewing.

Expected failures documented with their test names and the reasons they fail.

|Test | Expected result | Reason|
|---|---|---|
|test_order_total_amount_must_match_sum_of_its_order_item_costs | XFAIL |Order 57 records 477.90, but its calculated item total is 467.90. Difference: 10.00|
|test_every_order_has_atleast_one_item | XFAIL |orders 11 and 36 have no order items|
|test_every_order_item_has_atleast_one_quantity | XFAIL | 4 order items have o or negative quantities|
|test_no_two_customers_share_an_email_address | XFAIL | 4 customer records share duplicated email address - two emails were duplicated|
|test_every_order_has_a_customer | XFAIL | 3 orders referenced non existing customers|

## Week 3 Progress and Deliverables

## Week 3 Day 12 – SQL and Python Basics

*SQL Data Quality (sql/data-quality.sql)*

Contains SQL queries used to check database rules and identify records that violate them. If a query returns no rows, the data passes that particular check.

*Python Basics (python_basics/)*

Contains Python exercises covering:
- Conditional statements.
- Dictionaries.
- Functions.

*Profile Validator (src/profile_validator.py)*

A Python implementation of the Week 2 TypeScript profile validator.

- The is_notified(user) function safely checks a user's notification settings. It returns the notification value when available and defaults to False when settings or notifications are missing.

*How to run the profile validator:*

```bash
python src/profile_validator.py
```

Expected output:

Dorothy: True
Kisormoi: False
DKisormoi: False

## Week 3 Day 13 – SQL, Python and API Testing

Work completed:

- Added SQL checks for five database quality rules.
- Created API tests using pytest fixtures.
- Tested adding products to a cart.
- Tested missing quantity validation and the expected HTTP 422 response.
- Created the first API test.
- Tested the profile validator using pytest.
- Practised pytest fundamentals in test_pytest_basics.py.

## Week 3 Day 14 – Regression and Experimental Testing

- Ran regression tests separately from experimental tests.
- Organised experimental checks in the experiments/ directory.
- Used pytest to execute tests from the two directories independently.
- Run regression tests:
- Run experimental tests:
```bash
  pytest experiments/
```

## Week 3 Day 15 – Capstone

The capstone focused on:

- Toolshop Cart API.
- Shop Database (data/shop.db).
The selected assessment areas and test coverage are documented in the relevant deliverables.
