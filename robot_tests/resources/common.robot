*** Settings ***
Documentation    Common Keywords and Variables for all tests
Library          SeleniumLibrary
Library          ../libraries/CustomKeywords.py

*** Variables ***
${BROWSER}       chrome
${TIMEOUT}       10s

*** Keywords ***
Log Test Start
    [Arguments]    ${test_name}
    [Documentation]    Logs the start of a test
    Log    ========== Starting Test: ${test_name} ==========    console=True

Log Test End
    [Arguments]    ${test_name}
    [Documentation]    Logs the end of a test
    Log    ========== Completed Test: ${test_name} ==========    console=True

Wait And Close Browser
    [Documentation]    Small delay then closes browser
    Sleep    1s
    Close Browser

Get Current Browser Title
    [Documentation]    Returns the current page title
    ${title}=    Get Title
    RETURN    ${title}

Check Element Exists
    [Arguments]    ${locator}
    [Documentation]    Checks if an element exists on the page
    ${exists}=    Run Keyword And Return Status    Element Should Be Visible    ${locator}
    RETURN    ${exists}
