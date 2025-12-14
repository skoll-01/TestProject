from __future__ import annotations

from playwright.sync_api import Page


class LeverJobPage:
    """Helper around a Lever posting page."""

    def __init__(self, page: Page):
        self.page = page

    def title_text(self) -> str:
        return self.page.locator("h2, h1").first.inner_text().strip()

    def department_text(self) -> str:
        loc = self.page.locator(
            "div.posting-category.department, div.posting-category.team, div.posting-category.commitment"
        ).first
        return loc.inner_text().strip()

    def location_text(self) -> str:
        return self.page.locator("div.posting-category.location").first.inner_text().strip()

    def apply_button(self):
        return self.page.get_by_role("link", name="Apply for this job").first

    def assert_apply_button_clickable(self) -> None:
        btn = self.apply_button()
        btn.wait_for(state="visible")
        assert btn.is_enabled(), "Apply for this job button is not enabled"
