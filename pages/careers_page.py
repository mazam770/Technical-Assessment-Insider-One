from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_page import BasePage
import time


class CareersPage(BasePage):
    # Locators
    SEE_ALL_QA_JOBS_BUTTON = (By.XPATH, "//a[contains(@href,'open-positions') and contains(@href,'qualityassurance')]")
    ACCEPT_PAGE_COOKIES = (By.ID, "wt-cli-accept-all-btn")

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
    
    def click_see_all_qa_jobs(self):
        # First check if cookie acceptance button exists then click ALL QA Jobs Button
        if self.is_element_present(self.ACCEPT_PAGE_COOKIES, timeout=5):
            self.click(self.ACCEPT_PAGE_COOKIES)

        self.wait_for_element(self.SEE_ALL_QA_JOBS_BUTTON)
        self.click(self.SEE_ALL_QA_JOBS_BUTTON)
