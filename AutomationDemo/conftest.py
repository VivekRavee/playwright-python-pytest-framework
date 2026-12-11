import pytest #importing pytest
from playwright.sync_api import sync_playwright
import os
from datetime import datetime
import pytest_html

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def context(browser):
    context = browser.new_context()
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    yield page
    page.close()
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    extras = getattr(report, "extras", [])

    if report.when == "call" and report.failed:

        page = item.funcargs.get("page", None)

        if page:
            screenshots_dir = "reports/screenshots"
            os.makedirs(screenshots_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            safe_name = (
                item.nodeid
                .replace("/", "_")
                .replace("::", "_")
                .replace("[", "_")
                .replace("]", "_")
            )

            screenshot_file = (
                f"{screenshots_dir}/{safe_name}_{timestamp}.png"
            )

            page.screenshot(
                path=screenshot_file,
                full_page=True
            )

            report_image_path = (
                f"screenshots/{safe_name}_{timestamp}.png"
            )

            print(f"Screenshot saved: {screenshot_file}")
            print(f"Image attached: {report_image_path}")

            extras.append(
                pytest_html.extras.image(
                    report_image_path,
                    name="Screenshot"
                )
            )

    report.extras = extras