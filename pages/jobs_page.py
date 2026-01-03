"""
Jobs Page Object Model (Lever Application Page)
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from base.base_page import BasePage
import time


class JobsPage(BasePage):
    """Page Object for Jobs Listing Page"""
    
    # Locators - Lever application form selectors
    JOBS_PAGE = (By.XPATH, "//h3[normalize-space()='All open positions']")
    LOCATION_DROPDOWN = (By.ID, "filter-by-location")
    DEPARTMENT_DROPDOWN = (By.ID, "filter-by-department")
      
    # Job listing locators
    JOB_LIST = (By.CSS_SELECTOR, "#jobs-list .position-list-item")
    POSITION_TITLE = (By.CSS_SELECTOR, ".position-title")
    POSITION_DEPARTMENT = (By.CSS_SELECTOR, ".position-department")
    POSITION_LOCATION = (By.CSS_SELECTOR, ".position-location")
    # Lever form page locator
    VIEW_ROLE_BUTTON = (By.XPATH, "//a[normalize-space()='View Role']")
    LEVER_FORM_INDICATOR = (By.XPATH, "//form | //div[contains(@class, 'application')] | //input[@name='name']")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
    
    def careers_page_opens(self):
        self.wait_for_element(self.JOBS_PAGE)
        return self.get_text(self.JOBS_PAGE)

    def filter_by_location(self):
        select = Select(self.find_element(self.LOCATION_DROPDOWN))
        select.select_by_visible_text("Istanbul, Turkiye")
    
    def filter_by_department(self):
        select = Select(self.find_element(self.DEPARTMENT_DROPDOWN))
        select.select_by_visible_text("Quality Assurance")
    
    def get_all_jobs(self):
        jobs = self.driver.find_elements(*self.JOB_LIST)
        job_data = []

        for job in jobs:
            position = job.find_element(*self.POSITION_TITLE).text
            department = job.find_element(*self.POSITION_DEPARTMENT).text
            location = job.find_element(*self.POSITION_LOCATION).text

            job_data.append({
                "position": position,
                "department": department,
                "location": location
            })
    
        return job_data
    
    def click_view_role_button(self):
        original_window = self.driver.current_window_handle
        self.is_element_visible(self.VIEW_ROLE_BUTTON)
        self.click(self.VIEW_ROLE_BUTTON)
        time.sleep(2)
 
        all_windows = self.driver.window_handles
        new_window = None
        for window in all_windows:
            if window != original_window:
                new_window = window
                break
        
        if new_window:
            self.driver.switch_to.window(original_window)
            self.driver.close()
            self.driver.switch_to.window(new_window)
        else:
            raise Exception("New tab did not open after clicking View Role button")
    
    def is_lever_form_page(self):
        current_url = self.get_current_url()

        if 'lever.co' in current_url or 'jobs.lever.co' in current_url:
            return True
        return False
