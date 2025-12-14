from __future__ import annotations

from typing import Callable, List

from playwright.sync_api import Page


def collect_href_attributes(locator, *, attribute: str = "href") -> List[str]:
    """Collect an attribute from each element matched by a locator.

    Args:
        locator: A Playwright Locator.
        attribute: Attribute name to extract (default: href).

    Returns:
        List of attribute values (may contain None).
    """

    count = locator.count()
    return [locator.nth(i).get_attribute(attribute) for i in range(count)]


def with_new_tab_for_url(page: Page, url: str, fn: Callable[[Page], None]) -> None:
    """Open a URL in a new tab, run an assertion callback, then close the tab."""

    with page.context.expect_page() as p:
        page.evaluate("url => window.open(url, '_blank')", url)

    tab = p.value
    try:
        tab.wait_for_load_state("domcontentloaded")
        fn(tab)
    finally:
        tab.close()
