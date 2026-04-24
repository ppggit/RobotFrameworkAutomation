*** Settings ***
Resource    ../resources/ui_keywords.robot
Library    DataDriver    data/login_data.csv
Test Template    Login Test Template

*** Test Cases ***
Login with ${username} and ${password}

*** Keywords ***
Login Test Template
    [Arguments]    ${username}    ${password}    ${expected_message}
    Open Browser To Login Page
    Login With Credentials    ${username}    ${password}
    ${message}    Get Flash Message Text
    Should Contain    ${message}    ${expected_message}
    Close All Browsers