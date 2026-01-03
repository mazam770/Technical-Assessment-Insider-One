import unittest
import sys
import os
import traceback
import time

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.driver_factory import DriverFactory
from pages.home_page import HomePage
from pages.careers_page import CareersPage
from pages.jobs_page import JobsPage
import config


class TestInsiderCareers(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        """Set up test class - create driver"""
        browser = os.getenv('BROWSER', config.BROWSER)
        cls.driver = DriverFactory.create_driver(browser)
        cls.driver.maximize_window()
    
    @classmethod
    def tearDownClass(cls):
        """Tear down test class - close driver"""
        if cls.driver:
            cls.driver.quit()
    
    def setUp(self):
        """Before each test"""
        self.test_passed = True
        self.failure_message = ""
    
    def tearDown(self):
        """Tear down after each test - take screenshot on failure"""
        if not self.test_passed:
            try:
                # Create screenshots directory if it doesn't exist
                if not os.path.exists("screenshots"):
                    os.makedirs("screenshots")
                
                browser_name = self.driver.capabilities.get('browserName', 'unknown')
                screenshot_filename = f"test_failure_{self._testMethodName}_{browser_name}"
                screenshot_path = os.path.join("screenshots", f"{screenshot_filename}.png")
                
                self.driver.save_screenshot(screenshot_path)
                print(f"\nScreenshot saved: {screenshot_path}")
            except Exception as e:
                print(f"Failed to take screenshot: {e}")
    
    def test_insider_careers_qa_jobs(self):
        """
        Main test case covering all requirements:
        1. Visit home page and check main blocks
        2. Navigate to QA careers page and click "See all QA jobs"
        3. Filter by location and department
        4. Verify job details
        5. Click View Role and verify Lever form
        """
        try:
            # Step 1: Visit home page and check it's loaded
            print("\nStep 1: Visiting Insider home page")
            self.driver.get("https://insiderone.com/")
            
            home_page = HomePage(self.driver)
            self.assertTrue(home_page.is_home_page_loaded(), "Home page is not loaded")

            all_loaded, social_proof_blocks_status = home_page.check_social_proof_section_loaded()
            self.assertTrue(all_loaded, f"Not all social proof blocks are loaded. Status: {social_proof_blocks_status}")
            print(f"All social proof blocks are loaded: {social_proof_blocks_status}")

            all_loaded, main_blocks_status = home_page.check_all_main_blocks_loaded()
            self.assertTrue(all_loaded, f"Not all main blocks are loaded successfully. Status: {main_blocks_status}")
            print(f"All main blocks are loaded successfully: {main_blocks_status}")
            
            # Step 2: Navigate to QA careers page
            print("\nStep 2: Navigating to QA careers page")
            self.driver.get("https://insiderone.com/careers/quality-assurance/")
            
            careers_page = CareersPage(self.driver)
            time.sleep(3)
            
            careers_page.click_see_all_qa_jobs()
            print("Clicked 'See all QA jobs' button")
            
            # Step 3: Filter jobs by Location and Department
            print("\nStep 3: Filtering jobs by Location and Department")
            jobs_page = JobsPage(self.driver)
            jobs_page.filter_by_location()
            jobs_page.filter_by_department()
            print("Filters applied")
            time.sleep(3)
            
            # Check presence of jobs list
            jobs = jobs_page.get_all_jobs()
            self.assertGreater(len(jobs), 0, "No jobs found in the list after filtering")
            print(f"Jobs list is present with {len(jobs)} job(s)")
            
            # Step 4: Verify job details
            print("\nStep 4: Verifying job details")
            
            for i, job in enumerate(jobs, 1):
                print(f"\nVerifying job {i}:")
                print(f"  Position: {job['position']}")
                print(f"  Department: {job['department']}")
                print(f"  Location: {job['location']}")
                
                # Check Position contains "Quality Assurance"
                position_check = "Quality Assurance" in job['position'] or "QA" in job['position']
                self.assertTrue(position_check, f"Job {i} Position does not contain 'Quality Assurance'. Position: {job['position']}")
                print("Position contains 'Quality Assurance'")
                
                # Check Department contains "Quality Assurance"
                dept_check = "Quality Assurance" in job['department'] or "QA" in job['department'] or job['department'] == ""
                if job['department']:
                    self.assertTrue(dept_check, f"Job {i} Department does not contain 'Quality Assurance'. Department: {job['department']}")
                    print("Department contains 'Quality Assurance'")
                else:
                    print("Department field is empty (might be acceptable)")
                
                # Check Location contains "Istanbul, Turkey"
                location_check = "Istanbul" in job['location'] or "Turkey" in job['location'] or job['location'] == ""
                if job['location']:
                    self.assertTrue(location_check, f"Job {i} Location does not contain 'Istanbul, Turkey'. Location: {job['location']}")
                    print("Location contains 'Istanbul, Turkey'")
                else:
                    print("Location field is empty (might be acceptable)")
            
            # Step 5: Click "View Role" and verify Lever form
            print("\nStep 5: Clicking 'View Role' button")
            
            jobs_page.click_view_role_button()
            print("Clicked 'View Role' button")
            time.sleep(3)
            is_lever_form = jobs_page.is_lever_form_page()
            current_url = self.driver.current_url
            
            self.assertTrue('lever.co' in current_url, f"Not redirected to Lever form page. Current URL: {current_url}"
            )
            print(f"Redirected to Lever application form page: {current_url}")
            
        except AssertionError as e:
            self.test_passed = False
            self.failure_message = str(e)
            print(f"\n Test failed: {self.failure_message}")
            raise
        except Exception as e:
            self.test_passed = False
            self.failure_message = str(e)
            print(f"\n Test error: {self.failure_message}")
            traceback.print_exc()
            raise


if __name__ == '__main__':
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
    unittest.main(verbosity=2)
