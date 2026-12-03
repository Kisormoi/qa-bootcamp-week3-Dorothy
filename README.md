# QA Bootcamp: Week 3 Dorothy

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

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

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```
### Week 3 Day 12 – SQL and Python basics

 **_SQL Data Quality (sql/data-quality.sql)_**

Contains SQL queries used to check the rules and find the rows that violet it. If the query returns no rows , the data passes the check.

 **_Python Basics (python_basics/)_**

Contains Python exercises covering conditional statements, dictionaries and functions.

 **_Profile Validator (src/profile_validator.py)_**

A Python implementation of the Week 2 TypeScript profile validator.

The is_notified(user) function safely checks a user's notification settings. It returns the notification value when available and defaults to False when settings or notifications are missing.

**_How to run the profile validator:_**

python src/profile_validator.py

**_Expected output:_**

Dorothy: True
Kisormoi: False
DKisormoi: False

### Week 3 Day 13 – SQL and Python basics

- Added tests on the sql 5 data rules
- API test with fixtures - adding product to cart and a missing quantity rejected with error 422
- First api test 
- test on validator - pytest
- Training tests on pytest - test_pytest_basics.py

## Week 3 Day 13 

Run the regression tests in the tests/ directory using:

 - pytest

Run today's experiments in the experiments/ directory using:

- pytest experiments/