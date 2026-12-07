# DOS MAP.2 — nezávislá kontrola statického modelu za výťahom

Vstup: MAP.2 SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756. Reprodukcia grafu zo správy Nitemare3D-B004-MAP2-post-teleport-door.md: štart (56,2) predpokladaný zo statickej analýzy teleportu, povolené iba steny triedy 44h a jedna bunka (57,2), pohyb 4 smery, objekty ignorované. Najskôr sa predpokladá otvorenie (57,2); BFS nie je simulácia pôvodnej kolízie ani teleportu.

Dosiahnutých 72 buniek, vrátane (57,2); objekt 25h na (57,10) je 17 krokov od štartu. Modrý kľúč (32,25), žltá karta (43,29) a palička (58,56) v tomto grafe dostupné nie sú. Hranicu grafu tvorí 84 buniek triedy 01h, 1 bunka triedy 1Dh a 4 bunky triedy 2Eh:
- (48,11), najbližší prístup (48,12), 24 krokov;
- (47,11), (47,12), 25 krokov;
- (43,13), (43,12), 29 krokov;
- (42,13), (42,12), 30 krokov.

Všetky štyri triedy 2Eh majú surovú stenu 09h a objekt 00h. Katalóg Nitemare3D_katalog.html revízia 3, E2M1, označuje 09h ako WALL_EX1, „Cave w/Piping-Red Moss (Explodable)“, zdroj TILES009.CAV11. Ide o sekundárny popis: sám o sebe nedokazuje výbuch, zbraňové požiadavky, zmenu mapy ani skutočnú priechodnosť. Katalóg pri A2h označuje (57,2) ako DOORV, „Other Side Elevator Door“.

Ďalší diskriminačný krok: vysledovať stenovú triedu 2Eh z vlastností a obsluhy zásahu do zmeny bunky, potom zaznamenať runtime priechod a inventár. Identita teleportového cieľa a otvorenie dverí boli predikované staticky, nie overené počas hry. B004 ostáva OPEN.
