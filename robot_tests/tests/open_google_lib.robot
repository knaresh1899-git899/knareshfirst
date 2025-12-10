*** Settings ***
Library    ../libraries/OpenGoogle.py

*** Test Cases ***
Open YouTube Then Google Via Library
    [Documentation]    Uses the OpenGoogle Python library to open YouTube, wait, then open Google
    [Tags]    open_google

    Open Youtube Then Google    15
