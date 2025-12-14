Insider QA jobs test suite

This project contains an automated test (pytest + Playwright) that follows the user scenario to validate Insider careers QA roles filtering and navigation.

## Setup

### Prerequisites
Python 3.9+ (3.10+ recommended)

### Install

1) Create a virtualenv and install Python dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Install Playwright browsers:

```bash
playwright install
```

## Run tests

### Run in Chromium

```bash
pytest -q --run-browser=chromium
```

### Run in Firefox

```bash
pytest -q --run-browser=firefox
```

### Headed mode (UI visible)

```bash
pytest -q --run-browser=chromium --run-headed
```

## Notes
- Tests follow Page Object Model in `pages/`.
- On failure a screenshot is saved to `screenshots/`.
- First run on a new machine may take longer because Playwright installs browsers.
