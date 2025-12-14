from playwright.sync_api import Page


class HomePage:

    URL = "https://useinsider.com/"

    def __init__(self, page: Page):
        self.page = page

    def goto(self):
        self.page.goto(self.URL)

    def is_open(self) -> bool:
        return self.page.locator('a[href="https://insiderone.com"]').first.is_visible()

    def hover_company_menu(self):
        company_btn = self.page.locator("button[data-text='Company']")
        company_btn.hover()
        return self.page.locator("div.header-menu-item-dropdown.show")

    def click_careers_from_company_dropdown(self):
        dropdown = self.page.locator("div.header-menu-item-dropdown.show")
        careers_link = dropdown.locator("a[href*='careers']").first
        careers_link.click()

