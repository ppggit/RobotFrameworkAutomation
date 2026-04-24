*** Settings ***
Library    libraries.api_lib.APILib

*** Keywords ***
Create User Via API
    [Arguments]    ${name}    ${job}
    ${user_data}    Create User    ${name}    ${job}
    [Return]    ${user_data}

Get User Details Via API
    [Arguments]    ${user_id}
    ${user_data}    Get User    ${user_id}
    [Return]    ${user_data}

Update User Via API
    [Arguments]    ${user_id}    ${name}    ${job}
    ${user_data}    Update User    ${user_id}    ${name}    ${job}
    [Return]    ${user_data}

Delete User Via API
    [Arguments]    ${user_id}
    ${status}    Delete User    ${user_id}
    [Return]    ${status}