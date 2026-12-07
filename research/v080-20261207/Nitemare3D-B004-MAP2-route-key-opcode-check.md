# DOS 2.0 — overenie bitových podmienok kritických dverí

Vstup: N3D-UNFU(6).exe SHA-256 552d250ef773014a7f56ecdd7939559005fa990ebc7a6e435e6a7a49d372f301, IMG offsety od konca 512-bajtovej MZ hlavičky. Strojové bajty IMG:768–7D2, B614–B634 a 1081C–10834 boli nezávisle dekódované nástrojom objdump i8086. Identita recordov a variantov konkrétnych buniek pochádza zo správy Nitemare3D-B004-MAP2-route-keys.md a v tomto kroku sa snímka opätovne nečítala.

| Bunky MAP.2 banky 1 | Trieda / variant podľa existujúcej runtime snímky | Bitový test podľa overených inštrukcií | Príslušný predmet podľa správy |
|---|---|---|---|
| (48,52), (48,55) | 33h / 2 | DS:4192h & 04h | ID 07h na (32,25), trieda 2Fh, variant 2 |
| (52,58) | 3Ah / 1 | DS:4193h & 02h | ID 0Ah na (43,29), trieda 30h, variant 1 |

IMG:774–784 číta variant z +01h, počíta 1<<variant, testuje DS:4192h a pri výsledku 0 skáče na 0A3Ch. Vstupná kontrola 768 používa [BX+06h] a ďalšia 76E [SI+06h], preto ich zhodu pre konkrétnu cestu preberáme z existujúcej analýzy; nevšeobecňujeme bez overenia identity oboch ukazovateľov. IMG:794–7A4 obdobne testuje DS:4193h a pri nulovom bite volá obsluhu hlášky, potom skáče na 0A3Ch. Nenulový bit pokračuje do spoločnej časti na IMG:7C6. Toto dokazuje lokálny podmienený tok, nie fyzické otvorenie alebo priechodnosť v hre.

Na IMG:B614–B61C sa bit 1<<OBJECT+01 ORuje do DS:4192h, na IMG:B626–B62E do DS:4193h. Správa o identite predmetov uvádza príslušné výberové vetvy a statické varianty; tu sme neoverili celý dispatcher a počiatočné podmienky získania predmetov. Kód kontroly používa TEST a kľúčový bit priamo nemaže. Cesta môže obsahovať iné zápisy; absencia spotreby v celej hre zatiaľ nie je dôkazom.

V overenom EXE lokálna algebra spája variant 2→bit 04h a variant 1→bit 02h. Prístup k obom predmetom, správnosť všetkých runtime ukazovateľov a prejazd s/bez predmetov sú otvorené. Pôvodná hypotéza o súvislosti modrého kľúča s dverami je teraz podporená existujúcim mapovým a runtime priradením plus priamym dôkazom bitových testov; kompletné runtime správanie nie je dokázané. B004 ostáva OPEN.
