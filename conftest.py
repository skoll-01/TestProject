import os
from datetime import datetime
import pytest
from playwright.sync_api import sync_playwright


def pytest_addoption(parser):
    # use a unique option name to avoid conflicts with other plugins
    parser.addoption("--run-browser", action="store", default="chromium", help="Browser to run tests: chromium or firefox")
    parser.addoption("--run-headed", action="store_true", default=False, help="Run browser in headed (non-headless) mode")
    parser.addoption("--run-slowmo", action="store", default="0", help="Slow down Playwright operations (ms), useful for debugging")


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance, request):
    browser_name = request.config.getoption("--run-browser")
    headed = bool(request.config.getoption("--run-headed"))
    slowmo = int(request.config.getoption("--run-slowmo") or 0)
    launch_options = {"headless": not headed, "slow_mo": slowmo}
    if browser_name == "chromium" or browser_name == "chrome":
        b = playwright_instance.chromium.launch(**launch_options)
    elif browser_name == "firefox":
        b = playwright_instance.firefox.launch(**launch_options)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")
    yield b
    b.close()


@pytest.fixture(scope="function")
def page(browser, request):
    context = browser.new_context()
    page = context.new_page()
    # Global timeouts (ms): keep failures fast and predictable.
    # - Default action timeout: clicks, hovers, etc.
    # - Default navigation timeout: goto/wait_for_navigation.
    page.set_default_timeout(10_000)
    page.set_default_navigation_timeout(10_000)
    yield page
    # on teardown, capture screenshot if test failed (report attached in pytest_runtest_makereport)
    rep = getattr(request.node, 'rep_call', None)
    if rep and rep.failed:
        os.makedirs("screenshots", exist_ok=True)
        ts = datetime.now().strftime("%d_%m_%Y-%H_%M_%S")
        path = os.path.join("screenshots", f"{request.node.name}-{ts}.png")
        try:
            page.screenshot(path=path, full_page=True)
            print(f"Saved screenshot: {path}")
        except Exception as e:
            print(f"Failed to take screenshot: {e}")
    context.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # attach the report to the item for access in fixtures
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        setattr(item, "rep_call", rep)
