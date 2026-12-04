import os
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--incognito")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser:
            os.makedirs("screenshots", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"{item.name}_{timestamp}.png"
            screenshot_path = os.path.join("screenshots", screenshot_name)
            browser.save_screenshot(screenshot_path)

            try:
                import pytest_html
                extra = getattr(report, "extra", [])
                extra.append(pytest_html.extras.image(screenshot_path, mime_type="image/png"))
                report.extra = extra
            except Exception:
                pass