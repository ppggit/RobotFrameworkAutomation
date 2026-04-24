*** Settings ***
Resource    ../resources/api_keywords.robot
Library    DataDriver    data/user_data.csv
Test Template    Create User Test Template

*** Test Cases ***
Create User ${name} as ${job}

*** Keywords ***
Create User Test Template
    [Arguments]    ${name}    ${job}
    ${user_data}    Create User Via API    ${name}    ${job}
    Should Be Equal As Strings    ${user_data['name']}    ${name}
    Should Be Equal As Strings    ${user_data['job']}    ${job}