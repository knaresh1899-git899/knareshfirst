# Robot Framework Test Automation Project

## Project Structure

```
robot_tests/
├── tests/
│   └── google_search.robot       # Test cases
├── resources/
│   ├── google_page.robot         # Page object keywords (Google)
│   └── common.robot              # Common keywords and variables
├── libraries/
│   └── CustomKeywords.py         # Python custom keyword library
├── results/                      # Test execution results (auto-generated)
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## Setup & Installation

### 1. Create and activate virtual environment

```powershell
Set-Location "c:\Users\ADMIN\OneDrive\project 1\robot_tests"
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

## Running Tests

### Run all tests

```powershell
robot -d results tests/
```

### Run specific test file

```powershell
robot -d results tests/google_search.robot
```

### Run tests with specific tag

```powershell
robot -d results --include smoke tests/
```

### Run tests in debug mode (verbose output)

```powershell
robot -d results --loglevel DEBUG tests/google_search.robot
```

## Viewing Results

After running tests, open the generated HTML report:

```powershell
# Windows
start results\report.html

# Or manually navigate to:
# c:\Users\ADMIN\OneDrive\project 1\robot_tests\results\report.html
```

## Architecture

### Page Objects (resources/google_page.robot)
- Encapsulates locators and keywords for Google search page
- Variables for URLs and element selectors
- Reusable keywords: `Open Google Homepage`, `Search For Term`, `Verify Search Results Contain`

### Common Keywords (resources/common.robot)
- Shared keywords used across multiple test suites
- Examples: `Log Test Start`, `Log Test End`, `Get Current Browser Title`

### Custom Keyword Library (libraries/CustomKeywords.py)
- Python-based keywords for advanced logic
- Examples:
  - `Get Timestamp` - Returns current timestamp
  - `Compare Strings` - Case-insensitive string comparison
  - `Extract Number From String` - Regex-based number extraction
  - `Store Test Data` / `Get Test Data` - Inter-test data sharing
  - `Wait For Condition` - Retry logic with retries

### Test Cases (tests/google_search.robot)
- `Test Google Search For Robot Framework` - Search and validate results
- `Test Google Search For Selenium` - Uses custom keywords for data storage
- `Test Google Custom Keywords` - Demonstrates Python library keywords

## Key Features

✅ **Page Object Model** - Locators and keywords separated from tests  
✅ **Custom Python Keywords** - Extend Robot with Python logic  
✅ **Reusable Resources** - Common keywords across test suites  
✅ **Test Data Management** - Store and retrieve data within test runs  
✅ **Detailed Logging** - Step-by-step test execution logging  
✅ **HTML Reports** - Auto-generated test reports with screenshots  

## Extending the Framework

### Add a new page object

Create `resources/new_page.robot`:

```robot
*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${NEW_ELEMENT}    id=some_id

*** Keywords ***
Do Something On New Page
    Click Element    ${NEW_ELEMENT}
```

### Add a new Python keyword

Add method to `libraries/CustomKeywords.py`:

```python
def my_custom_keyword(self, arg1, arg2):
    """
    My custom keyword description
    
    Example:
        My Custom Keyword    value1    value2
    """
    # implementation
    return result
```

### Add a new test case

Add to `tests/google_search.robot` or create new file:

```robot
*** Test Cases ***
My New Test
    [Documentation]    Test description
    [Tags]    tag1    tag2
    
    Log Step    Step 1
    # Test steps here
```

## Troubleshooting

**Chrome driver not found?**
- Selenium 4+ includes Selenium Manager which auto-downloads drivers
- Ensure Chrome is installed and up-to-date

**Tests fail with "Element not found"?**
- Check locators in page object files (resources/)
- Use browser dev tools to inspect element selectors
- Add waits: `Wait Until Element Is Visible    ${locator}`

**Need more debugging?**
- Run with `--loglevel DEBUG`
- Open `results/log.html` for detailed execution logs

## Next Steps

- Add more test cases for different websites
- Implement data-driven testing with CSV/Excel
- Add Slack/Email notifications for test results
- Integrate with CI/CD (GitHub Actions, Jenkins, GitLab)
- Add performance monitoring keywords
