# B004 — mapa paličky, munície a cieľov v epizóde 2

Sken kanonického MAP.2 (SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756) číta počiatočné objekty na ofsetoch 515 + 8192 × (banka − 1) + 2 × (64y + x). Trieda pochádza z prevodnej tabuľky na ofsete 258 + surové ID. Súradnice sú nulové, banky sa číslujú od 1.

| Banka | Palička 26h | Munícia 2Bh | Trieda 10h | Trieda 17h | Trieda 18h |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 18 | 22 | 0 | 0 |
| 3 | 0 | 1 | 13 | 0 | 0 |
| 4 | 0 | 6 | 12 | 0 | 0 |
| 5 | 0 | 5 | 18 | 0 | 0 |
| 6 | 0 | 0 | 17 | 0 | 0 |
| 7 | 0 | 1 | 0 | 7 | 16 |
| 8 | 0 | 0 | 0 | 0 | 19 |
| 9 | 0 | 4 | 0 | 12 | 8 |
| 10 | 0 | 0 | 0 | 0 | 5 |

Jediná palička je v banke 1 na (58,56). Banka 2 má prvých 22 cieľov triedy 10h, napríklad (9,14), a 18 nábojových pickupov, napríklad (39,1) a (40,1). V banke 7 je jediná zásoba na (62,53). Kandidáti triedy 17h zahŕňajú (10,2) a kandidáti triedy 18h (8,5). Súradnice sú počiatočné polohy.

V DOS 2.0 IMG:B896–B8A6 odpočíta prvé ID triedy. Palička 26h je preto variant 1 triedy 36h a zásoba 2Bh variant 2 triedy 39h. Po zdvihnutí paličky IMG:8FA2 nastaví DS:41B0h na 50. Vetva IMG:9000–9015 pridá 20, ak pôvodná neznamienková hodnota je pod 100. Napríklad 90 prejde na 110 a 100 zostane 100. Samotné pravidlo umožňuje 99 → 119, dosiahnuteľnosť vstupu 99 sa tu nemerala.

Sken dokladá umiestnenie a inštrukcie dokladajú statické pravidlo prírastku. Priechod, prenos inventára a zásahy tried z tabuľky v tomto kroku neboli merané. B004 ostáva OPEN.
