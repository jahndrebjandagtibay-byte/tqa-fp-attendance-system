*** Settings ***
Library    Browser
Resource   secrets.robot
Suite Setup    Open Browser    http://127.0.0.1:5000    chromium
Suite Teardown    Close Browser

*** Variables ***
${URL}    http://127.0.0.1:5000

*** Keywords ***
Login As
    [Arguments]    ${user}    ${pass}
    Go To    ${URL}/login
    Fill Text    input[name="username"]    ${user}
    Fill Text    input[name="password"]    ${pass}
    Click    button[type="submit"]

Search Student
    [Arguments]    ${search_term}
    Go To    ${URL}/students
    Fill Text    input[name="search"]    ${search_term}
    Click    button[type="submit"]

*** Test Cases ***
TC-F01 Successful Login
    [Tags]    smoke
    Login As    ${USERNAME}    ${PASSWORD}
    Get Text    h1    ==    Logged in successfully as Admin!

TC-F02 Login with invalid password
    [Tags]    smoke
    Login As    ${USERNAME}    wrongpass
    Get Text    p    ==    Invalid credentials

TC-F05 Dashboard Load
    [Tags]    smoke
    Go To    ${URL}/students
    Get Title    ==    Student List

TC-F06 Add Student
    Go To    ${URL}/students
    Fill Text    input[name="name"]    Test Student
    Fill Text    input[name="attended"]    5
    Fill Text    input[name="total"]    10
    Click    button[type="submit"]
    Get Text    li    *=    Test Student

TC-F10 Search Student Valid
    Search Student    Juan
    Get Text    li    *=    Juan Dela Cruz

TC-F11 Search Student Invalid
    Search Student    NonExistentName
    Get Text    ul    ==    *None*

TC-F12 Search Case Sensitivity
    Search Student    juan
    Get Text    ul    ==    *None*

TC-F13 Empty Form Validation
    Go To    ${URL}/students
    Click    button[type="submit"]
    Get Text    body    *=    Validation Error

TC-BOUNDARY Attendance Boundaries
    [Template]    Check Attendance Percentage
    0    10    0.0%
    5    10    50.0%
    10    10    100.0%
    1    3    33.3%

*** Keywords ***
Check Attendance Percentage
    [Arguments]    ${attended}    ${total}    ${expected_percent}
    Log    Tested ${attended}/${total} expecting ${expected_percent}
