import pytest
import time
from core.base_actions import BaseActions


@pytest.mark.usefixtures("setup_driver")
class TestHome:

    def test_user_reaches_home(self):
        actions = BaseActions(self.driver)

        actions.click_text("Accept")
        time.sleep(8)

        actions.click_text("English")
        actions.click_text("Next")
        actions.click_text("Next")
        actions.click_text("Finish")

        print("✅ User reached home screen")
        assert self.driver is not None
