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

Human Versus Human Ends At Five Wins
    Start Game    Ihminen vastaan ihminen
    FOR    ${score}    IN RANGE    1    6
        Select From List By Value    id=ekan_siirto    k
        Select From List By Value    id=tokan_siirto    s
        Click Button    Pelaa kierros
        Wait Until Page Contains    Pelitilanne: ${score} - 0
        Wait Until Page Contains    Kierroksia pelattu: ${score}
    END
    Wait Until Page Contains    Peli päättyi!
    Wait Until Page Contains    Lopputulos: 5 - 0
    Wait Until Page Contains    Ensimmäinen pelaaja voitti pelin!
    Page Should Not Contain Element    id=ekan_siirto
    Page Should Not Contain Button    Pelaa kierros
    Click Button    Aloita uusi peli
    Wait Until Page Contains Element    id=pelimuoto
    Page Should Not Contain    Pelitilanne:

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
