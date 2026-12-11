*** Settings ***
Library           SeleniumLibrary
Suite Setup       Open Browser    ${BASE_URL}    chrome
Suite Teardown    Close All Browsers
Test Setup        Reset Game

*** Variables ***
${BASE_URL}       http://127.0.0.1:5001

*** Test Cases ***
Human Versus Human Can Play And Score
    Start Game    Ihminen vastaan ihminen
    Select From List By Value    id=ekan_siirto    k
    Select From List By Value    id=tokan_siirto    s
    Click Button    Pelaa kierros
    Wait Until Page Contains    Pelitilanne: 1 - 0
    Wait Until Page Contains    Ensimmäinen pelaaja voitti kierroksen.
    Wait Until Page Contains    Toisen pelaajan siirto: sakset

Human Versus Human Can Tie
    Start Game    Ihminen vastaan ihminen
    Wait Until Page Contains    Kierroksia pelattu: 0
    Select From List By Value    id=ekan_siirto    p
    Select From List By Value    id=tokan_siirto    p
    Click Button    Pelaa kierros
    Wait Until Page Contains    Pelitilanne: 0 - 0
    Wait Until Page Contains    Kierroksia pelattu: 1
    Wait Until Page Contains    Tasapelit: 1
    Wait Until Page Contains    Tasapeli.

Easy AI Game Shows Its Move And Result
    Start Game    Ihminen vastaan helppo tekoäly
    Select From List By Value    id=ekan_siirto    k
    Click Button    Pelaa kierros
    Wait Until Page Contains    Tietokone valitsi: paperi
    Wait Until Page Contains    Tietokone voitti kierroksen.
    Wait Until Page Contains    Pelitilanne: 0 - 1

Improved AI Game Shows Its Move And Result
    Start Game    Ihminen vastaan parannettu tekoäly
    Select From List By Value    id=ekan_siirto    p
    Click Button    Pelaa kierros
    Wait Until Page Contains    Tietokone valitsi: kivi
    Wait Until Page Contains    Sinä voitit kierroksen.
    Wait Until Page Contains    Pelitilanne: 1 - 0

Invalid Move Shows An Error
    Start Game    Ihminen vastaan helppo tekoäly
    Execute Javascript
    ...    const select = document.querySelector("#ekan_siirto");
    ...    const option = document.createElement("option");
    ...    option.value = "x";
    ...    option.text = "Virheellinen siirto";
    ...    select.add(option);
    ...    select.value = "x";
    Click Button    Pelaa kierros
    Wait Until Page Contains    Ensimmäisen pelaajan siirron pitää olla k, p tai s.
    Wait Until Page Contains    Pelitilanne: 0 - 0

New Game Resets The Score
    Start Game    Ihminen vastaan ihminen
    Select From List By Value    id=ekan_siirto    k
    Select From List By Value    id=tokan_siirto    s
    Click Button    Pelaa kierros
    Wait Until Page Contains    Pelitilanne: 1 - 0
    Click Button    Aloita uusi peli
    Wait Until Page Contains    Valitse pelimuoto
    Page Should Contain Element    id=pelimuoto
    Page Should Not Contain    Pelitilanne:
    Start Game    Ihminen vastaan ihminen
    Wait Until Page Contains    Kierroksia pelattu: 0

Human Versus Human Ends At Three Zero
    Start Game    Ihminen vastaan ihminen
    Play Human Round    k    s    1 - 0    1
    Play Human Round    k    s    2 - 0    2
    Page Should Contain Button    Pelaa kierros
    Play Human Round    k    s    3 - 0    3
    Wait Until Page Contains    Peli päättyi!
    Wait Until Page Contains    Lopputulos: 3 - 0
    Wait Until Page Contains    Ensimmäinen pelaaja voitti pelin!
    Page Should Not Contain Element    id=ekan_siirto
    Page Should Not Contain Button    Pelaa kierros
    Click Button    Aloita uusi peli
    Wait Until Page Contains Element    id=pelimuoto
    Page Should Not Contain    Pelitilanne:

Human Versus Human Continues Until Two Point Lead
    Start Game    Ihminen vastaan ihminen
    Play Human Round    k    s    1 - 0    1
    Play Human Round    k    s    2 - 0    2
    Play Human Round    k    p    2 - 1    3
    Play Human Round    k    p    2 - 2    4
    Play Human Round    k    s    3 - 2    5
    Page Should Contain Button    Pelaa kierros
    Page Should Not Contain    Peli päättyi!
    Play Human Round    k    p    3 - 3    6
    Play Human Round    k    s    4 - 3    7
    Play Human Round    k    p    4 - 4    8
    Play Human Round    k    s    5 - 4    9
    Page Should Contain Button    Pelaa kierros
    Page Should Not Contain    Peli päättyi!
    Play Human Round    k    p    5 - 5    10
    Play Human Round    k    s    6 - 5    11
    Play Human Round    k    s    7 - 5    12
    Wait Until Page Contains    Peli päättyi!
    Wait Until Page Contains    Lopputulos: 7 - 5
    Wait Until Page Contains    Ensimmäinen pelaaja voitti pelin!
    Page Should Not Contain Button    Pelaa kierros

*** Keywords ***
Reset Game
    Go To    ${BASE_URL}
    ${game_active}=    Run Keyword And Return Status    Page Should Contain Button    Aloita uusi peli
    IF    ${game_active}
        Click Button    Aloita uusi peli
    END
    Wait Until Page Contains Element    id=pelimuoto

Start Game
    [Arguments]    ${game_mode}
    Select From List By Label    id=pelimuoto    ${game_mode}
    Click Button    Aloita peli
    Wait Until Page Contains Element    id=ekan_siirto

Play Human Round
    [Arguments]    ${first_move}    ${second_move}    ${score}    ${round_number}
    Select From List By Value    id=ekan_siirto    ${first_move}
    Select From List By Value    id=tokan_siirto    ${second_move}
    Click Button    Pelaa kierros
    Wait Until Page Contains    Pelitilanne: ${score}
    Wait Until Page Contains    Kierroksia pelattu: ${round_number}
