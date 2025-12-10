*** Settings ***
Documentation    Page Object for Google Search
Library          SeleniumLibrary

*** Variables ***
${GOOGLE_URL}           https://www.google.com
${SEARCH_BOX}           name=q
${SEARCH_BUTTON}        name=btnK
${RESULTS_CONTAINER}    id=search

*** Keywords ***
Open Google Homepage
    [Documentation]    Opens the Google homepage
    Open Browser       ${GOOGLE_URL}    chrome
    Wait Until Page Contains    Google Search    timeout=10s

Close Google
    [Documentation]    Closes the Google browser
    Close Browser

Search For Term
    [Arguments]    ${search_term}
    [Documentation]    Searches Google for a given term
    Input Text         ${SEARCH_BOX}    ${search_term}
    Press Keys         ${SEARCH_BOX}    RETURN
    Wait Until Page Contains Element    ${RESULTS_CONTAINER}    timeout=10s

Verify Search Results Contain
    [Arguments]    ${expected_text}
    [Documentation]    Verifies that search results contain expected text
    Wait Until Page Contains    ${expected_text}    timeout=10s
    Page Should Contain         ${expected_text}

Get Search Results Count
    [Documentation]    Returns approximate count of search results
    ${count}=    Get Element Count    css=.g
    RETURN    ${count}
