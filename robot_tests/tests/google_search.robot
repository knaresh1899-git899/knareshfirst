*** Settings ***
Documentation     Google Search Test Suite
Resource          ../resources/google_page.robot
Resource          ../resources/common.robot
Library           ../libraries/CustomKeywords.py
Suite Setup       Log Test Start    Google Search Suite
Suite Teardown    Log Test End      Google Search Suite

*** Test Cases ***
Test Google Search For Robot Framework
    [Documentation]    Searches Google for "Robot Framework" and verifies results
    [Tags]    google    search    smoke
    
    Log Step    Opening Google Homepage
    Open Google Homepage
    
    Log Step    Searching for Robot Framework
    Search For Term    Robot Framework
    
    Log Step    Verifying Search Results
    Verify Search Results Contain    Robot Framework
    
    Log Step    Getting Search Results Count
    ${count}=    Get Search Results Count
    Log    Found approximately ${count} results
    Should Be True    ${count} > 0    Search returned no results
    
    Log Step    Retrieving Page Title
    ${title}=    Get Current Browser Title
    Log    Page title: ${title}
    Should Contain    ${title}    Robot Framework
    
    [Teardown]    Wait And Close Browser

Test Google Search For Selenium
    [Documentation]    Searches Google for "Selenium" and verifies results
    [Tags]    google    search    smoke
    
    Log Step    Opening Google Homepage
    Open Google Homepage
    
    Store Test Data    search_term    Selenium WebDriver
    ${term}=    Get Test Data    search_term
    
    Log Step    Searching for ${term}
    Search For Term    ${term}
    
    Log Step    Verifying Search Results
    Verify Search Results Contain    Selenium
    
    Clear Test Data
    [Teardown]    Wait And Close Browser

Test Google Custom Keywords
    [Documentation]    Tests custom keyword library functions
    [Tags]    custom    keywords
    
    Log Step    Testing Custom Keyword - Get Timestamp
    ${timestamp}=    Get Timestamp
    Log    Current Timestamp: ${timestamp}
    Should Not Be Empty    ${timestamp}
    
    Log Step    Testing Custom Keyword - Compare Strings
    ${result}=    Compare Strings    Hello    HELLO
    Should Be True    ${result}    Case-insensitive comparison failed
    
    Log Step    Testing Custom Keyword - Extract Number From String
    ${number}=    Extract Number From String    The page has 42 results
    Should Be Equal As Integers    ${number}    42
    
    Log Step    Storing and retrieving test data
    Store Test Data    test_key    test_value
    ${retrieved}=    Get Test Data    test_key
    Should Be Equal    ${retrieved}    test_value
    
    Print Test Data
    Clear Test Data
