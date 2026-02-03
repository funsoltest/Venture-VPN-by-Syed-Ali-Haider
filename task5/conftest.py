import pytest
from core.base_driver import BaseDriver


@pytest.fixture(scope="session")
def driver():
    driver = BaseDriver.start_app()
    yield driver
    BaseDriver.quit_app()
