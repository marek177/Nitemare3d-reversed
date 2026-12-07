# B004 — výber cieľa pri štarte epizódy 2

Stena triedy 1Dh na (22,51) v banke 1 otvára výber cieľa premiestnenia. V tejto banke sa nachádzajú dve steny triedy 1Dh. Okrem zdrojového ID 55h je to ID 54h na (55,2). Ak hráč vyberie ID 54h a jeho okolie ostane v počiatočnom stave, statická analýza predpovedá príchod na (56,2). Z tejto bunky smerom k rastúcemu X nasledujú dvere triedy 31h na (57,2), ID A2h.

IMG:1444–1458 odovzdá typ 1Dh a ID steny do IMG:EF06. Táto rutina zostaví ponuku od prvého do posledného ID triedy. Pri výbere na IMG:F006–F034 vráti rozdiel cieľového a zdrojového ID. Pre zvolený cieľ je rozdiel 54h − 55h = −1. IMG:1481 odmietne nulový rozdiel. IMG:14B8–150D inak vyhľadá bunku cieľového ID a IMG:1515–1553 vypočíta súradnice stredu voľného suseda. IMG:082A–0833 odovzdá vypočítanú dvojicu súradníc rutine premiestnenia.

V MAP.2 majú susedia cieľa (55,2) v poradí −Y, +X, +Y, −X triedy stien 01h, 44h, 01h a 01h. Všetky majú objektové ID 00h. IMG:12C4 odmietne prvého suseda cez príznak steny 02h a prijme druhého. Súradnice stredu pri mierke 64 jednotiek na bunku vychádzajú (3616,160). Model s povolenou stenovou triedou 44h dosiahne odtiaľ jedinú bunku, preto je potrebné overiť aj obsluhu dverí (57,2).

Zdrojom kódu je obraz z nite3d/dos/N3D-Dos/N3D-UNFU.exe po odobratí MZ hlavičky 200h. SHA-256 EXE je 552d250ef773014a7f56ecdd7939559005fa990ebc7a6e435e6a7a49d372f301. SHA-256 MAP.2 z n3dfull je 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756. Premiestnenie ani následné otvorenie dverí v tomto kroku nebolo merané za behu. B004 ostáva OPEN.
