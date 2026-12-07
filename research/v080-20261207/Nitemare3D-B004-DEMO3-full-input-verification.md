# DOS 2.0 DEMO.3 — overenie vstupov a zaznamenaného prvého cyklu

Vstupné súbory z n3dfull.zip: DEMO.3 3382 B SHA-256 8cc9899520b0c60aabba7fd73cb38025bfb0978bd31eb20551bcf5555e4939e1; MAP.3 82434 B SHA-256 e0ac69bb6de33726c65eb7bc30c594700929929f316b805547c6bf84ad74b5d5. Hashy sa zhodujú so správou v Nitemare3D-B004-DEMO3-first-replay.zip, SHA-256 balíka 316a6583824a556c5c66935b89c5f61da5d3eb21995274dc693ada9f4dd2653b. Exe N3D.EXE 32029326da3e9e356f5d17ca98e420dee178486f1384af8e7ccc662671c12511 bol nezávisle overený v predchádzajúcom kroku na tom istom n3dfull.zip. Deklarovaná zhoda súborov nepreukazuje sama pôvod logu.

Priložený verify.py bol spustený nad logom a hashovo zhodnými binárnymi vstupmi. Assert súvislosti odčítaní prešiel: 422/422 osem-bajtových záznamov, posledný na 3374 (0,0,4031). Po ňom je v zaznamenanom cykle sedem nulových čítaní na offsete 3382. Nasleduje ďalšie čítanie hlavičky DEMO.3. Toto dokazuje zaznamenané súborové čítania pri predpoklade úplnej sondy, nie spracovanie každého vstupu alebo príčinu reštartu.

Pred prvým čítaním DEMO.3 sa v logu nachádzajú MAP.1 0/514, MAP.3 0/514 a MAP.3 514/8192. Pred ďalšou hlavičkou sa zaznamenalo opakované načítanie MAP.3 514/8192. Verifikátor tieto mapové udalosti vypisuje, ale ich úplnosť sám neassertuje; zobrazený výpis sme skontrolovali. Nezachytenie iného fyzického čítania nie je absolútnym dôkazom neprítomnosti zmeny obsahu pamäte alebo alternatívneho I/O.

Skutočný binár MAP.3 bol úplne preskenovaný: každá z 10 bánk má nula počiatočných tried 10h,17h a 18h. Dynamické vytvorenie týchto objektov, cieľ zásahu a zvolená zbraň neboli merané. Report uvádza snímku s nulovým HP, ale nevylučuje príčinu reštartu po konci vstupu; snímky v tomto kroku neboli znovu vizuálne kontrolované. B004 ostáva OPEN.
