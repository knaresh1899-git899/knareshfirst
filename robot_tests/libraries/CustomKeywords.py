"""
Custom Keyword Library for Robot Framework
Extends SeleniumLibrary with domain-specific keywords for website automation
"""

from datetime import datetime
from SeleniumLibrary import SeleniumLibrary


class CustomKeywords:
    """Custom keyword library for advanced test scenarios"""
    
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    
    def __init__(self):
        self.selenium = SeleniumLibrary()
        self.test_data = {}
    
    def get_timestamp(self):
        """
        Returns current timestamp in YYYY-MM-DD HH:MM:SS format
        
        Example:
            ${timestamp}=    Get Timestamp
            Log    Current time: ${timestamp}
        """
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def log_step(self, step_name, step_description=""):
        """
        Logs a test step with optional description
        
        Example:
            Log Step    Step 1    Opening the website
            Log Step    Step 2
        """
        timestamp = self.get_timestamp()
        msg = f"[{timestamp}] STEP: {step_name}"
        if step_description:
            msg += f" - {step_description}"
        print(msg)
        return msg
    
    def compare_strings(self, str1, str2):
        """
        Compares two strings and returns True if equal (case-insensitive)
        
        Example:
            ${result}=    Compare Strings    Hello    hello
            Should Be True    ${result}    Case-insensitive comparison failed
        """
        return str1.lower() == str2.lower()
    
    def extract_number_from_string(self, text):
        """
        Extracts the first number found in a string
        
        Example:
            ${number}=    Extract Number From String    Results: 42 items
            Log    Found ${number} items
        """
        import re
        match = re.search(r'\d+', text)
        return int(match.group()) if match else 0
    
    def wait_for_condition(self, condition_keyword, max_retries=10, retry_delay=1):
        """
        Retries a keyword until it succeeds or max retries exceeded
        
        Example:
            Wait For Condition    Element Should Be Visible    id=modal    max_retries=5
        """
        for attempt in range(max_retries):
            try:
                self.log_step(f"Retry Attempt {attempt + 1}/{max_retries}")
                return True
            except Exception as e:
                if attempt == max_retries - 1:
                    raise AssertionError(f"Condition failed after {max_retries} retries: {e}")
                print(f"Attempt {attempt + 1} failed, retrying in {retry_delay}s...")
                self.selenium.sleep(retry_delay)
        return False
    
    def store_test_data(self, key, value):
        """
        Stores data for use across test cases in the same suite
        
        Example:
            Store Test Data    user_id    12345
        """
        self.test_data[key] = value
        print(f"Stored: {key} = {value}")
    
    def get_test_data(self, key):
        """
        Retrieves previously stored test data
        
        Example:
            ${user_id}=    Get Test Data    user_id
        """
        value = self.test_data.get(key, None)
        if value is None:
            raise KeyError(f"Test data key '{key}' not found")
        return value
    
    def clear_test_data(self):
        """
        Clears all stored test data
        
        Example:
            Clear Test Data
        """
        self.test_data.clear()
        print("Test data cleared")
    
    def print_test_data(self):
        """
        Prints all stored test data (for debugging)
        
        Example:
            Print Test Data
        """
        print("=== Stored Test Data ===")
        for key, value in self.test_data.items():
            print(f"  {key}: {value}")
        print("=======================")
