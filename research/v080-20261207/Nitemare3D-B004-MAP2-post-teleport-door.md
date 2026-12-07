# B004 — dvere a dosah po prvom teleporte v MAP.2

Bunka (57,2) v banke 1 má surové ID A2h, stenovú triedu 31h a objektové ID 00h. Pri obsluhe akcie DOS 2.0 trieda 31h preskočí oba testy kľúčov (IMG:768–7B8) a volá obsluhu dverí na IMG:598. Tá sa môže hneď vrátiť pri nenulovom DS:430Eh alebo stave 4. Pre stav 0 alebo 2 nastavuje stav 3 na IMG:5CA. Pre stav 1 alebo 3 trieda 31h prejde cez IMG:5FE–61D na stav 2. Správanie je odvodené z kódu za predpokladu, že obsluha vyberie záznam dverí triedy 31h.

Prehľadanie banky 1 zo suseda teleportu (56,2) povoľovalo kolmý pohyb cez steny triedy 44h a cez jedinú otvorenú bunku (57,2). Objekty neblokovali pohyb v modeli. Dosiahnuteľná oblasť má 72 buniek vrátane dverí. Obsahuje predmet triedy 36h na (57,10), surové ID 25h, variant 0. Od (56,2) je vzdialený 17 krokov. Palička 26h na (58,56) a predmety 07h na (32,25) a 0Ah na (43,29) sú mimo tejto oblasti.

| Hraničná bunka triedy 2Eh | Prístupová bunka | Kroky k prístupu od (56,2) |
| --- | --- | ---: |
| (48,11) | (48,12) | 24 |
| (47,11) | (47,12) | 25 |
| (43,13) | (43,12) | 29 |
| (42,13) | (42,12) | 30 |

Zvyšok hranice tvorí 84 buniek triedy 01h a pôvodný teleport na (55,2). Model nezahŕňa akcie na ďalších stenách, dynamický pohyb ani streľbu. Prechod touto oblasťou a reakcie triedy 2Eh ostávajú neoverené za behu. B004 ostáva OPEN.

SHA-256 MAP.2 je 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756. Kód bol čítaný z MZ obrazu N3D-UNFU.exe od ofsetu 200h. SHA-256 EXE je 552d250ef773014a7f56ecdd7939559005fa990ebc7a6e435e6a7a49d372f301.
