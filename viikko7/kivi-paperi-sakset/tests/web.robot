*** Settings ***
Library           Browser
Test Setup        Start Isolated Browser
Test Teardown     Close Browser

*** Variables ***
${BASE_URL}       http://127.0.0.1:5000

*** Test Cases ***
Kaksinpelin pisteet päivittyvät molemmille pelaajille
    Start Game    kaksinpeli
    Play Round    k    s
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Pelaaja 1: 1
    Should Contain    ${page_text}    Pelaaja 2 : 0
    Play Round    s    k
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Pelaaja 1: 1
    Should Contain    ${page_text}    Pelaaja 2 : 1

Tasapeli kirjataan
    Start Game    kaksinpeli
    Play Round    p    p
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Tasapelit: 1
    Should Contain    ${page_text}    Pelaaja 1: 0
    Should Contain    ${page_text}    Pelaaja 2 : 0

Tavallista tekoälyä vastaan voi pelata
    Start Game    tekoaly
    Play Round    k
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Tekoäly : 1
    Should Contain    ${page_text}    Viime kierroksen siirrot
    Should Contain    ${page_text}    Pelaaja 1: Kivi

Parannettua tekoälyä vastaan voi pelata
    Start Game    parempi_tekoaly
    Play Round    p
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Pelaaja 1: 1
    Should Contain    ${page_text}    Viime kierroksen siirrot
    Should Contain    ${page_text}    Tekoäly : Kivi

Uusi peli nollaa tilanteen
    Start Game    kaksinpeli
    Play Round    k    s
    Play Round    p    p
    Click    text=Aloita uusi peli
    Wait For Elements State    text=Valitse pelimuoto    visible
    Start Game    kaksinpeli
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Pelaaja 1: 0
    Should Contain    ${page_text}    Pelaaja 2 : 0
    Should Contain    ${page_text}    Tasapelit: 0

*** Keywords ***
Start Isolated Browser
    New Browser    browser=chromium    headless=${TRUE}
    New Context
    New Page    ${BASE_URL}

Start Game
    [Arguments]    ${mode}
    Click    css=input[name="pelimuoto"][value="${mode}"]
    Click    text=Aloita peli
    Wait For Elements State    css=input[name="eka"][value="k"]    visible

Play Round
    [Arguments]    ${first}    ${second}=${EMPTY}
    Click    css=input[name="eka"][value="${first}"]
    IF    $second != ''
        Click    css=input[name="toka"][value="${second}"]
    END
    Click    text=Pelaa kierros
    Wait For Elements State    text=Viime kierroksen siirrot    visible
