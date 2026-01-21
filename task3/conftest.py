import pytest
from core.base_driver import BaseDriver

@pytest.fixture(scope="class")
def setup_driver(request):
    driver = BaseDriver.start_app()
    request.cls.driver = driver
    yield
    BaseDriver.quit_app()

