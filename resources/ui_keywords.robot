*** Settings ***
Library    libraries.ui_lib.UILib

*** Keywords ***
Open Browser To Login Page
    Open Login Page

Login With Credentials
    [Arguments]    ${username}    ${password}
    Login    ${username}    ${password}

Get Flash Message Text
    ${message}    Get Flash Message
    [Return]    ${message}

Close All Browsers
    Close Browser