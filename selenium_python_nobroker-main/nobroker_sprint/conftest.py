
import pytest
import pytest_html
from utils.driver_factory import get_driver
from utils.screenshot import take_screenshot
from utils.logger import get_logger
logger = get_logger()

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        driver = item.funcargs.get("driver")

        if report.failed and driver:
            screenshot_path = take_screenshot(driver, "failure")
            logger.error(f"Test Failed. Screenshot saved at {screenshot_path}")

            extra = getattr(report, "extra", [])
            extra.append(pytest_html.extras.image(screenshot_path))
            report.extra = extra
