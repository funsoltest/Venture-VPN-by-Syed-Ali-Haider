import time
from pages.welcome_page import WelcomePage
from pages.language_page import LanguagePage
from pages.onboarding_page import OnboardingPage

def test_complete_user_flow(driver):
    """
    Complete user flow test:
    1. Accept terms on Welcome screen
    2. Select English language
    3. Complete onboarding
    4. Reach Home screen
    """

    # Step 1: Welcome screen
    WelcomePage(driver).accept_terms()
    print("✅ Terms accepted on Welcome screen")

    # Step 2: Language selection
    LanguagePage(driver).select_english()
    print("✅ English selected")

    # Step 3: Complete onboarding
    OnboardingPage(driver).complete_onboarding()
    print("✅ Onboarding completed, user reached Home screen")

    # Step 4: Optional wait on Home screen
    wait_seconds = 30
    print(f"⏱️ Waiting {wait_seconds} seconds on Home screen...")
    time.sleep(wait_seconds)
    print("✅ Wait completed, test finished")
