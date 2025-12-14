from playwright.sync_api import Page


class CareersPage:
    def __init__(self, page: Page):
        self.page = page

    def is_open(self) -> bool:
        return "/careers" in (self.page.url or "")

    def assert_blocks_present(self):
        assert self.page.locator(
            "div.insiderone-locations-slider-main-heading h2.inso-display-s",
            has_text="Our locations",
        ).first.is_visible(), "Locations block not visible"
        assert self.page.locator(
            "div.insiderone-icon-cards-heading h2",
            has_text="Explore open roles",
        ).first.is_visible(), "Teams block not visible"
        assert self.page.locator(
            "div.insiderone-gallery-slider-main-heading h2.inso-display-s",
            has_text="Life at Insider One",
        ).first.is_visible(), "Life block not visible"
