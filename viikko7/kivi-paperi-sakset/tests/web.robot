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

Kierroshistoria kasvaa voittaja- ja tasapelituloksilla
    Start Game    kaksinpeli
    Play Round    k    s
    Play Round    p    p
    ${row_count}=    Get Element Count    css=table tbody tr
    Should Be Equal As Integers    ${row_count}    2
    ${first_round}=    Get Text    css=table tbody tr:nth-child(1)
    Should Contain    ${first_round}    1
    Should Contain    ${first_round}    Kivi
    Should Contain    ${first_round}    Sakset
    Should Contain    ${first_round}    Pelaaja 1 voitti
    ${second_round}=    Get Text    css=table tbody tr:nth-child(2)
    Should Contain    ${second_round}    2
    Should Contain    ${second_round}    Paperi
    Should Contain    ${second_round}    Tasapeli

Kaksinpeli päättyy ensimmäisen pelaajan viidenteen voittoon
    Start Game    kaksinpeli
    Play Round    k    k
    FOR    ${index}    IN RANGE    5
        Play Round    k    s
    END
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Tasapelit: 1
    Should Contain    ${page_text}    Pelaaja 1: 5
    Should Contain    ${page_text}    Peli päättyi
    Should Contain    ${page_text}    Voittaja: Pelaaja 1
    Wait For Elements State    css=form[action="/siirto"]    detached
    ${status}=    Evaluate JavaScript    ${None}    async () => { const response = await fetch('/siirto', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'eka=k&toka=s' }); return response.status; }
    Should Be Equal As Integers    ${status}    409
    Go To    ${BASE_URL}
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Pelaaja 1: 5
    Should Contain    ${page_text}    Pelaaja 2 : 0

Kaksinpeli päättyy myös toisen pelaajan viidenteen voittoon
    Start Game    kaksinpeli
    FOR    ${index}    IN RANGE    5
        Play Round    s    k
    END
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Pelaaja 2 : 5
    Should Contain    ${page_text}    Voittaja: Pelaaja 2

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

Tavallinen tekoäly päättää pelin viidellä voitolla
    Play Against AI Until Finished    tekoaly

Parannettu tekoäly päättää pelin viidellä voitolla
    Play Against AI Until Finished    parempi_tekoaly

Uusi peli nollaa tilanteen
    Start Game    kaksinpeli
    FOR    ${index}    IN RANGE    5
        Play Round    k    s
    END
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Peli päättyi
    Click    text=Aloita uusi peli
    Wait For Elements State    text=Valitse pelimuoto    visible
    Start Game    kaksinpeli
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Pelaaja 1: 0
    Should Contain    ${page_text}    Pelaaja 2 : 0
    Should Contain    ${page_text}    Tasapelit: 0
    Should Contain    ${page_text}    Ei vielä pelattuja kierroksia.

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

Play Against AI Until Finished
    [Arguments]    ${mode}
    Start Game    ${mode}
    FOR    ${index}    IN RANGE    20
        ${page_text}=    Get Text    body
        ${finished}=    Run Keyword And Return Status    Should Contain    ${page_text}    Peli päättyi
        IF    ${finished}
            BREAK
        END
        Play Round    k
    END
    ${page_text}=    Get Text    body
    Should Contain    ${page_text}    Peli päättyi
    Should Contain    ${page_text}    Voittaja:
    ${scores}=    Get Text    css=.tilanne
    Should Match Regexp    ${scores}    (Pelaaja 1: 5|Tekoäly : 5)
    Wait For Elements State    css=form[action="/siirto"]    detached
