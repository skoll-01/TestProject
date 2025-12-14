from pages.careers_page import CareersPage
from pages.home_page import HomePage
from pages.qa_page import QAJobsPage
from tests.helpers.lever_job_page import LeverJobPage
from tests.helpers.playwright_helpers import (
    collect_href_attributes,
    with_new_tab_for_url,
)


def test_01_home_page_is_open(page):
    home = HomePage(page)
    home.goto()
    assert home.is_open(), "Insider home page did not open (logo element not visible)"


def test_02_careers_blocks(page):
    home = HomePage(page)
    home.goto()
    assert home.is_open()

    dropdown = home.hover_company_menu()
    assert dropdown.first.is_visible(), "Company dropdown did not open"

    home.click_careers_from_company_dropdown()

    careers = CareersPage(page)
    assert careers.is_open(), f"Expected /careers in URL, got: {page.url}"
    careers.assert_blocks_present()


def test_03_qa_jobs_list_present(page):
    qa = QAJobsPage(page)
    qa.goto()

    qa.click_see_all_qa_jobs()
    assert qa.is_open_positions_page(), f"Expected open-positions page, got: {page.url}"

    qa.apply_qa_filters_and_wait(location_istanbul=True, department_quality_assurance=True)
    page.wait_for_timeout(3000)

    assert qa.jobs_list().first.is_visible(), "Jobs list container is not visible"

    qa.job_cards().first.wait_for(state="visible")
    assert qa.job_cards().count() > 0, "No job cards found after filtering"
    assert "Istanbul" in qa.first_job_location_text()


def test_04_all_jobs_match_fields(page):
    qa = QAJobsPage(page)
    qa.goto()
    qa.click_see_all_qa_jobs()
    assert qa.is_open_positions_page(), f"Expected open-positions page, got: {page.url}"

    qa.apply_qa_filters_and_wait(location_istanbul=True, department_quality_assurance=True)
    page.wait_for_timeout(3000)

    cards = qa.job_cards()

    count = qa.job_count()
    assert count > 0, "No job cards found after filtering"

    for i in range(count):
        dept = qa.job_card_department(i)
        loc = qa.job_card_location(i)

        assert "Quality Assurance" in dept, f"[{i}] Department mismatch: {dept}"
        assert "Istanbul" in loc, f"[{i}] Location mismatch: {loc}"


def test_05_view_role_redirects(page):
    qa = QAJobsPage(page)
    qa.goto()
    qa.click_see_all_qa_jobs()
    assert qa.is_open_positions_page(), f"Expected open-positions page, got: {page.url}"

    qa.apply_qa_filters_and_wait(location_istanbul=True, department_quality_assurance=True)
    page.wait_for_timeout(3000)

    cards = qa.job_cards()

    count = qa.job_count()
    assert count > 0, "No job cards found after filtering"

    # Collect hrefs first to avoid flaky DOM re-renders while iterating.
    view_role_links = cards.get_by_role("link", name="View Role")
    hrefs = collect_href_attributes(view_role_links, attribute="href")
    assert all(hrefs), "One or more View Role links missing href"

    for href in hrefs:
        with_new_tab_for_url(
            page,
            href,
            lambda tab: LeverJobPage(tab).assert_apply_button_clickable(),
        )

