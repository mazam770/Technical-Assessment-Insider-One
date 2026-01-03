"""
WebDriver Factory for creating browser instances
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
import config


class DriverFactory:
    """Factory class for creating WebDriver instances"""
    
    @staticmethod
    def create_driver(browser_name=None):
        """
        Create and return a WebDriver instance
        
        Args:
            browser_name: Name of the browser ('chrome' or 'firefox')
        
        Returns:
            WebDriver instance
        """
        if browser_name is None:
            browser_name = config.BROWSER
        
        browser_name = browser_name.lower()
        
        if browser_name == 'chrome':
            return DriverFactory._create_chrome_driver()
        elif browser_name == 'firefox':
            return DriverFactory._create_firefox_driver()
        else:
            raise ValueError(f"Unsupported browser: {browser_name}. Supported browsers: {config.SUPPORTED_BROWSERS}")
    
    @staticmethod
    def _create_chrome_driver():
        """Create Chrome WebDriver"""
        chrome_options = ChromeOptions()
        chrome_options.add_argument('--start-maximized')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.implicitly_wait(config.IMPLICIT_WAIT)
        return driver
    
    @staticmethod
    def _create_firefox_driver():
        """Create Firefox WebDriver"""
        firefox_options = FirefoxOptions()
        firefox_options.add_argument('--start-maximized')
        
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=firefox_options)
        driver.implicitly_wait(config.IMPLICIT_WAIT)
        return driver

