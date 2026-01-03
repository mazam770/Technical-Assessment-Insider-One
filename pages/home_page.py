from selenium.webdriver.common.by import By
from base.base_page import BasePage


class HomePage(BasePage):
    
    # Locators
    SOCIAL_PROOF_SECTION = (By.XPATH, "//section[contains(@class,'homepage-social-proof')]")
    MAIN_NAVIGATION_HEADER = (By.XPATH, "//header[@id='navigation']")
    INSIDER_ONE_LOGO = (By.XPATH, "//div[@class='header-logo']")
    PLATEFORM_MENU = (By.XPATH, "//button[@data-text='Platform']")
    INDUSTRIES_MENU = (By.XPATH, "//button[@data-text='Industries']")
    CUSTOMERS_MENU = (By.XPATH, "//a[@data-text='Customers']")
    RESOURCES_MENU = (By.XPATH, "//button[@data-text='Resources']")
    PLATFORM_TOUR_BUTTON = (By.XPATH, "//a[normalize-space()='Platform Tour']")
    REQUEST_A_DEMO_BUTTON = (By.XPATH, "//a[contains(@href,'/request-a-demo')]")
    CORE_DIFFERENTIATORS_SECTION = (By.XPATH, "//section[contains(@class,'homepage-core-differentiators')]")
    CAPABILITIES_SECTION = (By.XPATH, "//section[contains(@class,'homepage-capabilities')]")
    INSIDER_ONE_AI_SECTION = (By.XPATH, "//section[contains(@class,'homepage-insider-one-ai')]")
    CHANNELS_SECTION = (By.XPATH, "//section[contains(@class,'homepage-channels')]")
    CASE_STUDY_SECTION = (By.XPATH, "//section[contains(@class,'homepage-case-study')]")
    ANALYST_SECTION = (By.XPATH, "//section[contains(@class,'homepage-analyst')]")
    INTEGRATIONS_SECTION = (By.XPATH, "//section[contains(@class,'homepage-integrations')]")
    RESOURCES_SECTION = (By.XPATH, "//section[contains(@class,'homepage-resources')]")
    CALL_TO_ACTION_SECTION = (By.XPATH, "//section[contains(@class,'homepage-call-to-action')]")
    

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
    
    def is_home_page_loaded(self) -> bool:
        return self.is_element_present(self.MAIN_NAVIGATION_HEADER)
    
    def check_social_proof_section_loaded(self) -> tuple[bool, dict]:
        social_proof_blocks_loaded = {
            'social_proof': self.is_element_present(self.SOCIAL_PROOF_SECTION),
            'insider_one_logo': self.is_element_present(self.INSIDER_ONE_LOGO),
            'platform_menu': self.is_element_present(self.PLATEFORM_MENU),
            'industries_menu': self.is_element_present(self.INDUSTRIES_MENU),
            'customers_menu': self.is_element_present(self.CUSTOMERS_MENU),
            'resources_menu': self.is_element_present(self.RESOURCES_MENU),
            'platform_tour_button': self.is_element_present(self.PLATFORM_TOUR_BUTTON),
            'request_a_demo_button': self.is_element_present(self.REQUEST_A_DEMO_BUTTON)
        }
        return all(social_proof_blocks_loaded.values()), social_proof_blocks_loaded

    def check_all_main_blocks_loaded(self) -> tuple[bool, dict]:
        main_blocks_loaded = {
            'core_differentiators': self.is_element_present(self.CORE_DIFFERENTIATORS_SECTION),
            'capabilities': self.is_element_present(self.CAPABILITIES_SECTION),
            'insider_one_ai': self.is_element_present(self.INSIDER_ONE_AI_SECTION),
            'channels': self.is_element_present(self.CHANNELS_SECTION),
            'case_study': self.is_element_present(self.CASE_STUDY_SECTION),
            'analyst': self.is_element_present(self.ANALYST_SECTION),
            'integrations': self.is_element_present(self.INTEGRATIONS_SECTION),
            'resources': self.is_element_present(self.RESOURCES_SECTION),
            'call_to_action': self.is_element_present(self.CALL_TO_ACTION_SECTION)
        }
        return all(main_blocks_loaded.values()), main_blocks_loaded
    
    def navigate_to_careers(self) -> None:
        careers_link = (By.XPATH, "//a[contains(@href, '/careers')]")
        if self.is_element_present(careers_link):
            self.click(careers_link)
        else:
            self.driver.get("https://insiderone.com/careers/quality-assurance/")
