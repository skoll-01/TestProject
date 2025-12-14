from playwright.sync_api import Page


class QAJobsPage:

    QA_URL = "https://useinsider.com/careers/quality-assurance/"

    def __init__(self, page: Page):
        self.page = page

    def goto(self):
        self.page.goto(self.QA_URL)

    def click_see_all_qa_jobs(self):
        self.page.get_by_role("link", name="See all QA jobs").first.click()

    def is_open_positions_page(self) -> bool:
        return "/careers/open-positions" in (self.page.url or "")

    def set_location_istanbul_turkiye(self):
        by_label = self.page.get_by_label("Location")
        select = by_label.first if by_label.count() > 0 else self.page.locator("select#filter-by-location").first
        select.locator("option").first.wait_for(state="attached")

        try:
            select.select_option(value="istanbulturkiye")
            return
        except Exception:
            pass

        for label in ["Istanbul, Turkiye", "Istanbul, Turkey", "Istanbul"]:
            try:
                select.select_option(label=label)
                return
            except Exception:
                continue

        raise AssertionError("Could not select Istanbul location option")

    def set_department_quality_assurance(self):
        by_label = self.page.get_by_label("Department")
        dept = by_label.first if by_label.count() > 0 else self.page.locator("select#filter-by-department").first
        dept.select_option(label="Quality Assurance")

    def apply_qa_filters_and_wait(
        self,
        *,
        location_istanbul: bool = True,
        department_quality_assurance: bool = True,
    ) -> None:
        if location_istanbul:
            self.set_location_istanbul_turkiye()
        if department_quality_assurance:
            self.set_department_quality_assurance()

    def jobs_list(self):
        return self.page.locator("#jobs-list")

    def job_cards(self):
        return self.page.locator("#jobs-list .position-list-item")

    def job_count(self) -> int:
        return self.job_cards().count()

    def job_card(self, index: int):
        return self.job_cards().nth(index)

    def job_card_title(self, index: int) -> str:
        return self.job_card(index).locator(".position-title").inner_text().strip()

    def job_card_department(self, index: int) -> str:
        return self.job_card(index).locator(".position-department").inner_text().strip()

    def job_card_location(self, index: int) -> str:
        return self.job_card(index).locator(".position-location").inner_text().strip()

    def open_view_role_in_new_tab(self, index: int):
        try:
            self.page.locator("#wt-cli-reject-btn").first.click(timeout=500)
        except Exception:
            pass

        self.job_cards().nth(index).scroll_into_view_if_needed()
        card = self.job_card(index)
        view_role = card.locator("a:has-text('View Role')").first
        view_role.wait_for(state="visible")
        with self.page.context.expect_page() as p:
            view_role.click()
        new_page = p.value
        new_page.wait_for_load_state("domcontentloaded")
        return new_page

    def first_job_location_text(self) -> str:
        return self.job_cards().first.locator(".position-location").inner_text().strip()
